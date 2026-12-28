# -*- coding: utf-8 -*-
"""Picks one real YouTube video (and two spares) for every exercise and dinner dish that used to open a search page.
No AI, no key, Python stdlib only. Runs inside the daily food job: a few names a day, so every name is looked at again about once a month.
A pick is replaced only when its video is gone. If YouTube cannot be read, yesterday's list stays. Writes docs/videos.js.
  python3 pick_videos.py          the oldest 25 names        python3 pick_videos.py all     every name without a pick
  python3 pick_videos.py short    12/28: moves whose video is long, or of unknown length, get a short one (about a minute)
  python3 pick_videos.py list     prints the picks           python3 pick_videos.py --test  checks the choosing rules"""
import concurrent.futures as cf, datetime as dt, json, math, os, re, sys, time, urllib.error, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'docs', 'videos.js'); PAGE = os.path.join(HERE, 'docs', 'index.html')
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x64) AppleWebKit/537.36 Chrome/130 Safari/537.36', 'Accept-Language': 'en-US,en'}
STOP = set('the a an and or of with for to on in at how do proper form beginner beginners recipe recipes style your exercise minute min 5 gym video easy slow slowly correct technique tutorial x per'.split())
SYN = {'dumbbell': 'db', 'db': 'dumbbell', 'barbell': 'bb', 'bb': 'barbell', 'pulldown': 'pulldowns', 'curry': 'masala', 'paneer': 'panneer', 'brinjal': 'eggplant', 'okra': 'bendakaya'}
TRUST = re.compile(r'squat university|athlean|jeff nippard|scottherman|renaissance|buff dudes|mayo|nhs|physio|bob ?& ?brad|yoga with adriene|nuffield|puregym|planet fitness|muscle ?& ?strength|bodybuilding\.com|howcast|livestrong|jeremy ethier|colossus|hebbars|vahchef|vismai|your food lab|yummy|kabita|swasthi|cook with|sanjeev|ranveer|nisha madhulika|archana|cooking shooking|hot thai|pailin|marion|shaolin|qigong|yoqi|karate', re.I)
MEAT = re.compile(r'chicken|mutton|lamb|beef|pork|\bfish|prawn|shrimp|\begg|crab|seafood|kodi|gosht|keema', re.I)
BADT = re.compile(r'\bfail|prank|reaction|mukbang|vlog|asmr|\bsong\b|trailer|podcast|\blive\b|compilation|funny|blender|roblox|vs\.? |f\*|fuck|shit|\bsexy?\b|bikini', re.I)

KIDBAD = re.compile(r'weight|burn|\bfat\b|calorie|slim|skinny|thigh|challenge|belly|\babs\b', re.I)  # the girls' moves: about moving, never about looks
KIDS = ['march in place', 'squat to a chair', 'wall push-up', 'glute bridge', 'step-back lunge', 'knee plank', 'jumping jacks', 'side step', 'air punches', 'cat and cow', 'rest pose', 'forward fold', 'heel raise', 'side leg lift', 'standing twist', 'reach and bend']
SAY = {  # a clearer name to search for, when the app's own name finds nothing or the wrong thing
 'agility ladder one-foot run': 'agility ladder one foot in each', 'calf and quad cool down': 'calf and quad stretch', 'crane stance': 'one leg balance exercise', 'hip and hamstring cool down': 'hip and hamstring stretch',
 'how to do side step': 'step touch exercise', 'how to do side leg lift': 'standing side leg raise', 'how to do air punches': 'shadow boxing beginners punches', 'how to do rest pose': 'child pose yoga beginners', 'kalaripayattu amarcha': 'kalaripayattu amarcha', 'kalaripayattu kaal etuppu': 'kalaripayattu leg swing', 'karate kiba dachi': 'kiba dachi punches karate',
 'kendo shomen uchi': 'kendo suburi basics', 'malasana supported': 'malasana garland pose beginners', 'meen varuval': 'fish fry south indian recipe', 'nadi shodhana': 'nadi shodhana pranayama', 'nhk rajio taiso no. 1': 'radio taiso', 'nhk rajio taiso no. 2': 'radio taiso 2',
 'nishi health goldfish': 'goldfish exercise nishi', 'norwegian 4x4': 'norwegian 4x4 interval training', 'pallof press walk-out': 'pallof press walkout', 'rei-ho samurai': 'reiho japanese etiquette', 'reverse lunge from low step': 'deficit reverse lunge', 'long-lever plank': 'long lever plank exercise',
 'shaolin basic combination': 'shaolin five stances wu bu quan', 'shaolin front stretch kick': 'shaolin front stretch kick', 'shaolin leg stretch': 'shaolin leg stretch', 'stationary bike interval': 'stationary bike interval workout', 'zazen susokukan': 'zazen breath counting',
 'yi jin jing bowing': 'yi jin jing bowing', 'yi jin jing showing talons': 'yi jin jing talons wings', 'yi jin jing swinging the tail': 'yi jin jing swinging tail', 'dumbbell sumo deadlift': 'dumbbell sumo deadlift'}
