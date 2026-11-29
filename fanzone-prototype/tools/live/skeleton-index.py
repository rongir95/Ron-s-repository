#!/usr/bin/env python3
"""Patch for the live index: New feature "FanZone skeleton loader" (Figma 101:125858 current / 101:125860 new).
   python3 tools/live/skeleton-index.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)

rep('{"id": "alerts", "name": "Alerts on all DAZN", "cat": "Extras", "kind": "new", "screens": 2}]',
    '{"id": "alerts", "name": "Alerts on all DAZN", "cat": "Extras", "kind": "new", "screens": 2}, {"id": "skeleton", "name": "FanZone skeleton loader", "cat": "General", "kind": "new", "screens": 2}]')
rep('var FP_ICON = {', 'var FP_ICON = {"skeleton": "skeleton", ')
rep('<symbol id="fpi-ban"', '<symbol id="fpi-skeleton" viewBox="0 0 24 24"><circle cx="6" cy="7" r="2"/><path d="M11 6h9M11 9h6M11 16h9M11 19h6"/><circle cx="6" cy="17" r="2"/></symbol><symbol id="fpi-ban"')
# a phone can ask for the yellow chip with hl: true
rep('''<span class="fp-chip' + ((labels[i] === "80-20" || labels[i] === "New") && !(ph && ph.plain) ? ' hl' : '') + '">''',
    '''<span class="fp-chip' + (((labels[i] === "80-20" || labels[i] === "New") && !(ph && ph.plain)) || (ph && ph.hl) ? ' hl' : '') + '">''')
rep('  // landscape screens (812x375, stacked): q is the query for landscape.html',
    '''  PAGES.skeleton = {
    phones: [{ img: "assets/skeleton/before.jpg", label: "Current", plain: true }, { img: "assets/skeleton/after.jpg", label: "New", hl: true }],
    note: "<b>New:</b> while FanZone loads, the chat shows a skeleton of messages (avatar, name and text lines) with the FanZone header and message bar already in place, instead of a spinner on an empty screen."
  };
  // landscape screens (812x375, stacked): q is the query for landscape.html''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
