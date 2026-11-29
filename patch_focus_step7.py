# -*- coding: utf-8 -*-
"""Step 7 (2026-11-29, Vamshi chose 'Both'): impact over filler + a weight log.
1) Gym days: 3 main lifts (4-week blocks), 2 accessories, 1 ab move, conditioning finisher; arm supersets,
   the hip-abductor and posterior-chain extras and Friday's agility drills are out; Wednesday agility is shortened.
2) Every main lift gets a log (lb + reps on the last set) and a target: hit the top of the rep range -> add weight."""
import os, re, shutil
HERE = os.path.dirname(os.path.abspath(__file__))

# ---- plan_library.py ----
p = os.path.join(HERE, "plan_library.py"); s = open(p, encoding="utf-8").read()
assert "_focus" not in s
shutil.copy(p, os.path.join(HERE, "plan_library.before-step7.py"))
s = s.replace("    title, secs = _gym_spec(day)\n", "    title, secs = _focus(day, *_gym_spec(day))\n", 1)
s = s.replace("def _gym_spec(day):", '''# Step 7: focus on impact. (slot that becomes a 3rd main lift, slot dropped) in each "2)" section.
FOCUS = {"Monday": (3, 5), "Tuesday": (2, 4), "Thursday": (2, 5), "Friday": (2, 4)}
DAY_I = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4}


def _to_main(sl):
    return dict(e=4, o=sl["o"], p=[[dict(m, tag="Anchor") for m in ch] for ch in sl["p"]])


def _singles(sl, o):
    seen, moves = set(), []
    for ch in sl["p"]:
        for m in ch:
            if m["name"] not in seen:
                seen.add(m["name"]); moves.append(m)
    return dict(e=1, o=o, p=[[m] for m in moves])


def _focus(day, title, secs):
    title = title.replace(", arms", "").replace("agility finisher", "cardio finisher")
    out = []
    for name, slots in secs:
        if name.startswith("2)") and day in FOCUS:
            a, d = FOCUS[day]
            slots = [(_to_main(sl) if i == a else sl) for i, sl in enumerate(slots) if i != d]
        elif "Abs" in name:
            slots = [_singles(slots[0], DAY_I[day] * 2)]
            name = re.sub(r"\\(~\\d+ min\\)", "(1 move, ~4 min)", name)
        elif name.startswith("2) Agility"):
            slots = [dict(slots[0], p=[ch[:2] for ch in slots[0]["p"]])]
            name = "2) Agility (~8 min, walk-jog pace)"
        elif name.startswith("4) Agility finisher"):
            name, slots = "4) Finisher (cardio for belly fat + glucose)", [W(HIIT, BIKE, ROW, ELLIP, INCL, o=1)]
        out.append((name, slots))
    return title, out


def _gym_spec(day):''', 1)
if "\nimport re" not in s:
    s = "import re\n" + s
open(p, "w", encoding="utf-8").write(s)

# ---- template: weight log on main lifts ----
t = os.path.join(HERE, "gym_card_template.html"); h = open(t, encoding="utf-8").read()
assert "liftHtml" not in h
shutil.copy(t, os.path.join(HERE, "gym_card_template.before-step7.html"))
row = '<div class="row"><span class="sets">${esc(m.s)}</span>${wt}${restTxt}</div></div>'
assert h.count(row) == 1
h = h.replace(row, '<div class="row"><span class="sets">${esc(m.s)}</span>${wt}${restTxt}</div>${m.t === "Anchor" ? liftHtml(m, key(t)) : ""}</div>')
css_anchor = "li.mv .wt {"
assert css_anchor in h
h = h.replace(css_anchor, '''li.mv .log { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin-top: 6px }
li.mv .log .hint { flex-basis: 100%; font-size: .8rem; opacity: .85 }
li.mv .log input { width: 4.6em; font: inherit; font-size: .9rem; padding: 4px 6px; border: 1px solid currentColor; border-radius: 6px; background: transparent; color: inherit; opacity: .9 }
li.mv .wt {''', 1)
JS = '''// Step 7: weight log for main lifts (kept on this device). Hit the top of the rep range on the last set -> add weight next time.
const LIFT = n => { try { return JSON.parse(localStorage.getItem("lift:" + n) || "[]"); } catch (e) { return []; } };
function liftHint(m, d) {
  const prev = LIFT(m.n).filter(x => x.d < d).pop();
  if (!prev) return "First time: pick a weight where the last 2 reps are hard, then log it below.";
  const top = Math.max(...(((m.s.split(" x ")[1] || "").match(/\\d+/g)) || ["0"]).map(Number));
  const step = /Leg Press|Hack|Deadlift|Hip Thrust|Squat|Glute Bridge/i.test(m.n) ? 10 : 5;
  const when = `${+prev.d.slice(4, 6)}/${+prev.d.slice(6)}`;
  return prev.r >= top ? `Last time (${when}): ${prev.lb} lb x ${prev.r}. Today try ${prev.lb + step} lb.`
                       : `Last time (${when}): ${prev.lb} lb x ${prev.r}. Today: same ${prev.lb} lb, beat ${prev.r} reps.`;
}
function liftHtml(m, d) {
  const c = LIFT(m.n).find(x => x.d === d) || {};
  return `<div class="log" data-k="${esc(m.n)}" data-d="${d}"><span class="hint">${esc(liftHint(m, d))}</span>
    <input class="lift" data-f="lb" inputmode="decimal" placeholder="lb" aria-label="Weight used, lb" value="${c.lb ?? ""}">
    <input class="lift" data-f="r" inputmode="numeric" placeholder="reps" aria-label="Reps on the last set" value="${c.r ?? ""}">
    <span class="hint" style="flex-basis:auto">reps on last set</span></div>`;
}
document.getElementById("main").addEventListener("change", e => {
  const el = e.target; if (!el.classList || !el.classList.contains("lift")) return;
  const box = el.closest(".log"), k = box.dataset.k, d = box.dataset.d;
  const lb = parseFloat(box.querySelector('[data-f="lb"]').value), r = parseInt(box.querySelector('[data-f="r"]').value, 10);
  let hist = LIFT(k).filter(x => x.d !== d);
  if (lb > 0 && r > 0) hist.push({ d, lb, r });
  hist.sort((a, b) => (a.d < b.d ? -1 : 1));
  try { localStorage.setItem("lift:" + k, JSON.stringify(hist.slice(-40))); } catch (err) {}
});
loadWx();'''
assert h.count("\nloadWx();\n") == 1
h = h.replace("\nloadWx();\n", "\n" + JS + "\n", 1)
open(t, "w", encoding="utf-8").write(h)

b = os.path.join(HERE, "build_site.py"); x = open(b, encoding="utf-8").read()
x = re.sub(r'const C = "vamfit-v(\d+)"', lambda m: 'const C = "vamfit-v%d"' % (int(m.group(1)) + 1), x)
open(b, "w", encoding="utf-8").write(x)
print("step 7 patched")
