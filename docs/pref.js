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
/* The plate follows the dish (12/27): "Chicken curry with roti" showed 1 ragi mudde. One rule for the Food page and VamFit; the size of the plate stays the same. */
window.PLATE = (function () {
  'use strict';
  var R = [[/\bmudde\b|sangati/i, '1 ragi mudde', 'Ragi flour'], [/\bkulcha\b/i, '1 whole wheat kulcha', 'Whole wheat flour'], [/(with|and) [a-z ]*dosa\b/i, '1 dosa', 'Dosa rice, Urad dal'], [/jowar roti|jolada rott?i|jonna rott?e/i, '1 jowar roti', 'Jowar flour'], [/(with|and) [a-z ]*(roti|chapathi|chapati|phulka)\b|^(phulka|chapathi|chapati) with/i, '1 roti', 'Whole wheat flour']];
  function of(n) { return R.filter(function (r) { return r[0].test(n); })[0]; }
  var B = /1 (ragi mudde|jowar roti|roti)\b/;
  return { plate: function (n, p) { var r = of(n); return r && B.test(p || '') ? p.replace(B, r[1]) : p; },
    buy: function (n, p, b) { // the flour of the bread on the plate is on the list too
      var r = of(n), m = B.exec(p || ''); if (!m || !b) return b; var f = { 'ragi mudde': 'Ragi flour', 'jowar roti': 'Jowar flour', roti: 'Whole wheat flour' }[m[1]], w = r && m[0] !== r[1] ? r[2] : f, L = b.split(',').map(function (x) { return x.trim(); }).filter(function (x) { return x && (w === f || x.toLowerCase() !== f.toLowerCase()); });
      w.split(', ').forEach(function (y) { if (!L.some(function (x) { return x.toLowerCase().indexOf(y.toLowerCase().replace(/ flour$/, '')) >= 0 && (/flour/i.test(x) || !/flour/.test(y)); })) L.push(y); }); return L.join(', '); } };
})();
