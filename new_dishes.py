# -*- coding: utf-8 -*-
"""Puts dishes that are NEW in the owner's playlists on the menu by itself (asked 12/24: "keep it dynamic"). Runs every morning on GitHub after read_lists.py. No AI, no key.
A video that was not there before is sorted by its title into breakfast, lunch or a dinner kind, gets a short name and a shopping line, and a fixed day from next Monday on.
What the title does not make clear is left out and listed under "skipped". Writes docs/added.json; both apps read it. Test the sorting on the hand-picked dishes: python3 new_dishes.py --test"""
import datetime as dt, json, os, re, sys
import food_library as F
from refresh_food import BLOCK, CHICKEN, EGG, PANEER
R = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(R, "docs")
NO = re.compile(r"chips|cutlet|tikki|patt(y|ies)|chivda|chiwda|namkeen|kachori|nippat|\bbuns?\b|mac n|vermicelli|semiya|semya|sh[ae]vige|sev[iy]a?n|seviyan|noodle|maggi|pasta|macaroni|coffee|\btea\b(?! time)|powder|\bpudi\b|podi\b|\bmix recipe|batter|dosa pindi|\d+ (types|ways|recipes)|\d+ \w+ (soup|dosa|idli|breakfast) recipes|burger|cheese|cutlets|"
                r"nuggets|puffs?\b|spring roll|appalu|ariselu|ada recipe|chikki|energy b|gravy only|dairy|chutney (recipes? )?for|chutney recipes?\b(?!.*(dosa|idli|rotti|paddu))|pachadi|sambh?ar for|tambuli|snacks?\b|chegod|kajjaya|muruku|premix|chutney recipe in|pattice|leftover|curd recipe|butter|cream\b|smoothie|sharbat|lassi|shake|street|hotel tour|famous|watch today|\bteam\b|layout|nagar|goat|nalli|nihari|keema|kheema|\bleg\b|liver|"
                r"సేమియా|ಶಾವಿಗೆ|టీ పొడి|పొడి తయారీ", re.I)
KIND = [("paddu", r"paddu|ponganal|appam|appe\b|paniyaram|guliyappa"), ("idli", r"\bidl[iy]"), ("sandwich", r"sandwich|toast\b|bread"), ("java", r"\bjava\b|\bambali|porridge|malt\b|ganji"),
        ("dosa", r"\bdos[ae]i?s?\b|\battu\b|neer dose|uttapam|adai\b|chilla|cheela"), ("upma", r"uppittu|uppitu|\bupma|pongal|avalakki|\bpoha\b|atukul|uggani|mandakki|khara bath|kharabath|girmit|sabudana kh"),
        ("roti", r"rott?i\b|thalipatt|chapath?i|phulka|sarva ?pindi|kadubu"), ("salad", r"salad|kosambari|\bchaat\b"), ("khichdi", r"khichdi|kichidi|kichdi|bisi ?bele"),
        ("soupd", r"\bsoup\b|rasam|\bsaaru\b|charu\b"), ("bath", r"\bbath\b|pul[ai]o|pulav|chitranna|puliyogare|pulihora|\brice\b|biryani|\banna\b"),
        ("legume", r"palya|poriyal|\busli|sundal|sprouts?\b|\bgugg?ri|usal\b"), ("rajma", r"rajma|chole\b"), ("dal", r"\bdal\b|pappu\b|samb[ah]+a?r|\bhuli\b|kootu|\btovve"), ("vsoy", r"soya|meal ?maker"),
        ("vtofu", r"curry|kurma|korma|masala|gravy|gojju|saagu|\bsagu\b|kura\b|koora\b|pulusu|stew|tofu")]
