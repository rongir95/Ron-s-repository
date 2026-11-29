#!/usr/bin/env python3
"""Patch for the live FanZone.dc.html: the focus-mode page plays itself. The tooltip shows, then the toggle is
"tapped": the chat switches to focused (host only) for a few seconds, then back to the full chat, and repeats.
Tapping the toggle yourself stops the demo.   python3 tools/live/focus-demo.py FanZone.dc.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)
rep('      toggleFocus: () => this.setState(st => ({ fzFocus: !st.fzFocus, focusTip: false, atBottom: true })),',
    '      toggleFocus: () => { clearTimeout(this._focusT); this.setState(st => ({ fzFocus: !st.fzFocus, focusTip: false, atBottom: true })); },')
rep('''    this._focusT = setTimeout(() => { if (!this.state.fzFocus) this.setState({ focusTip: true }); }, 1400);
  }''', '''    // tooltip, then a "tap": focused for a while, back to the full chat, and again
    const on = () => { this.setState({ fzFocus: true, focusTip: false, atBottom: true }); this._focusT = setTimeout(off, 5000); };
    const off = () => { this.setState({ fzFocus: false, atBottom: true }); this._focusT = setTimeout(on, 4000); };
    this._focusT = setTimeout(() => { if (!this.state.fzFocus) this.setState({ focusTip: true }); this._focusT = setTimeout(on, 2600); }, 1400);
  }''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
