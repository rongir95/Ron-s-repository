#!/usr/bin/env python3
"""Patch for the live index: slides with one phone show it bigger (--fs1, as tall as the slide allows), and the
Actions on messages slide plays the X-style react-to-a-message flow (msg-react.html).
   python3 tools/live/one-phone-bigger.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)
# mark one-phone sets
rep('''el.className = "fp-set" + (orientOf(f) === "land" ? " land" : "");''',
    '''el.className = "fp-set" + (orientOf(f) === "land" ? " land" : "") + (orientOf(f) !== "land" && !f.section && (f.screens === 1 || (PAGES[f.id] && PAGES[f.id].phones && PAGES[f.id].phones.length === 1)) ? " one" : "");''')
# their scale: as tall as the slide allows
rep('''    fpage.style.setProperty("--fs", s.toFixed(4));''',
    '''    fpage.style.setProperty("--fs", s.toFixed(4));
    var s1 = Math.max(s, Math.min(1, (h + 40) / 812));   // one phone on the slide: as tall as the space allows
    if (narrow) s1 = s;
    fpage.style.setProperty("--fs1", s1.toFixed(4));''')
rep('''  .fp-col { position: relative; }''', '''  .fp-col { position: relative; }
  .fp-set.one { --fs: var(--fs1); }''')
rep('''    PAGES.actions = { phones: [cur("team=bayern")], note: "<b>New:</b> long-press a message to react to it, or report it. Your reaction shows under the message; tap it to remove it." };''',
    '''    PAGES.actions = { phones: [{ src: "msg-react.html", label: "New" }], note: "<b>New:</b> react to a message, the way X does it: long-press a message and a reactions pill pops up right above it. Tap one and it flies under the message as a chip that others add to. Tap your chip to take it back." };''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
