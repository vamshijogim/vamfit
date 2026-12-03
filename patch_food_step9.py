# -*- coding: utf-8 -*-
"""Step 9 (2026-12-02): three real meals a day from the five chosen YouTube channels, picked by date in the page."""
import os, re, shutil
H = os.path.dirname(os.path.abspath(__file__))
def rd(n): return open(os.path.join(H, n), encoding="utf-8").read()
def wr(n, s): open(os.path.join(H, n), "w", encoding="utf-8").write(s)
def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70])
    return s.replace(a, b)

# food_library: protein floor
f = rd("food_library.py")
f = one(f, '"1 cup rajma, 1/2 cup rice, 1/2 cup Greek yogurt, 1 cup salad", items=[("Legume curry, 1 cup", 1), ("Rice, cooked, 1/2 cup", 1), (GH, 1)',
           '"1 cup rajma, 1/2 cup rice, 1 cup Greek yogurt, 1 cup salad", items=[("Legume curry, 1 cup", 1), ("Rice, cooked, 1/2 cup", 1), (GY, 1)')
f = one(f, '3/4 cup rice, 1/2 cup dal, 1 cup raita", items=[("Paneer, 100 g", 1), (RICE, 0.75), (OIL, 1), (DAL, 0.5)',
           '3/4 cup rice, 3/4 cup dal, 1 cup raita", items=[("Paneer, 100 g", 1), (RICE, 0.75), (OIL, 1), (DAL, 0.75)')
wr("food_library.py", f)

# build_card
b = rd("build_card.py")
b = one(b, "from plan_library import MEALS, meal_totals, day_spec, YOGA, YT", "from plan_library import day_spec, YOGA, YT\nfrom food_library import page_data")
i, j = b.index("meals = {}"), b.index("yoga = {")
b = b[:i] + b[j:]
b = one(b, '"meals": meals,', '"food": page_data(),')
wr("build_card.py", b)

# template
t = rd("gym_card_template.html")
shutil.copy(os.path.join(H, "gym_card_template.html"), os.path.join(H, "gym_card_template.before-step9.html"))
t = one(t, 'snack: "15:30", dinner: "18:10",', 'breakfast: "08:30", lunch: "12:30", snack: "15:30", dinner: "18:10",')
t = one(t, "// ---------------- Hour-by-hour guide\n", r'''// ---------------- Food (step 9): each date picks its own breakfast, lunch and dinner from the five channels' pools
let FOOD = { dead: [], new: [], checked: "" };
try { FOOD = { ...FOOD, ...JSON.parse(localStorage.getItem("foodCache") || "{}") }; } catch (e) {}
const swapKey = (t, slot) => `swap${key(t)}${slot}`;
const swapOf = (t, slot) => { try { return +(localStorage.getItem(swapKey(t, slot)) || 0); } catch (e) { return 0; } };
function foodPick(pool, n, t, slot) {
  const P = DATA.food.pools[pool], L = P.length; let i = (((n + swapOf(t, slot)) % L) + L) % L;
  for (let k = 0; k < L && FOOD.dead.includes(P[i][0]); k++) i = (i + 1) % L; // a removed video is skipped
  const [id, ch, name, kind] = P[i], K = DATA.food.kind[kind];
  return { id, ch: DATA.food.ch[ch], name, kind, plate: K.plate, prep: K.prep, buy: K.buy, n: K.n, url: `https://www.youtube.com/watch?v=${id}` };
}
function foodDay(t) {
  const n = Math.round(t / DAY), w = weekOf(t), i = dow(t), pool = DATA.food.dinner[i];
  const turn = pool === "veg" ? w * 3 + (i === 0 ? 0 : i === 3 ? 1 : 2) : pool === "chicken" ? w * 2 + (i === 4 ? 0 : 1) : w;
  const b = foodPick("breakfast", n, t, "b"), l = foodPick("lunch", n, t, "l"), d = foodPick(pool, turn, t, "d");
  const s = DATA.food.snacks[((n % 3) + 3) % 3], sum = k => DATA.food.fixed[k] + b.n[k] + l.n[k] + d.n[k] + s.n[k];
  return { b, l, d, s, kcal: Math.round(sum(0)), p: Math.round(sum(1)), type: { veg: "Veg", paneer: "Veg (paneer)", egg: "Egg", chicken: "Chicken" }[pool] };
}
function shopList(t) { const set = new Set(); for (let k = 0; k < 7; k++) { const f = foodDay(t + k * DAY); for (const x of [f.b, f.l, f.d]) x.buy.split(", ").forEach(y => set.add(y.trim().replace(/^./, c => c.toUpperCase()))); } return [...set].sort(); }
function loadFood() {
  fetch("food.json?t=" + Math.floor(Date.now() / 3600e3), { cache: "no-store" }).then(r => r.ok ? r.json() : null).then(j => {
    if (!j || !Array.isArray(j.dead)) return;
    const was = JSON.stringify(FOOD); FOOD = { dead: j.dead, new: j.new || [], checked: j.checked || "" };
    try { localStorage.setItem("foodCache", JSON.stringify(FOOD)); } catch (e) {}
    if (JSON.stringify(FOOD) !== was && view === "day") render();
  }).catch(() => {});
}
// ---------------- Hour-by-hour guide
''')
t = one(t, "items = [], m = DATA.meals[d];", "items = [], m = foodDay(t);")
t = one(t, 'add(at(R.wake) + 40, "Ragi ganji + saunf water", "food");',
        'add(at(R.wake) + 40, "Ragi ganji + saunf water", "food");\n  add(at(R.breakfast), `Breakfast: ${esc(m.b.name)}`, "food", i < 5 ? "Pack it if you\'re at the office." : "");\n  add(at(R.lunch), `Lunch: ${esc(m.l.name)}`, "food", i < 5 ? "Pack it if you\'re at the office." : "");')
