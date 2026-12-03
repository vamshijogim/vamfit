# -*- coding: utf-8 -*-
"""Step 10 (2026-12-02): exercises keep changing for 15+ years with nobody touching them.
1) Every slot goes through its whole pool, then starts again in a NEW order each time (seeded by date, so phone and laptop agree);
   a move can't come back until at least half its pool has been used. This block (to Dec 27) is unchanged.
2) Warm-ups, cool-downs, activation and yoga rotate weekly too; the wall squat stays fixed (BP protocol).
3) Main lifts must be loadable (two weren't). Weight log: assisted machines count down; easy weeks don't raise the target."""
import os, re, shutil
H = os.path.dirname(os.path.abspath(__file__))
def rd(n): return open(os.path.join(H, n), encoding="utf-8").read()
def wr(n, s): open(os.path.join(H, n), "w", encoding="utf-8").write(s)
def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80])
    return s.replace(a, b)

# ---------------- plan_library
s = rd("plan_library.py"); assert "WARMS" not in s
shutil.copy(os.path.join(H, "plan_library.py"), os.path.join(H, "plan_library.before-step10.py"))
s = one(s, 'A("Half-Kneeling Single-Arm DB Press", "3 x 8/arm", "75 s", "Kneel, squeeze glute of the down knee, press straight up, ribs down.")',
           'A("Smith Machine Seated Shoulder Press (light)", "3 x 10", "90 s", "Back supported, bar to chin height, press up, don\'t arch. Exhale up.")')
s = one(s, 'M("Inverted Row (Smith bar)", "3 x 8-10", "60 s", "Bar at waist height, body straight, pull chest to the bar.")',
           'M("Seated Row Machine (neutral grip)", "3 x 8-10", "60 s", "Chest on the pad, elbows close, pull to the ribs, slow return.")')
