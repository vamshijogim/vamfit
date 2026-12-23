# -*- coding: utf-8 -*-
"""Reads the cooking playlists Vamshi chose (12/23) and writes docs/lists.json: every dish that passes the food rules, with the ingredient lines from the video's own text.
Runs on GitHub (free, no key). Vegetarian only; no noodles, sweets, deep-fried or refined flour (rules in refresh_food.py)."""
import concurrent.futures as cf, datetime as dt, json, os, re, sys, urllib.request
from food_library import ids
from refresh_food import BLOCK, CHICKEN, EGG, UA
LISTS = """PLqEV-_y3ouuHbnTt4TBYc-cUh_Dxujg6j PL6U083AGYOa4-d-SfdgY2Usyxh8XJKze_ PLcPGv0F2G5CLm59KDTCmRNXITk8QhWJdk PLoGT--WQaVu9deafcPZ9IPLj_V-SC432k PL2k7M1jkTJsRE-A0U6_5puYc8eCEXA92w
PLoGT--WQaVu_LX8PKAE3R9onBLM9_K0E- PL6U083AGYOa6pC5KGQhiw29trqPNXNKsr PLHZSpdftDWvstaSIIHkEREHuKroe5uaUb PLoGT--WQaVu89x_klwpKVXP43hfM_WiCC PLeIkk6W4FhGRiVfcFHa7K9lzweVVSvieY PLnj9UGe965p3F-5OTqaQzQl3FyG7ts6fa
PLTZrezt5S--7svu-U9VSf1yxoLYVJL1_h PL9SjlvUytNc42GHgXmqEUZcY6CVhOf5EA PLcPGv0F2G5CI3-ZodjdYN5CvZff506_ub PL2PW-jonkigJ4tWXUfhMseoqSyQxhNfXI PL6U083AGYOa5ZyyG5pskR7KQ5xKahXTvU PL6U083AGYOa7DpGXXSYl93JhlDSqvdio_
PLHZSpdftDWvu-I_XydhhKPS3HTbXN65z5""".split()
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "lists.json")
H = {**UA, "Accept-Language": "en-US,en;q=0.9", "Cookie": "SOCS=CAI; CONSENT=YES+1"}
FOOD_WORD = re.compile(r"cup|tbsp|tsp|spoon|gram|\bgms?\b|\d\s?g\b|onion|tomato|salt|dal|rice|oil|ginger|garlic|chilli|కప్|స్పూన్|టేబుల్|ఉప్పు|ಕಪ್|ಚಮಚ|ಉಪ್ಪು", re.I)


def get(u, body=None):
    r = urllib.request.Request(u, headers={**H, **({"Content-Type": "application/json"} if body else {})}, data=json.dumps(body).encode() if body else None)
    with urllib.request.urlopen(r, timeout=30) as f:
        return f.read().decode("utf-8", "replace")


def walk(o, k):
    if isinstance(o, dict):
        for a, b in o.items():
            if a == k:
                yield b
            yield from walk(b, k)
    elif isinstance(o, list):
        for b in o:
            yield from walk(b, k)


def items(j):
    out = []
    for v in walk(j, "playlistVideoRenderer"):
        out.append((v.get("videoId"), "".join(r["text"] for r in v.get("title", {}).get("runs", [])), "".join(r["text"] for r in v.get("shortBylineText", {}).get("runs", [])), int(v.get("lengthSeconds") or 0)))
    for v in walk(j, "lockupViewModel"):
        m = v.get("metadata", {}).get("lockupMetadataViewModel", {}); by = [p.get("text", {}).get("content", "") for p in walk(m.get("metadata", {}), "metadataParts") for p in p]
        d = next((b.get("text") for b in walk(v, "thumbnailBadgeViewModel") if re.match(r"^[\d:]+$", b.get("text", ""))), "0"); s = 0
        for q in d.split(":"):
            s = s * 60 + int(q)
        if v.get("contentId") and len(v["contentId"]) == 11:
            out.append((v["contentId"], m.get("title", {}).get("content", ""), by[0] if by else "", s))
    return out


def plist(p):
    try:
        t = get("https://www.youtube.com/playlist?list=" + p + "&hl=en")
        j = json.loads(re.search(r"var ytInitialData = (\{.*?\});</script>", t, re.S)[1]); L = items(j)
        name = next((m.get("title", "") for m in walk(j, "playlistMetadataRenderer")), "")
        key, ver = re.search(r'"INNERTUBE_API_KEY":"([^"]+)"', t), re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"', t)
        for _ in range(4):
            c = [x["token"] for x in walk(j, "continuationCommand") if isinstance(x, dict) and x.get("token")]
            if not c or not key:
                break
            j = json.loads(get("https://www.youtube.com/youtubei/v1/browse?key=" + key[1], {"context": {"client": {"clientName": "WEB", "clientVersion": ver[1], "hl": "en"}}, "continuation": c[-1]})); m = items(j)
            if not m:
                break
            L += m
        return p, name, L
    except Exception as e:
        print("list", p, type(e).__name__, e)
        return p, "", []


def about(v):
    try:
        t = get("https://www.youtube.com/watch?v=" + v + "&hl=en"); m = re.search(r'"shortDescription":"((?:[^"\\]|\\.)*)"', t) or re.search(r'"attributedDescription":\{"content":"((?:[^"\\]|\\.)*)"', t)
        d = json.loads('"' + m[1] + '"') if m else ""
        return v, [re.sub(r"\s+", " ", l).strip()[:90] for l in d.split("\n") if FOOD_WORD.search(l) and "http" not in l][:28]
    except Exception:
        return v, []


def main():
    seen, meta = {}, {}
    with cf.ThreadPoolExecutor(5) as ex:
        for p, name, L in ex.map(plist, LISTS):
            meta[p] = [name, len(L)]
            for i, (v, t, ch, s) in enumerate(L):
                if v and t and v not in seen:
                    seen[v] = dict(id=v, t=re.sub(r"[#@]\S+", "", t).strip(" |")[:140], ch=ch[:40], s=s, p=p)
        print(json.dumps(meta, ensure_ascii=False))
        ok = [x for x in seen.values() if not (BLOCK.search(x["t"]) or CHICKEN.search(x["t"]) or EGG.search(x["t"])) and not 0 < x["s"] < 62 and x["id"] not in set(ids())]
        old = {}
        try:
            old = {x["id"]: x for x in json.load(open(OUT, encoding="utf-8"))["L"]}
        except Exception:
            pass
        todo = [x["id"] for x in ok if not old.get(x["id"], {}).get("g")][:900]
        ing = dict(ex.map(about, todo))
    for x in ok:
        x["g"] = ing.get(x["id"]) or old.get(x["id"], {}).get("g") or []
    print("videos", len(seen), "passed", len(ok), "with ingredients", sum(bool(x["g"]) for x in ok))
    if len(ok) >= len(old) * .7 and ok:
        json.dump(dict(read=dt.date.today().isoformat(), lists=meta, L=ok), open(OUT, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
