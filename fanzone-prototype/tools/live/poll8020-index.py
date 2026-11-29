#!/usr/bin/env python3
"""Patch for the live index.html: Poll page, the Standalone phone is the match page with the Poll 80-20 card
(screens.html?v=pollfix, Figma 96:122316); the note says what the 80-20 poll does.
   python3 tools/live/poll8020-index.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)
rep('{ label: "Standalone · Home", empty: "Poll card on Home<br>Waiting for a design" }',
    '{ src: "screens.html?v=pollfix", label: "Standalone · Match page" }')
rep('''note: "<b>What changed:</b> the poll becomes a card with the clubs: pick one and the results fill in, with a white border on your pick. Standalone, it shows on the match page, in place of the FanZone button when there's no live event (design to come)."''',
    '''note: "<b>What changed:</b> the poll is a card over the chat with the timer and a collapse button. Pick a player and every answer fills in with its %, with your avatar beside your pick. Standalone, the same card shows on the match page, under the action bar."''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
