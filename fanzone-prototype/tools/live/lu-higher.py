#!/usr/bin/env python3
"""Patch for the live FanZone.dc.html: the live-update takeover sits higher, clear of the message field.
   python3 tools/live/lu-higher.py FanZone.dc.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
a = '.lu-over { position: absolute; left: 0; right: 0; top: 48px; bottom: 72px;'
if s.count(a) != 1: raise SystemExit('lu-over not found')
s = s.replace(a, '.lu-over { position: absolute; left: 0; right: 0; top: 48px; bottom: 92px;')
open(p, 'w', encoding='utf-8').write(s); print('ok')
