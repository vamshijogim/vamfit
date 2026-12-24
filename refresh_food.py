# -*- coding: utf-8 -*-
"""Daily food refresh, run by GitHub Actions (free for public repos). No AI, no keys, no accounts, Python stdlib only.
1) Checks every menu video still exists; one missing two runs in a row goes on the "dead" list and the page skips it.
2) Reads the 5 channels' public feeds and lists new dishes that pass the health and veg/egg/chicken rules.
Writes docs/food.json. If YouTube can't be reached, the last good list is kept."""
import datetime as dt, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
import concurrent.futures as cf
import xml.etree.ElementTree as ET
from food_library import CH, ids
from plan_library import YOGA_POOL

ALL = ids() + [v for p in YOGA_POOL.values() for _, v in p]

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "food.json")
UA = {"User-Agent": "Mozilla/5.0"}
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}

# Never list: sweets, deep-fried, refined flour, meats off the plan, pesarattu-style dosas, and non-recipes.
BLOCK = re.compile("|".join([
    r"halwa", r"lad+[uo]o?s?\b", r"payasa", r"kheer", r"sweet", r"jamun", r"cake", r"biscuit", r"cookie", r"chocolate", r"custard", r"ice ?cream", r"jaggery", r"sugar",
    r"barfi", r"burfi", r"holige", r"obbattu", r"kesari", r"juice", r"milkshake", r"bajji", r"bonda", r"pakod", r"pakor", r"\bvad[ae]", r"punug", r"poori", r"\bpuri\b",
    r"fry\b", r"fried", r"65\b", r"manchur", r"kabab", r"kebab", r"chakli", r"chakkuli", r"murukku", r"mixture", r"maida", r"parotta", r"paratha", r"noodles", r"pizza", r"samosa",
    r"butter", r"ghee roast", r"pickle", r"papad", r"mutton", r"lamb", r"beef", r"pork", r"\bfish", r"prawn", r"shrimp", r"crab", r"kheema", r"\bmoon?glet", r"pesarat", r"pesara attu", r"moong dosa",
    r"giveaway", r"contest", r"unbox", r"vlog", r"tour", r"interview", r"review", r"hotel visit", r"cooker", r"gadget", r"trailer", r"competition",
    # Telugu / Kannada: mutton, fish, prawn, sweet, jaggery
    "మటన్", "చేప", "రొయ్య", "స్వీట్", "లడ్డు", "లడ్డూ", "హల్వా", "పాయసం", "బజ్జి", "వడలు", "పకోడ", "పెసరట్టు",
    "ಮಟನ್", "ಮೀನು", "ಸಿಗಡಿ", "ಸಿಹಿ", "ಲಡ್ಡು", "ಉಂಡೆ", "ಹಲ್ವಾ", "ಪಾಯಸ", "ಬಜ್ಜಿ", "ವಡೆ", "ಪಕೋಡ", "ಹೋಳಿಗೆ"]), re.I)
CHICKEN = re.compile(r"chicken|\bkoli\b|\bkodi\b(?! ?gud)|చికెన్|కోడి కూర|ಚಿಕನ್|ಕೋಳಿ", re.I)
EGG = re.compile(r"\begg|\banda\b|gudd?u|motte|గుడ్డు|కోడిగుడ్డు|ಮೊಟ್ಟೆ", re.I)
PANEER = re.compile(r"pan+eer|పనీర్|ಪನೀರ್|ಪನ್ನೀರ್", re.I)
BREAKFAST = re.compile(r"breakfast|\bidl[iy]|\bdos[ae]|uppit|upma|pongal|rot+i\b|thalip|poha|avalakki|టిఫిన్|ఇడ్లీ|దోస|ఉప్మా|ತಿಂಡಿ|ಇಡ್ಲಿ|ದೋಸೆ|ಉಪ್ಪಿಟ್ಟು|ರೊಟ್ಟಿ", re.I)
HEALTHY = re.compile(r"ragi|millet|jowar|jola|jonna|bajra|sajja|korra|navane|foxtail|\boats|quinoa|sprout|molake|soya|meal ?maker|tofu|\bdal\b|lentil|palak|spinach|methi|greens|soppu|rajma|chana|"
                     r"chickpea|chole|horse ?gram|huruli|avare|alasande|kaalu|khichdi|kichidi|kichdi|kootu|\bhuli\b|saaru|sambar|rasam|salad|soup|protein|weight loss|healthy|low calorie|"
                     r"రాగి|జొన్న|మిల్లెట్|మొలక|సోయా|మీల్ మేకర్|పాలకూర|ಸೊಪ್ಪು|ರಾಗಿ|ಜೋಳ|ಮೊಳಕೆ|ಹುರುಳಿ|ಕಾಳು|ಸೋಯಾ", re.I)


