#!/usr/bin/env python3
"""Patch for the live index: drag a feature between groups in the side list (e.g. New -> 80-20).
The new group is saved per viewer (localStorage fz-kinds) like the order; "Reset order" puts both back.
   python3 tools/live/cross-group-drag.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)
# saved groups, applied before anything else uses the kinds
rep('  var FEATURES_DEFAULT = FEATURES.map(function (f) { return f.id; });',
    '''  var KIND_DEFAULT = {}; FEATURES.forEach(function (f) { KIND_DEFAULT[f.id] = f.kind; });
  try { var savedKinds = JSON.parse(localStorage.getItem("fz-kinds") || "null"); if (savedKinds) FEATURES.forEach(function (f) { if (savedKinds[f.id]) f.kind = savedKinds[f.id]; }); } catch (err) {}
  var FEATURES_DEFAULT = FEATURES.map(function (f) { return f.id; });''')
# groups carry their kind
rep('''return '<div class="fp-group' + (g[0] === "bug" ? ' is-bugs' : '') + '">''',
    '''return '<div class="fp-group' + (g[0] === "bug" ? ' is-bugs' : '') + '" data-kind="' + g[0] + '">''')
# while dragging: crossing into another group moves the row there
rep('''    var group = drag.el.parentNode, items = [].slice.call(group.querySelectorAll(".fp-item"));''',
    '''    var over = [].slice.call(fpNav.querySelectorAll(".fp-group[data-kind]")).filter(function (g) { var gr = g.getBoundingClientRect(); return e.clientY >= gr.top && e.clientY <= gr.bottom; })[0];
    if (over && over !== drag.el.parentNode) {
      var b0 = drag.el.getBoundingClientRect().top;
      var after = [].slice.call(over.querySelectorAll(".fp-item")).filter(function (x) { var xr = x.getBoundingClientRect(); return xr.top + xr.height / 2 > e.clientY; })[0];
      if (after) over.insertBefore(drag.el, after); else over.appendChild(drag.el);
      drag.y0 += drag.el.getBoundingClientRect().top - b0;
      drag.el.style.transform = "translateY(" + (e.clientY - drag.y0) + "px)";
      return;
    }
    var group = drag.el.parentNode, items = [].slice.call(group.querySelectorAll(".fp-item"));''')
# on drop: save the group of every row
rep('''    var ids = [].slice.call(fpNav.querySelectorAll(".fp-item")).map(function (x) { return x.getAttribute("data-id"); });
    applyOrder(ids);''',
    '''    var ids = [].slice.call(fpNav.querySelectorAll(".fp-item")).map(function (x) { return x.getAttribute("data-id"); });
    var kinds = {}, moved = false;
    fpNav.querySelectorAll(".fp-group[data-kind] .fp-item").forEach(function (x) {
      var id = x.getAttribute("data-id"), k = x.closest(".fp-group").getAttribute("data-kind"), f = FEATURES.filter(function (q) { return q.id === id; })[0];
      if (f && f.kind !== k) { f.kind = k; moved = true; }
      if (k !== KIND_DEFAULT[id]) kinds[id] = k;
    });
    try { if (Object.keys(kinds).length) localStorage.setItem("fz-kinds", JSON.stringify(kinds)); else localStorage.removeItem("fz-kinds"); } catch (err) {}
    if (moved) { shownFeature = null; dropSets && dropSets(); }
    applyOrder(ids);
    if (moved) buildNav();''')
rep('''      try { localStorage.removeItem("fz-order"); } catch (err) {}
      FEATURES.sort(''', '''      try { localStorage.removeItem("fz-order"); localStorage.removeItem("fz-kinds"); } catch (err) {}
      FEATURES.forEach(function (f) { if (KIND_DEFAULT[f.id]) f.kind = KIND_DEFAULT[f.id]; });
      FEATURES.sort(''')
rep('''<div class="fp-reorder"><span>Drag a feature to reorder</span>''', '''<div class="fp-reorder"><span>Drag a feature to reorder or move it to another group</span>''')
rep('''(localStorage.getItem("fz-order") ?''', '''(localStorage.getItem("fz-order") || localStorage.getItem("fz-kinds") ?''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
