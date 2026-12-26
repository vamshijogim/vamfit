/* Food choices from "About me now" (mana.me.v1, this device only). Used by the Food page and VamFit, so both show the same dinner.
   PREF.week(sup, food): moves egg, chicken and fish dinners to the chosen days. PREF.hide(food, sup, added): keys of dishes that hold a word on the "never show" list. With nothing chosen, nothing changes. */
(function () {
  'use strict';
  var STD = '0,3,5';
  var GV = /[?&]view=1(?:&|$)/.test(location.search) && /\/food\//.test(location.pathname); // the family's reading view of the menu
  function me() { try { var o = GV ? (JSON.parse(localStorage.getItem('gm.menu') || '{}').me) : JSON.parse(localStorage.getItem('mana.me.v1') || '{}'); return o && typeof o === 'object' ? o : {}; } catch (e) { return {}; } }
  function re() { var L = String(me().no || '').toLowerCase().split(/[,;\n]+|\band\b/).map(function (w) { return w.trim().replace(/[^a-z0-9 ]/g, '').replace(/(ies|es|s)$/, ''); }).filter(function (w) { return w.length > 2; }); return L.length ? new RegExp('(' + L.join('|') + ')', 'i') : null; }
  function hide(food, sup, added) { var r = re(), out = [], k; if (!r) return out; function t(id, a) { if (r.test(a.join(' '))) out.push(id); }
    for (k in food.pools) food.pools[k].forEach(function (x) { t('v:' + x[0], [x[2], (food.buy || {})[x[0]] || '']); }); for (k in food.sup) food.sup[k].forEach(function (x) { t('v:' + x[0], [x[2], (food.buy || {})[x[0]] || '']); });
    for (k in sup.d) t('s:' + k, [sup.d[k][0], sup.d[k][5] || '']); (added || []).forEach(function (x) { t('v:' + x.id, [x.name, x.buy || '']); }); return out; }
  function week(sup, food) { var nv = me().nv, H = hide(food, sup, []), b0 = sup.week0 = sup.week0 || sup.week.slice(), s0 = sup.sea0 = sup.sea0 || sup.weekSea.slice();
    function left(k) { return (sup.pools[k] || []).some(function (id) { return H.indexOf('s:' + id) < 0; }) || (/-E$/.test(k) && (food.sup[k.slice(0, 3)] || []).some(function (x) { return H.indexOf('v:' + x[0]) < 0; })); }
    function ok(cell) { var o = cell.split('|').filter(left); if (o.length) return o.join('|'); return left('egg-E') && !/^(veg|pan)/.test(cell) ? 'egg-E' : 'veg-E'; }
    function make(base) { var alt = 0; return base.map(function (c, i) { var d = (i + 1) % 7, want = Array.isArray(nv) ? nv.indexOf(d) >= 0 : !/^(veg|pan)/.test(c), is = !/^(veg|pan)/.test(c);
      if (Array.isArray(nv) && nv.slice().sort().join() !== STD) { if (want && !is) c = ['chk-E', 'egg-E'][alt++ % 2]; else if (!want && is) c = 'veg-E'; } return H.length ? ok(c) : c; }); }
    sup.week = make(b0); sup.weekSea = make(s0); }
  window.PREF = { hide: hide, week: week, me: me };
})();