def classify(title):
    """(meal, days) or None. Days use the plan's rule: chicken Fri/Sun, eggs Wed/Sun, paneer Tue, veg any day."""
    if BLOCK.search(title):
        return None
    if CHICKEN.search(title):
        return ("Dinner", "Fri / Sun")
    if EGG.search(title):
        return ("Dinner", "Wed / Sun")
    if PANEER.search(title):
        return ("Dinner", "Tue")
    if not HEALTHY.search(title):
        return None
    if BREAKFAST.search(title):
        return ("Breakfast", "any day")
    return ("Lunch or dinner", "any day")


def get(u, tries=3):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
                return r.status, r.read()
        except urllib.error.HTTPError:
            raise
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(4 * (k + 1))


def status(v):
    u = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote("https://www.youtube.com/watch?v=" + v, safe="")
    try:
        return v, get(u)[0]
    except urllib.error.HTTPError as e:
        return v, e.code
    except Exception:
        return v, 0


FOLLOW = "https://raw.githubusercontent.com/vamshijogim/learn-hub/main/follow/list.json"  # one list for every app: any host behind a shared link
KEEP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "follow.json")


def followed():
    """({code or channel id: (name, channel id)}, [playlist ids]); the last good copy when the list can't be read"""
    try:
        D = json.loads(get(FOLLOW)[1]); assert D["L"]; json.dump(dict(L=[x for x in D["L"] if x["kind"] == "food"], lists=D["lists"]), open(KEEP, "w", encoding="utf-8"), ensure_ascii=False)
    except Exception as e:
        print("follow list", type(e).__name__); D = json.load(open(KEEP, encoding="utf-8")) if os.path.exists(KEEP) else dict(L=[], lists=[])
    have = {v[1] for v in CH.values()}
    return {**CH, **{x["id"]: (x["name"], x["id"]) for x in D["L"] if x["kind"] == "food" and x["id"] not in have and re.fullmatch(r"UC[\w-]{22}", x["id"])}}, [x["id"] for x in D["lists"] if re.fullmatch(r"PL[\w-]{10,60}", x["id"])]


HOSTS = dict(CH)


def feed(ch):
    u = "https://www.youtube.com/feeds/videos.xml?channel_id=" + HOSTS[ch][1]
    out = []
    try:
        root = ET.fromstring(get(u)[1])
        for e in root.findall("a:entry", NS):
            link = e.find("a:link", NS).get("href", "")
            vid, title, when = (e.find(k, NS).text or "" for k in ("yt:videoId", "a:title", "a:published"))
            if "/shorts/" in link or not re.fullmatch(r"[\w-]{11}", vid):
                continue
            c = classify(title)
            if c:
                out.append(dict(id=vid, ch=ch, cn=HOSTS[ch][0], t=re.sub(r"\s+", " ", re.sub(r"[#@]\S+", "", title)).strip(" |")[:110], meal=c[0], days=c[1], d=when[:10]))
        return ch, out, True
    except Exception as e:
        print("feed", ch, type(e).__name__, e)
        return ch, out, False


def main():
    try:
        old = json.load(open(OUT, encoding="utf-8"))
    except Exception:
        old = {}
    HOSTS.update(followed()[0])
    with cf.ThreadPoolExecutor(6) as ex:
        st = dict(ex.map(status, ALL))
        feeds = list(ex.map(feed, HOSTS))
    print("not 200:", {v: c for v, c in st.items() if c != 200})
    gone = sorted(v for v, c in st.items() if c in (400, 403, 404))
    good = sum(c == 200 for c in st.values())
    if good < len(st) * 0.75:  # blocked or offline: trust nothing from this run
        gone, dead = old.get("suspect", []), old.get("dead", [])
        print("link check unreliable, kept the last list")
    else:
        dead = [v for v in gone if v in old.get("suspect", []) or v in old.get("dead", [])]
    cutoff = (dt.date.today() - dt.timedelta(days=60)).isoformat()
    have, new = set(ids()), {}
    ok = {c for c, _, fine in feeds if fine}
    for x in old.get("new", []):
        if x["d"] >= cutoff and x["id"] not in have and classify(x["t"]):
            new[x["id"]] = x
    for _, items, _ in feeds:
        for x in items:
            if x["id"] not in have:
                new[x["id"]] = x
    new = sorted(new.values(), key=lambda x: x["d"], reverse=True)[:60]
    json.dump(dict(checked=dt.date.today().isoformat(), live=good, total=len(st), feeds=len(ok), dead=dead, suspect=gone, unsure={v: c for v, c in st.items() if c != 200}, new=new),
              open(OUT, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print(f"live {good}/{len(st)}, dead {len(dead)}, feeds {len(ok)}/{len(HOSTS)}, new dishes {len(new)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