def say(q): return next((v for k, v in SAY.items() if v and q.startswith(k)), None)
def core(q): return re.sub(r'\(.*?\)|\bwith (?:tofu|soya)\b|^superset:', ' ', q)  # the move or dish itself, without the small print
SESSION = re.compile(r'\bminutes?\b|warm ?up|cool down|interval|4x4|rajio taiso|walk after|walking pace|benefits|routine|flow|nidra|chanting|zazen|\bform 24\b', re.I)  # here the video IS the session, so its length is right
def quick(q, kind): return kind == 'move' and not SESSION.search(q)  # a move shown in about a minute, not a talk about it
OTHER = [r'\bmarch', r'smith', r'\b(single|one)[- ](leg|arm)', r'\bband', r'\breverse', r'\bdecline', r'\bincline', r'\bkneeling', r'\bseated', r'\bbarbell|\bbb\b', r'\bcable', r'\bjump', r'\bvs\b', r'\bwalk']
def halves(q): return [h.strip() + ' proper form' for h in core(q).replace('proper form', '').split(' + ')] if q.startswith('superset:') else []
def words(t): return [re.sub(r'(?<=\w{4})s$', '', w) for w in re.findall(r'[a-z0-9]+', t.lower()) if w not in STOP and len(w) > 1]
def norm(q): return re.sub(r'\s+', ' ', urllib.parse.unquote_plus(q)).strip().lower()

def queries():
    s = open(PAGE, encoding='utf8').read(); Q = {}
    for m in re.finditer(r'youtube\.com/results\?search_query=([\w+%.\-()\'*!~]+)', s): Q.setdefault(norm(m[1]), 'move')
    for m in re.finditer(r'\bYT\("([^"]+)"\)', s): Q.setdefault(norm(m[1]), 'move')
    for k in KIDS: Q['how to do ' + k + ' for beginners'] = 'move'
    d, _ = json.JSONDecoder().raw_decode(s[s.index('const SUPD = ') + 13:])
    for x in d['d'].values(): Q[norm(re.sub(r'\s*\(.*?\)', '', x[0]) + ' recipe')] = 'dish'
    return Q

def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25) as r: return r.read().decode('utf8', 'ignore')
def secs(t):
    n = 0
    for p in (t or '').split(':'): n = n * 60 + int(p or 0) if p.isdigit() else 0
    return n
def views(t):
    m = re.search(r'([\d.,]+)\s*([KMB]?)', t or ''); return float(m[1].replace(',', '') or 0) * {'': 1, 'K': 1e3, 'M': 1e6, 'B': 1e9}[m[2]] if m and re.search(r'\d', m[1]) else 0
def found(html):
    out = []
    for m in re.finditer(r'"videoRenderer":(?=\{"videoId":")', html):
        try: v, _ = json.JSONDecoder().raw_decode(html[m.end():])
        except ValueError: continue
        tx = lambda k: ''.join(r.get('text', '') for r in v.get(k, {}).get('runs', [])) or v.get(k, {}).get('simpleText', '')
        out.append({'id': v['videoId'], 't': tx('title'), 'c': tx('ownerText'), 's': secs(tx('lengthText')), 'v': views(tx('viewCountText'))})
    return out