assert t.count('`Snack: ${esc(m.snack.split(":")[0])}`') == 2
t = t.replace('`Snack: ${esc(m.snack.split(":")[0])}`', '`Snack: ${esc(m.s.t)}`')
t = one(t, "`Dinner: ${esc(m.dish)}`", "`Dinner: ${esc(m.d.name)}`")
t = one(t, '<div class="grid2">${time("routine.snack", "Snack")}', '<div class="grid2">${time("routine.breakfast", "Breakfast")}${time("routine.lunch", "Lunch")}</div>\n      <div class="grid2">${time("routine.snack", "Snack")}')
i = t.index("function foodCard(t, open) {"); j = t.index("function updateProgress()")
t = t[:i] + r'''function foodCard(t, open) {
  const i = dow(t), m = foodDay(t), isGym = GYM_DAYS.includes(i), x = foodDay(t + DAY), R = S.routine;
  const row = (when, label, slot, f) => `<tr><td>${when}</td><td><b>${label}: <a href="${f.url}" target="_blank" rel="noopener">${esc(f.name)}</a></b><br>
    <span class="src">▶ ${esc(f.ch)}</span> · your plate: ${esc(f.plate)} <button type="button" class="swap" data-t="${t}" data-slot="${slot}" aria-label="Swap ${label.toLowerCase()} for another dish">↻ swap</button></td></tr>`;
  const news = FOOD.new.slice(0, 8).map(v => `<li><a href="https://www.youtube.com/watch?v=${esc(v.id)}" target="_blank" rel="noopener">${esc(v.t)}</a><br><span class="src">${esc(DATA.food.ch[v.ch] || "")} · ${esc(v.meal)} · ${esc(v.days)}</span></li>`).join("");
  return `<section class="card"><details${open ? " open" : ""}><summary>Food · ${esc(m.type)} · ~${m.kcal.toLocaleString()} kcal / ${m.p} g</summary><table><tbody>
    ${i === 4 ? `<tr><td>5:10 AM</td><td>Optional weigh-in</td></tr>` : ""}
    <tr><td>5:40 AM</td><td>Ragi ganji + saunf water</td></tr>
    ${row(T(R.breakfast), "Breakfast", "b", m.b)}${row(T(R.lunch), "Lunch", "l", m.l)}
    <tr><td>${T(R.snack)}</td><td><b>Snack:</b> ${esc(m.s.t)}</td></tr>
    <tr><td>${isGym ? T(R.gymEnd) : "5:15 PM"}</td><td>Whey, 1 scoop</td></tr>
    ${row(T(R.dinner), "Dinner", "d", m.d)}
    <tr><td>Tonight</td><td>For tomorrow: <b>${esc(x.b.name)}</b> (${esc(x.b.prep)}) · <b>${esc(x.l.name)}</b> (${esc(x.l.prep)}) · <b>${esc(x.d.name)}</b> (${esc(x.d.prep)})</td></tr></tbody></table>
    <p class="note">1 tsp oil per dish, half the salt, no sugar or jaggery, whatever the video uses. Skip eggs and meat on veg days.</p>
    <details class="sub"><summary>Shopping for the next 7 days</summary><p>${esc(shopList(t).join(" · "))}</p><p class="note">Every week: Greek yogurt, whey, ragi flour, buttermilk, saunf, onions, tomatoes, curry leaves, lemons, 7 fruits.</p></details>
    ${news ? `<details class="sub"><summary>New on the five channels</summary><ul class="news">${news}</ul><p class="note">Matched by title only: check the recipe before cooking.${FOOD.checked ? " Checked " + esc(FOOD.checked) + "." : ""}</p></details>` : ""}
    </details></section>`;
}
document.getElementById("main").addEventListener("click", e => {
  const el = e.target.closest && e.target.closest("button.swap"); if (!el) return;
  const k = swapKey(+el.dataset.t, el.dataset.slot); let n = 0; try { n = +(localStorage.getItem(k) || 0); localStorage.setItem(k, n + 1); } catch (err) {}
  const y = scrollY; render(); const fc = [...document.querySelectorAll("#main details")].find(q => /^Food/.test((q.querySelector("summary") || {}).textContent || "")); if (fc) fc.open = true; scrollTo(0, y);
});

''' + t[j:]
t = one(t, "li.mv .wt {", '''button.swap { font: inherit; font-size: .78rem; padding: 2px 8px; border: 1px solid currentColor; border-radius: 999px; background: transparent; color: inherit; opacity: .8; cursor: pointer }
.src { opacity: .75; font-size: .85rem }
details.sub { margin-top: 8px } details.sub > summary { font-size: .92rem } ul.news { padding-left: 1.1em; margin: 6px 0 } ul.news li { margin: 6px 0 }
li.mv .wt {''')
assert t.count("\nloadWx();") == 1
t = t.replace("\nloadWx();", "\nloadWx();\nloadFood();\ndocument.addEventListener(\"visibilitychange\", () => { if (!document.hidden) loadFood(); });", 1)
assert "DATA.meals" not in t
wr("gym_card_template.html", t)

s = rd("build_site.py")
s = re.sub(r'const C = "vamfit-v(\d+)"', lambda m: 'const C = "vamfit-v%d"' % (int(m.group(1)) + 1), s)
wr("build_site.py", s)
print("step 9 patched")