i = s.index("# ---- Planned variation (step 6")
s = s[:i] + '''def _fx(name, dose, cue, q): return M(name, dose, "-", cue, q, "Fixed")
WARMS = [WARM,
    _fx("Elliptical warm-up + arm circles", "5 min easy", "Easy pace; 10 arm circles each way.", "elliptical warm up beginner form"),
    _fx("Treadmill walk warm-up + leg swings", "5 min easy", "Brisk easy walk, then 10 small leg swings each side holding the rail.", "treadmill walking warm up leg swings"),
    _fx("Rowing-machine warm-up + shoulder rolls", "5 min easy", "Light pulls, tall chest; 10 shoulder rolls each way.", "rowing machine beginner technique"),
    _fx("Stair-climber warm-up (slow) + hip circles", "4 min easy", "Slow steps, hands light; 10 hip circles each way.", "stairmaster beginner form")]
COOLS = [STRETCH,
    _fx("Cool-down: hips + hamstrings", "3-5 min", "Figure-4, half-kneeling hip flexor, seated hamstring - 30 s each, slow breathing.", "hip and hamstring cool down stretch 5 minutes"),
    _fx("Cool-down: chest + shoulders", "3-5 min", "Doorway chest, cross-body shoulder, triceps - 30 s each, slow breathing.", "upper body cool down stretch 5 minutes"),
    _fx("Cool-down: back + neck", "3-5 min", "Cat-cow, child's pose (head up), neck side stretch - 30 s each, slow breathing.", "back and neck cool down stretch 5 minutes"),
    _fx("Cool-down: calves + quads", "3-5 min", "Wall calf, standing quad, ankle circles - 30 s each, slow breathing.", "calf and quad cool down stretch 5 minutes")]
GLUTES = [_fx("Glute Bridge (bodyweight)", "2 x 12", "Feet flat, drive hips up, squeeze 1 s.", "glute bridge bodyweight proper form"),
    _fx("Bodyweight good morning (warm-up)", "2 x 10", "Hands on hips, push hips back, flat back, stand tall.", "bodyweight good morning form"),
    _fx("Side-lying clamshell (warm-up)", "2 x 12/side", "Feet together, open the top knee, hips still.", "clamshell exercise form"),
    _fx("Standing hip abduction (warm-up)", "2 x 12/side", "Hold a rail, leg straight out to the side, no leaning.", "standing hip abduction form"),
    _fx("Bodyweight box squat (warm-up)", "2 x 10", "Sit back to a bench, stand up, exhale up.", "bodyweight box squat form")]

''' + s[i:]
s = one(s, 'F(WARM, M("Glute Bridge (bodyweight)", "2 x 12", "30 s", "Feet flat, drive hips up, squeeze 1 s.", tag="Fixed"))', "W(*WARMS, o=4), W(*GLUTES)")
n = [0]
def warm(m): n[0] += 1; return "W(*WARMS, o=%d)" % (n[0] - 1)
s = re.sub(r"F\(WARM\)", warm, s); assert n[0] == 4, n
n = [0]
def cool(m): n[0] += 1; return "W(*COOLS, o=%d)" % (n[0] - 1)
s = re.sub(r"F\(STRETCH\)", cool, s); assert n[0] >= 4, n
# yoga pools (first = the video used so far)
i = s.index("YOGA = {"); j = s.index("}", i) + 1
s = s[:i] + '''YOGA_POOL = {
    "Tuesday": [("Hips + hamstrings (Boho Beautiful)", "w2TfswY2_rg"), ("Hips + hamstrings, slow flow (Kassandra)", "lQ7xA9dzwcA"),
        ("Low back + hamstrings (Adriene)", "2xF_teT2_V0"), ("Release hip tension (Charlie Follows)", "34ppQHbaHI8"), ("Sore legs, hips, lower back (Boho Beautiful)", "RFk9SDvhpHM"),
        ("Hips + lower back, beginner (Kassandra)", "ybgqdffxrQE"), ("Hips + spine (Charlie Follows)", "gk5DqDFbOBQ"), ("Yin, tight hips (Boho Beautiful)", "DYQHo7OboEM"),
        ("Tired legs, gentle (Kassandra)", "44HtKnUI5dU")],
    "Thursday": [("Neck + shoulders + upper back (Idan Kirshner)", "1BvRgpLC2vU"), ("Neck, shoulders, upper back (Jessica Richburg)", "gnVIx5z9-Fk"),
        ("Tension relief (Adriene)", "aKsu112bzHE"), ("Text neck (Adriene)", "JUP_YdYyfQw"), ("Chest, shoulders, back stretches (Kassandra)", "Jhh2WX-Ki7I"),
        ("Shoulders + spine (Charlie Follows)", "xpxnMbYoC5g"), ("Yin, neck + shoulders (Kassandra)", "uQQiFsm_qZI"), ("Better posture (Adriene)", "eQeNhnAHXP4")],
    "Saturday": [("Full-body morning flow (Charlie Follows)", "o347AwF9IDs"), ("Gentle flow for everyone (Jessica Richburg)", "YGkFlq-g_4Y"),
        ("Morning full-body stretch (Jessica Richburg)", "C9etpDm7f3c"), ("Morning yoga (Kassandra)", "hHhxKkskHDg"), ("Gentle full body, beginner (Charlie Follows)", "QcsvuCQd53k"),
        ("Morning yoga (Adriene)", "Is8tMCpv4F8"), ("Beginner full-body stretch (Boho Beautiful)", "Ex6Nv5gIa9Y"), ("Gentle beginner flow (Jessica Richburg)", "zA5oxYvIx0c")],
    "Sunday": [("Yoga for high blood pressure (BodyWisdom)", "F4u2AO60gzw"), ("Anxiety + stress (Adriene)", "hJbRpHZr_d0"), ("Gentle seated yoga (Jessica Richburg)", "nQwKKCqkJxg"),
        ("Yin for the nervous system (Kassandra)", "sVqH6qPDdh0"), ("Gentle + slow flow (Jessica Richburg)", "A9F2jdMvk0s"), ("Restorative, stress relief (Jessica Richburg)", "40bPxbFUCj4"),
        ("Yoga for diabetes (Adriene)", "fmh58tykgpo"), ("Restorative, relaxation (Yoga with Bird)", "tV2FuUq2tBQ")],
}
YOGA = {d: (v[0][0], "https://youtu.be/" + v[0][1]) for d, v in YOGA_POOL.items()}''' + s[j:]
a = s.index("    return dict(M(\"Yoga: \""); b = s.index("\n", a)
s = s[:a] + '''    return [dict(M("Yoga: " + n, "30 min", "-", YOGA_RULES, tag="Home"), link="https://youtu.be/" + v) for n, v in YOGA_POOL[day]]''' + s[b:]
assert s.count("F(_yoga(day))") == 3
s = s.replace("F(_yoga(day))", "W(*_yoga(day), o=0)")
wr("plan_library.py", s)