def score(q, kind, x):
    A, B, E = words(core(q)) or words(q), set(words(x['t'])), words(q); B |= {SYN[w] for w in B if w in SYN}
    if not A or not x['s'] or BADT.search(x['t']): return -1
    hit = sum(w in B or any(len(w) > 4 and b.startswith(w[:5]) for b in B) for w in A) / len(A)
    more = sum(w in B for w in E) / len(E)
    lo, hi = (12, 480) if quick(q, kind) else (20, 900) if kind == 'move' else (60, 1500)
    if hit < (.66 if kind == 'move' else .5) or not lo <= x['s'] <= hi or x['v'] < 1000: return -1
    if kind == 'move': more -= sum(1 for w in OTHER if re.search(w, x['t'], re.I) and not re.search(w, q, re.I))  # another version of the move
    if kind == 'dish' and not MEAT.search(q) and MEAT.search(x['t']): return -1
    return hit * 6 + more * 2 + min(7, math.log10(x['v'])) + (1.2 if TRUST.search(x['c']) else 0) + (0 if not quick(q, kind) else 5 if x['s'] <= 75 else 4 if x['s'] <= 120 else 2.5 if x['s'] <= 180 else 1 if x['s'] <= 240 else -3) + (.4 if re.search(r'how to|proper|form|recipe', x['t'], re.I) else 0)
def choose(q, kind, L): return [x for z, x in sorted(((score(q, kind, x), x) for x in {x['id']: x for x in L}.values()), key=lambda p: -p[0]) if z > 0][:3]
def alive(i):  # True, False (gone), None (could not tell)
    try: get('https://www.youtube.com/oembed?format=json&url=' + urllib.parse.quote('https://www.youtube.com/watch?v=' + i, safe='')); return True
    except urllib.error.HTTPError as e: return False if e.code in (400, 404) else None
    except Exception: return None
def load():
    try: return json.loads(re.search(r'window\.VFV=(\{.*\});', open(OUT, encoding='utf8').read())[1])
    except Exception: return {}
JS = '''/* Made by pick_videos.py: one chosen video and two spares for each exercise and dinner dish. [[id, title, channel], ...], day checked */
window.VFV=%s;
/* gives the chosen video for a YouTube search link; any other link stays as it is */
window.VFVID=u=>{const m=/youtube\\.com\\/results\\?search_query=(.+)$/.exec(u||"");if(!m)return u;let q;try{q=decodeURIComponent(m[1].replace(/\\+/g," "))}catch(e){return u}const x=VFV[q.replace(/\\s+/g," ").trim().toLowerCase()];return x&&x[0][0]?"https://www.youtube.com/watch?v="+x[0][0][0]:u};
/* the spare videos for a link that VFVID gave */
window.VFVMORE=u=>{const i=(/[?&]v=([\\w-]{11})/.exec(u||"")||[])[1];if(!i)return[];for(const k in VFV)if(VFV[k][0][0]&&VFV[k][0][0][0]===i)return VFV[k][0].slice(1);return[]};
'''
def save(D):
    t = JS % json.dumps(D, ensure_ascii=False, separators=(',', ':'), sort_keys=True).replace('</', '<\\/')
    open(OUT, 'w', encoding='utf8').write(t)
