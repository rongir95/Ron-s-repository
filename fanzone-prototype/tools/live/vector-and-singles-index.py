#!/usr/bin/env python3
"""Patch for the live index: stream-error Current is now the HTML page (stream-error-8020.html?v=current);
Stats and scores + Achievements drop the Standalone phone (one New phone).
   python3 tools/live/vector-and-singles-index.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)
rep('phones: [{ img: "assets/bugs/stream-error.jpg", label: "Current" }, { src: "stream-error-8020.html", label: "80-20" }],',
    'phones: [{ src: "stream-error-8020.html?v=current", label: "Current" }, { src: "stream-error-8020.html", label: "80-20" }],')
rep('{"id": "stats", "name": "Stats and scores inside FanZone", "cat": "Chat", "kind": "new", "screens": 2}',
    '{"id": "stats", "name": "Stats and scores inside FanZone", "cat": "Chat", "kind": "new", "screens": 1}')
rep('{"id": "achievements", "name": "Achievements", "cat": "Extras", "kind": "new", "screens": 2}',
    '{"id": "achievements", "name": "Achievements", "cat": "Extras", "kind": "new", "screens": 1}')
# Live updates: both tags white
rep('phones: [{ q: "moment=liveupdate&team=bayern", label: "Red card" }, { q: "moment=liveupdate&lu=goal&team=bayern", label: "Goal" }]',
    'phones: [{ q: "moment=liveupdate&team=bayern", label: "Red card", plain: true }, { q: "moment=liveupdate&lu=goal&team=bayern", label: "Goal", plain: true }]')
open(p, 'w', encoding='utf-8').write(s); print('ok')