# ---------------- build_card
b = rd("build_card.py")
b = one(b, 'yoga = {d: {"name": v[0], "url": v[1]} for d, v in YOGA.items()}\n', "")
b = one(b, ', "yoga": yoga}', "}")
b = one(b, "    if GEAR.search(m", '    if m["tag"] == "Fixed": return "Bodyweight"\n    if GEAR.search(m')
wr("build_card.py", b)

# ---------------- template
t = rd("gym_card_template.html")
shutil.copy(os.path.join(H, "gym_card_template.html"), os.path.join(H, "gym_card_template.before-step10.html"))
i = t.index("// Step 6: build any week from the pools."); j = t.index("  const mv = i => {", i)
t = t[:i] + r'''// Step 10: build any week, for ever. Main lifts (e=4) change every 4-week block, the rest weekly; week 4 of a block = easy.
// Each slot uses its whole pool, then starts again in a new order (seeded, the same on every device).
const easyWeek = t => ((weekOf(t) - 6) % 4 + 4) % 4 === 3;
const rng = str => { let h = 2166136261; for (const c of str) h = Math.imul(h ^ c.charCodeAt(0), 16777619); let a = h >>> 0;
  return () => { a = (a + 0x6D2B79F5) | 0; let x = Math.imul(a ^ (a >>> 15), 1 | a); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296; }; };
const shuffled = (arr, r) => { const a = [...arr]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const PASSES = {};
function poolIndex(s, wk, id) {
  const L = s.p.length; if (L < 2) return 0;
  const n = s.e === 4 ? Math.floor((wk - 6) / 4) : wk - 6, first = k => (((s.e === 4 ? k + 2 : k + 5) + s.o) % L + L) % L;
  if (n < L) return first(n);
  const P = PASSES[id] || (PASSES[id] = [[...Array(L).keys()].map(first)]), c = Math.floor(n / L), keep = Math.floor(L / 2);
  while (P.length <= c) { // open each pass with moves NOT used in the second half of the last one
    const prev = P[P.length - 1], r = rng(id + ":" + P.length), old = shuffled(prev.slice(0, L - keep), r), head = old.slice(0, keep);
    P.push([...head, ...shuffled([...old.slice(keep), ...prev.slice(L - keep)], r)]);
  }
  return P[c][n % L];
}
const dayData = t => {
  const wk = weekOf(t), D = DATA.plan[DAYS[dow(t)]], deload = easyWeek(t);
  const pick = (s, id) => { const L = s.p.length; let i = poolIndex(s, wk, id);
    for (let k = 0; k < L && s.p[i].some(m => FOOD.dead.some(v => DATA.lib[m].l.endsWith("/" + v))); k++) i = (i + 1) % L; // a removed yoga video is skipped
    return s.p[i]; };
''' + t[j:]
t = one(t, "s.slots.flatMap(sl => pick(sl)).map(mv)", 's.slots.flatMap((sl, q) => pick(sl, `${dow(t)}.${z}.${q}`)).map(mv)')
t = one(t, "sections: D.sections.map(s => (", "sections: D.sections.map((s, z) => (")
# FOOD must exist before the first dayData call
i = t.index("let FOOD = {"); j = t.index("const swapKey")
blk = t[i:j]; t = t[:i] + t[j:]
k = t.index("// Step 10: build any week"); t = t[:k] + blk + t[k:]
t = one(t, "if (DATA.yoga[d]) add(at(R.yoga), `Yoga: ${esc(DATA.yoga[d].name)}`,",
           'const yg = w.sections.flatMap(x => x.moves).find(x => x.n.startsWith("Yoga: "));\n  if (yg) add(at(R.yoga), esc(yg.n),')