def one(q, kind, old):
    try:
        if old and old[0]:
            keep = [v for v in old[0] if alive(v[0]) is not False]
            if len(keep) == len(old[0]) and not FORCE: return q, keep, 'kept'
            if keep and not FORCE: return q, keep, 'one gone'
        q0, q = q, say(q) or q
        U = 'https://www.youtube.com/results?hl=en&gl=US&search_query='
        look = lambda z: [x for x in (found(get(U + urllib.parse.quote_plus(z) + '&sp=EgIYAQ%3D%3D')) if quick(q0, kind) else []) + found(get(U + urllib.parse.quote_plus(z))) if not (q0.startswith('how to do ') and KIDBAD.search(x['t']))]
        L, P = look(q), []
        if not L: return q0, None, 'not readable'
        if halves(q0): P = [y for h in halves(q0) for y in choose(h, kind, look(h))[:1]]  # a superset gets one video for each half
        else: P = choose(q, kind, L) or choose(core(q), kind, look(core(q)))
        P = [x for x in P if alive(x['id']) is not False]
        return q0, [[x['id'], x['t'][:90], x['c'][:40], x['s']] for x in P], 'picked' if P else 'nothing good enough'
    except Exception as e: return locals().get('q0', q), None, type(e).__name__
FORCE = False
def swapped(q, v): return quick(q, 'move') and v and any(re.search(w, v[0][1], re.I) and not re.search(w, q, re.I) for w in OTHER)
def main(mode):
    global FORCE; FORCE = mode in ('fix', 'short', 'other')
    Q, D, day = queries(), load(), dt.date.today().isoformat(); D = {k: v for k, v in D.items() if k in Q}
    v = lambda q: D.get(q, [[]])[0]
    weak = lambda q: not v(q) or say(q) or len(v(q)) < 2 or score(q, Q[q], {'t': v(q)[0][1], 'c': v(q)[0][2], 's': 200, 'v': 1e5}) < 0
    long = lambda q: quick(q, Q[q]) and v(q) and any(len(x) < 4 for x in v(q))  # chosen before lengths were looked at
    todo = [q for q in Q if long(q)] if mode == 'short' else [q for q in Q if Q[q] == 'move' and swapped(q, v(q))] if mode == 'other' else [q for q in Q if not v(q)] if mode == 'all' else [q for q in Q if weak(q)] if mode == 'fix' else sorted(Q, key=lambda q: D.get(q, [[], ''])[1])[:25]
    end, N, bad = time.time() + (float(sys.argv[2]) if len(sys.argv) > 2 else 240), {}, 0
    with cf.ThreadPoolExecutor(3) as ex:
        for i in range(0, len(todo), 9):
            if time.time() > end or bad >= 9: break
            for q, L, why in ex.map(lambda q: one(q, Q[q], D.get(q)), todo[i:i + 9]):
                N[why] = N.get(why, 0) + 1
                if L is None: bad += 1
                else:
                    bad = 0
                    if L or not v(q): D[q] = [L, day]
                    else: D[q] = [[x[:3] + [999] for x in v(q)], day]  # nothing shorter: the old one stays
            time.sleep(1)
    if D: save(D)
    print('names', len(Q), 'with a video', sum(1 for v in D.values() if v[0]), N)
def test():
    V = lambda t, s=200, v=1e6, c='X': {'id': 'a' * 11, 't': t, 'c': c, 's': s, 'v': v}
    assert score('leg press proper form', 'move', V('How to do the Leg Press')) > 0 and score('leg press proper form', 'move', V('Funny gym fail')) < 0
    assert score('palak dal recipe', 'dish', V('Palak Dal | Spinach dal')) > 0 and score('palak dal recipe', 'dish', V('Palak chicken dal')) < 0
    assert score('chicken curry recipe', 'dish', V('Chicken Curry')) > 0 and score('leg press proper form', 'move', V('Leg press', 5000)) < 0
    assert choose('leg press proper form', 'move', [V('How to do the Leg Press', 420, 9e6), {**V('Leg Press form', 45, 5e4), 'id': 'b' * 11}])[0]['s'] == 45 and score('5 minute gym warm up', 'move', V('5 minute gym warm up', 330)) > 0
    print('rules right')
if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a == '--test': test()
    elif a == 'list':
        for q, v in sorted(load().items()): print(q, '|', ' || '.join(x[1] + ' (' + x[2] + ', ' + str(x[3] if len(x) > 3 else '?') + ' s)' for x in v[0][:1]) or 'NONE')
    else: main(a)  # 'fix' chooses again where the title does not match well