BKF = {"paddu", "idli", "sandwich", "java", "dosa", "upma", "roti"}
JUNK = re.compile(r"\b(recipes?|in (telugu|kannada|hindi|english)|how to (make|prepare|cook)|making of|preparation|by (amma|power|chef|mr|mrs|vah)\w*.*|amma chethi vanta|vahchef|healthy|tasty|yummy|delicious|very|super|quick|easy|simple|instant|perfect|best|special|authentic|homemade|"
                  r"and healthy|for (weight loss|breakfast|dinner|lunch|kids|diabet\w*).*|weight loss|breakfast|kids|with english subtitles|at home|style recipe|complete|new|fluffy|crispy|spongy|puffy|nutritious|nutrition|rich|protein-packed|high protein|unique|rare|telugu|kannada|vahrehvah|chefs garden|minutes?|flavou?rful|most|this|super|bachelor|traditional way|\d+years? old)\b", re.I)


def sort(t, listname=""):
    """(pool, kind) or None"""
    if BLOCK.search(t) or NO.search(t): return None
    k = next((k for k, rx in KIND if re.search(rx, t, re.I)), None)
    if k == "vsoy" or re.search("soya", t, re.I): return ("veg", "vsoy")
    if CHICKEN.search(t): return ("chk", "capp" if re.search(r"tikka|grill|roll|tandoor|starter", t, re.I) else "ccur")
    if EGG.search(t) and not re.search("eggless|eggplant", t, re.I): return ("egg", "eggrice" if k == "bath" else "eggo" if re.search(r"oml?ett?e|omelet|roll|sandwich|dosa", t, re.I) else "egg")
    if PANEER.search(t): return ("pan", "paneerrice" if k == "bath" else "papp" if re.search(r"tikka|grill|wrap|roll|starter", t, re.I) else "pcur")
    if not k: return None
    if k in BKF: return ("breakfast", k)
    if k == "bath" and re.search("biryani", t, re.I): return ("veg", "vegrice")
    if k in ("salad", "khichdi", "bath", "legume", "rajma"): return ("lunch", k)
    return ("veg", k)


def short(t):
    """A short dish name from a long two-language title: the Latin part that names the dish."""
    best, top = "", -1
    for i, s in enumerate(re.split(r"\||/|:|!|\?|\(|\)|\s[-–]+\s|[-–]\s|[^\x00-\x7f’é]+", t)):
        n = re.sub(r"\s+", " ", JUNK.sub(" ", s)).strip(" .,&-'\"")
        n = re.sub(r"^(and|of|the|a|with|for|to|so|soft|&)\s+|\s+(and|of|the|a|with|for|&)$", "", n, flags=re.I).strip(" .,&-")
        if len(n) < 4 or len(re.findall("[A-Za-z]", n)) < 4: continue
        w = 3 * any(re.search(rx, n, re.I) for _, rx in KIND) + 2 * bool(PANEER.search(n) or CHICKEN.search(n) or EGG.search(n)) + (2 if 2 <= len(n.split()) <= 5 else 0) - (2 if len(n) > 42 else 0) - i * .1
        if w > top: best, top = n, w
    if top < .9: return ""
    if len(best) > 44: best = best[:44].rsplit(" ", 1)[0]
    return best[0].upper() + best[1:].lower()


clean = lambda s: re.sub(r"(^|\s)-+|[<>\"`\\&{}]", r"\1", s).strip()


def key(n): return " ".join(sorted(w for w in re.sub(r"[^a-z ]", " ", n.lower()).split() if w not in ("with", "and", "style", "masala", "curry")))


EPOCH = dt.date(1970, 1, 1); PER = {"breakfast": 231, "lunch": 141}  # days before the same new dish comes back; dinners 182 (13 double weeks, so the weekday kind stays right)


def fits(pool, n):
    w, d = divmod(n - 4, 7)
    return {"veg": d in (0, 3), "pan": d == 1 and w % 2 == 1, "egg": d == 2, "chk": d == 6}.get(pool, True)


HNO = re.compile(r"\bforget\b|instead of|better than|bored of|\bno more\b|less time|in minutes|never |secret|\bflour chilla|magic|revealed .* reason|\btop \d|\d+ (recipes|types|varieties)|contest|\bft\.", re.I)
HTAIL = re.compile(r"\s+(from .*|by .*|age old.*|marriage.*|for winter.*|traditional.*|season.*|of shown.*|shown live.*|style$)", re.I)


