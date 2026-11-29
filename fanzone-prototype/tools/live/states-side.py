#!/usr/bin/env python3
"""Patch for the live index: the state switch sits beside the phone (vertical), not under it.
   python3 tools/live/states-side.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
a = '''  .fp-states { margin-top: -8px; background: #fff; box-shadow: 0 8px 20px -14px rgba(17, 17, 17, .35); }
  .fp-states button { white-space: nowrap; padding: 6px 10px; }'''
b = '''  .fp-col { position: relative; }
  .fp-states { position: absolute; left: 100%; top: 50%; transform: translateY(-50%); margin-left: 24px; grid-auto-flow: row; grid-auto-rows: auto; grid-auto-columns: auto; background: #fff; box-shadow: 0 8px 20px -14px rgba(17, 17, 17, .35); }
  .fp-states button { white-space: nowrap; padding: 8px 14px; text-align: left; }'''
if s.count(a) != 1: raise SystemExit('states css not found')
s = s.replace(a, b); open(p, 'w', encoding='utf-8').write(s); print('ok')