assert "DATA.yoga" not in t
i = t.index("function liftHint(m, d) {"); j = t.index("function liftHtml(m, d) {")
t = t[:i] + r'''const keyTime = d => Date.UTC(+d.slice(0, 4), +d.slice(4, 6) - 1, +d.slice(6));
function liftHint(m, d) {
  const prev = LIFT(m.n).filter(x => x.d < d && !x.e).pop(), assist = /Assisted/i.test(m.n), unit = assist ? "lb assist" : "lb";
  if (!prev) return assist ? "First time: set the assist so the last 2 reps are hard, then log the assist lb. Less assist = stronger."
                           : "First time: pick a weight where the last 2 reps are hard, then log it below.";
  const top = Math.max(...(((m.s.split(" x ")[1] || "").match(/\d+/g)) || ["0"]).map(Number));
  const step = assist || /Leg Press|Hack|Deadlift|Hip Thrust|Squat|Glute Bridge/i.test(m.n) ? 10 : 5;
  const when = `${+prev.d.slice(4, 6)}/${+prev.d.slice(6, 8)}/${prev.d.slice(2, 4)}`, last = `Last time (${when}): ${prev.lb} ${unit} x ${prev.r}.`;
  if (easyWeek(keyTime(d))) return assist ? `${last} Easy week: about ${prev.lb + 20} lb assist.` : `${last} Easy week: about ${Math.round(prev.lb * 0.8 / 5) * 5} lb.`;
  if (keyTime(d) - keyTime(prev.d) > 70 * DAY) return `${last} It's been a while: start ${assist ? "with 10-20 lb more assist" : "about 10% lighter"} and build up.`;
  if (prev.r >= top) return `${last} Today try ${assist ? Math.max(0, prev.lb - step) : prev.lb + step} ${unit}.`;
  return `${last} Today: same ${prev.lb} ${unit}, beat ${prev.r} reps.`;
}
''' + t[j:]
t = one(t, 'placeholder="lb" aria-label="Weight used, lb"', 'placeholder="${/Assisted/i.test(m.n) ? "assist" : "lb"}" aria-label="${/Assisted/i.test(m.n) ? "Assist used, lb" : "Weight used, lb"}"')
t = one(t, "if (lb > 0 && r > 0) hist.push({ d, lb, r });", "if ((lb > 0 || (lb === 0 && /Assisted/i.test(k))) && r > 0) hist.push(easyWeek(keyTime(d)) ? { d, lb, r, e: 1 } : { d, lb, r });")
wr("gym_card_template.html", t)

# ---------------- daily check: yoga videos too, and no versioned third-party action that can expire
r = rd("refresh_food.py")
r = one(r, "from food_library import CH, ids\n", "from food_library import CH, ids\nfrom plan_library import YOGA_POOL\n\nALL = ids() + [v for p in YOGA_POOL.values() for _, v in p]\n")
r = one(r, "ex.map(status, ids())", "ex.map(status, ALL)")
wr("refresh_food.py", r)
wr(os.path.join(".github", "workflows", "food.yml"), '''name: Daily food refresh
on:
  schedule:
    - cron: "17 9 * * *"   # about 3:17-4:17 AM Central, before the 5:40 AM start
  workflow_dispatch:
  push:
    branches: [main]
    paths: ["refresh_food.py", "food_library.py", "plan_library.py", ".github/workflows/food.yml"]
permissions:
  contents: write
concurrency: food
jobs:
  refresh:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      # Plain git and python only: no third-party action whose version can be retired.
      - env:
          TOKEN: ${{ github.token }}
        run: |
          git clone --depth 1 "https://x-access-token:${TOKEN}@github.com/${GITHUB_REPOSITORY}.git" app
          cd app
          python3 refresh_food.py
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add docs/food.json
          git diff --cached --quiet || git commit -m "Daily food refresh"
          git push || { git pull --rebase && git push; }
''')
x = rd("build_site.py")
x = re.sub(r'const C = "vamfit-v(\d+)"', lambda m: 'const C = "vamfit-v%d"' % (int(m.group(1)) + 1), x)
wr("build_site.py", x)
print("step 10 patched")
