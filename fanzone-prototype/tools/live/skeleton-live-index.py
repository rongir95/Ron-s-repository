#!/usr/bin/env python3
"""Patch for the live index: the skeleton loader phones become real pages (skeleton.html?v=current / ?v=new).
   python3 tools/live/skeleton-live-index.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
a = 'phones: [{ img: "assets/skeleton/before.jpg", label: "Current", plain: true }, { img: "assets/skeleton/after.jpg", label: "New", hl: true }],'
b = 'phones: [{ src: "skeleton.html?v=current", label: "Current", plain: true }, { src: "skeleton.html?v=new", label: "New", hl: true }],'
if s.count(a) != 1: raise SystemExit('skeleton page not found')
s = s.replace(a, b); open(p, 'w', encoding='utf-8').write(s); print('ok')