def main():
    P = json.load(open(os.path.join(D, "lists.json"), encoding="utf-8")); fn = os.path.join(D, "added.json"); L = {x["id"]: x for x in P["L"]}
    # new videos of the hosts he follows, also when they are in no playlist (asked 12/24); at most 4 a day so the menu keeps its shape
    try: host = {x["id"]: dict(id=x["id"], t=x["t"], ch=x.get("cn") or F.CH.get(x["ch"], [x["ch"]])[0], host=1) for x in json.load(open(os.path.join(D, "food.json"), encoding="utf-8"))["new"] if x["id"] not in L}
    except Exception: host = {}
    A = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else dict(seen=sorted(L), L=[], skipped=[])
    ch = {v: k for k, v in F.CH.items()}; seen, menu = set(A["seen"]) | set(F.ids()), {key(v[2]) for p in list(F.POOLS.values()) + list(F.SUP.values()) for v in p} | {key(x["name"]) for x in A["L"]}
    if len(L) > .8 * len(A["seen"]): A["L"] = [x for x in A["L"] if x["id"] in L or x.get("host")]  # taken out of the playlist or deleted on YouTube
    today = (dt.date.today() - EPOCH).days; start = today + 7 - (today - 4) % 7; used = {}
    for x in A["L"]: used.setdefault("d" if x["pool"] not in PER else x["pool"], set()).add(x["day"])
    late = 0
    for i, x in list(L.items()) + list(host.items()):
        if i in seen: continue
        if x.get("host"):
            if late >= 4: continue
            A["seen"].append(i)
        g, n = sort(x["t"]), short(x["t"])
        if x.get("host"):
            n = HTAIL.sub("", n).strip(" .,&-")
            if HNO.search(x["t"]) or HNO.search(n) or len(n.split()) < 2: g = None  # "Forget lemon rice, try this" is not a lemon rice video
            if n: n = n[0].upper() + n[1:]
        why = "not clear which meal it is" if not g else "no clear name" if not n else "the same dish is already on the menu" if key(n) in menu else ""
        if why: A["skipped"] = ([dict(id=i, t=clean(x["t"])[:90], why=why)] + A["skipped"])[:40]; continue
        p = PER.get(g[0], 182); u = used.setdefault("d" if g[0] not in PER else g[0], set()); day = next(d for d in range(start, start + 4000) if fits(g[0], d) and all((d - q) % p for q in u)); u.add(day)
        late += x.get("host", 0)
        A["L"].append(dict(id=i, ch=clean(x["ch"]), name=clean(n), kind=g[1], pool=g[0], buy=F.shop(n, g[1]), day=day, per=p, on=dt.date.today().isoformat(), **({"host": 1} if x.get("host") else {}))); menu.add(key(n))
    for x in A["L"]: x["name"] = re.sub(r"\s+", " ", x["name"])
    A["seen"] = sorted(set(A["seen"]) | set(L)); A["at"] = dt.date.today().isoformat()
    json.dump(A, open(fn, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, separators=(",", ":")); print("added", len(A["L"]), "skipped", len(A["skipped"]))


def test():
    from more_dishes import MORE
    T = {x["id"]: x["t"] for x in json.load(open(os.path.join(D, "lists.json"), encoding="utf-8"))["L"]}; n = ok = same = none = 0; bad = []
    for m, V in MORE.items():
        for v in V:
            if v[0] not in T: continue
            g = sort(T[v[0]]); n += 1; none += g is None; ok += bool(g) and g[0] == m; same += bool(g) and g[1] == v[3]
            if g and g[0] != m: bad.append((m, v[3], g, short(T[v[0]]), T[v[0]][:80]))
    print("hand-picked", n, "same meal", ok, "same kind", same, "left out", none); [print(" ", b) for b in bad]
    ids = set(F.ids()); rj = [t for i, t in T.items() if i not in ids]; ac = [(sort(t), short(t), t[:90]) for t in rj if sort(t)]
    print("not picked by hand", len(rj), "would be taken", len(ac)); [print(" ", a) for a in ac[::3]]
    print("no name:", sum(1 for t in T.values() if sort(t) and not short(t)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); test() if "--test" in sys.argv else main()
