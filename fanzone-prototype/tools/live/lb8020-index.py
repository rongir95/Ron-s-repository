#!/usr/bin/env python3
"""Patch for the live index: the Leaderboard slide's 80-20 phone = leaderboard-8020.html (Leaderboard 2.0).
   python3 tools/live/lb8020-index.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
a = '''PAGES.leaderboard = { phones: [cur("moment=leaderboard&team=bayern"), later, out], note: note("the leaderboard from the trophy in the FanZone header; tap a fan to open their card.") };'''
b = '''PAGES.leaderboard = { phones: [cur("moment=leaderboard&team=bayern"), { src: "leaderboard-8020.html", label: "80-20" }, out], note: "<b>What changed:</b> the FanZone header says Leaderboard, the top 3 stand on a podium with medals, and every row is a card with a check mark and the number of correct answers. Your own row stays at the bottom with a yellow outline. No tabs and no time column." };'''
if s.count(a) != 1: raise SystemExit('leaderboard page not found')
s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s); print('ok')
