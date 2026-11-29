#!/usr/bin/env python3
"""Patch for the live index: a "Bugs" part inside 80-20, after the improvements, with its own section slide.
First bug: the stream error on the match page (Current = the app screenshot, 80-20 = the fix, not designed yet).
   python3 tools/live/bugs-section-index.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)

# the bug feature (kind "bug", category "Bugs")
rep('{"id": "share", "name": "Share moment", "cat": "Activations", "kind": "land", "screens": 2}',
    '{"id": "bug-stream", "name": "Stream error on the match page", "cat": "Bugs", "kind": "bug", "screens": 2}, {"id": "share", "name": "Share moment", "cat": "Activations", "kind": "land", "screens": 2}')
rep('var FP_ICON = {', 'var FP_ICON = {"bug-stream": "bug", ')
rep('<symbol id="fpi-ban"', '<symbol id="fpi-bug" viewBox="0 0 24 24"><rect x="7" y="7" width="10" height="13" rx="5"/><path d="M9 7a3 3 0 0 1 6 0M12 11v9M3 13h4M17 13h4M4 7l3 2M20 7l-3 2M4 19l3-2M20 19l-3-2"/></symbol><symbol id="fpi-ban"')
rep('  .fp-item[data-cat="General"] { --c: #138a5e; } .fp-item[data-cat="Extras"] { --c: #c96a12; }',
    '  .fp-item[data-cat="General"] { --c: #138a5e; } .fp-item[data-cat="Extras"] { --c: #c96a12; }\n  .fp-item[data-cat="Bugs"] { --c: #d0312d; }\n  .fp-group.is-bugs { margin-top: 2px; padding-top: 12px; border-top: 1px solid var(--line-strong); }\n  .fp-count { white-space: nowrap; }')

# section slide + order: 80-20 improvements, then 80-20 bugs, then Landscape, then New
rep('''    land: { id: "sec-land",''', '''    bug: { id: "sec-bugs", name: "FanZone 80-20 · Bugs", cat: "", kind: "bug", section: true, title: 'FanZone <em>Bugs</em>', sub: "80-20 · Bugs in the app we want to fix", unit: "bug" },
    land: { id: "sec-land",''')
rep('    var KIND_ORDER = ["imp", "land", "new"];', '    var KIND_ORDER = ["imp", "bug", "land", "new"];')
rep('''    var groups = [["imp", "80-20"], ["land", "Landscape"], ["new", "New"]];
    fpNav.innerHTML = groups.map(function (g) {
      return '<div class="fp-group">''', '''    var groups = [["imp", "80-20"], ["bug", "80-20 · Bugs"], ["land", "Landscape"], ["new", "New"]];
    fpNav.innerHTML = groups.map(function (g) {
      return '<div class="fp-group' + (g[0] === "bug" ? ' is-bugs' : '') + '">''')
rep("return '<div class=\"fp-section\"><h1>' + f.title + '</h1><p>' + f.sub + ' · ' + cnt + ' features</p></div>';",
    "return '<div class=\"fp-section\"><h1>' + f.title + '</h1><p>' + f.sub + ' · ' + cnt + ' ' + (f.unit ? f.unit + (cnt === 1 ? '' : 's') : 'features') + '</p></div>';")
rep('document.getElementById("fpCat").textContent = f.cat + (f.kind === "new" ? " · New" : f.kind === "land" ? " · Landscape" : " · 80-20");',
    'document.getElementById("fpCat").textContent = f.cat + (f.kind === "new" ? " · New" : f.kind === "land" ? " · Landscape" : f.kind === "bug" ? " · 80-20 bug" : " · 80-20");')
rep('''document.getElementById("fpTitle").innerHTML = escH(f.name) + ' · <em>' + (f.kind === "new" ? "New" : f.kind === "land" ? "Landscape" : "80-20") + '</em>';''',
    '''document.getElementById("fpTitle").innerHTML = escH(f.name) + ' · <em>' + (f.kind === "new" ? "New" : f.kind === "land" ? "Landscape" : f.kind === "bug" ? "Bug fix" : "80-20") + '</em>';''')

# the page
rep('  // landscape screens (812x375, stacked): q is the query for landscape.html',
    '''  // ---- 80-20 bugs: Current = a screenshot from the app, 80-20 = the fix ----
  PAGES["bug-stream"] = {
    phones: [{ img: "assets/bugs/stream-error.jpg", label: "Current" }, { empty: "80-20<br>The fix is on its way" }],
    note: "<b>Bug:</b> when the stream fails to play, the match page shows \\u201cThere's a problem playing this stream\\u201d (error 11-065-013) over the player, with only a Close button. The 80-20 fix is on its way."
  };
  // landscape screens (812x375, stacked): q is the query for landscape.html''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
