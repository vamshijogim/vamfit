# -*- coding: utf-8 -*-
"""Step 6b: the page now picks each week's moves itself from the pools (no 8-week loop, works forever).
build_card ships a move library + day specs; the template's dayData() builds any week on the phone."""
import os, shutil, re
HERE = os.path.dirname(os.path.abspath(__file__))

# --- build_card.py ---
p = os.path.join(HERE, "build_card.py"); s = open(p, encoding="utf-8").read()
assert "day_spec" not in s
a = s.index("weeks = {}"); b = s.index("meals = {}")
s = s.replace("from plan_library import MEALS, meal_totals, day_plan, YOGA, YT", "from plan_library import MEALS, meal_totals, day_spec, YOGA, YT")
s = s.replace("from start_weights import start_for", "from start_weights import START")
s = s[:a] + '''GEAR = re.compile(r"Cable|Machine|Dumbbell|\\bDB|Barbell|Smith|Kettlebell|Landmine|Leg Press|Hack|Pulldown|Pec|Curl|Row|Press|Carry|Deadlift|Fly|Extension|Med-Ball|Medicine|Plate|T-Bar|Trap", re.I)
def weight(m):
    if m["tag"] == "Home": return "-"
    if m["name"] in START: return START[m["name"]]
    if GEAR.search(m["name"]) and not re.search(r"Bodyweight|Push-Up|Inverted|Plank|Bug|Bird|Crawl|Taps", m["name"], re.I):
        return "Pick a weight: last 2 reps hard"
    return "Bodyweight"
lib, ids = [], {}
def mid(m):
    k = (m["name"], m["sets"], m["rest"], m["tag"], m["link"])
    if k not in ids:
        ids[k] = len(lib); lib.append({"n": m["name"], "s": m["sets"], "r": m["rest"], "w": weight(m), "t": m["tag"], "l": m["link"]})
    return ids[k]
plan = {}
for d in DAYS7:
    title, secs = day_spec(d)
    plan[d] = {"title": title, **META[d], "sections": [{"name": sec, "slots": [{"e": sl["e"], "o": sl["o"], "p": [[mid(m) for m in ch] for ch in sl["p"]]} for sl in slots]} for sec, slots in secs]}
''' + s[b:]
s = s.replace('json.dumps({"weeks": weeks,', 'json.dumps({"lib": lib, "plan": plan,')
s = s.replace("import sys, os, json", "import sys, os, json, re")
open(p, "w", encoding="utf-8").write(s)

# --- template ---
t = os.path.join(HERE, "gym_card_template.html"); h = open(t, encoding="utf-8").read()
shutil.copy(t, os.path.join(HERE, "gym_card_template.before-step6.html"))
old = "const dayData = t => DATA.weeks[(weekOf(t) - 1) % 8 + 1][DAYS[dow(t)]];"
assert h.count(old) == 1
h = h.replace(old, '''// Step 6: build any week from the pools. Main lifts (e=4) change every 4-week block; the rest weekly. Week 4 of a block = deload.
const dayData = t => {
  const wk = weekOf(t), D = DATA.plan[DAYS[dow(t)]], deload = (wk - 1) % 4 === 3;
  const pick = s => s.p[((s.e === 4 ? Math.floor((wk - 1) / 4) : wk - 1) + s.o) % s.p.length];
  const mv = i => { const m = DATA.lib[i]; if (!deload || !(m.t === "Anchor" || m.t === "New")) return m;
    const x = /^(\\d+) x (.*)$/.exec(m.s); if (!x || +x[1] < 2) return m;
    return { ...m, s: (x[1] - 1) + " x " + x[2], w: /^\\d/.test(m.w) ? m.w + " (deload: ~20% less)" : m.w }; };
  return { title: D.title + (deload ? " - DELOAD WEEK" : ""), when: D.when, job: D.job,
    sections: D.sections.map(s => ({ name: s.name, moves: s.slots.flatMap(sl => pick(sl)).map(mv) })) };
};''')
open(t, "w", encoding="utf-8").write(h)

# --- service-worker cache version ---
b = os.path.join(HERE, "build_site.py"); x = open(b, encoding="utf-8").read()
x = re.sub(r'const C = "vamfit-v(\d+)"', lambda m: 'const C = "vamfit-v%d"' % (int(m.group(1)) + 1), x)
open(b, "w", encoding="utf-8").write(x)
print("step 6b patched")
