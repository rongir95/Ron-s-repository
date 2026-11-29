#!/usr/bin/env python3
"""Patch for screens.html: the Standalone poll runs 15 minutes instead of 90 seconds.
   python3 tools/live/poll-standalone-long.py screens.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
for a, b, n in [('secs = 90, T = null;', 'secs = 900, T = null;', 1), ('clearInterval(T); secs = 90; tick();', 'clearInterval(T); secs = 900; tick();', 1), ('<span class="tm" id="p8Tm">01m 30s</span>', '<span class="tm" id="p8Tm">15m 00s</span>', 1)]:
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a))
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s); print('ok')
