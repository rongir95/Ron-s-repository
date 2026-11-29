#!/usr/bin/env python3
"""Patch for the live index: the stream-error bug's 80-20 phone = stream-error-8020.html (DS Toast inside the player).
   python3 tools/live/stream-error-8020-index.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
a = '''phones: [{ img: "assets/bugs/stream-error.jpg", label: "Current" }, { empty: "80-20<br>The fix is on its way" }],
    note: "<b>Bug:</b> when the stream fails to play, the match page shows \\u201cThere's a problem playing this stream\\u201d (error 11-065-013) over the player, with only a Close button. The 80-20 fix is on its way."'''
b = '''phones: [{ img: "assets/bugs/stream-error.jpg", label: "Current" }, { src: "stream-error-8020.html", label: "80-20" }],
    note: "<b>Fix:</b> the error stays inside the player as the Design System toast, in plain words: \\u201cWe lost the stream for a moment\\u201d, with Try again and Get help. The error code moves to a small caption, and the rest of the page (FanZone, channels) stays usable. Tap Try again."'''
if s.count(a) != 1: raise SystemExit('bug page not found')
s = s.replace(a, b); open(p, 'w', encoding='utf-8').write(s); print('ok')
