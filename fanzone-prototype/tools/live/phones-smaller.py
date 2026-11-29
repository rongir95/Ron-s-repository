#!/usr/bin/env python3
"""Patch for the live index: phones a little smaller, and their size no longer depends on the slide's own header
(fixed header allowance), so every slide's phones are the same size on the same axis.
   python3 tools/live/phones-smaller.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)
rep('''    var headBottom = top && top.offsetParent ? top.getBoundingClientRect().bottom - fr.top : 150;''',
    '''    var headBottom = 150;   // the same allowance on every slide, so the phones never change size between slides''')
rep('''    if (narrow) s = Math.min(0.62, (stage.clientHeight - 200) / 812);''',
    '''    s *= 0.86;   // a little smaller than the space allows
    if (narrow) s = Math.min(0.62, (stage.clientHeight - 200) / 812);''')
# the phones sit at a fixed distance from the top, not centred in whatever space a slide's header leaves
rep('''  .fp-row { margin-top: auto; margin-bottom: auto; }''', '''  .fp-row { margin-top: auto; margin-bottom: auto; }
  .fpage[data-sec="0"] .fp-row { position: absolute; left: 0; right: 0; top: 50%; transform: translateY(-50%); margin: 0; padding-top: 70px; }''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
