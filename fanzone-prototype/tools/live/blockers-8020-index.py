#!/usr/bin/env python3
"""Patch for the live index: Blockers & Mute 80-20 phone = blockers-8020.html with a state switch under it
(Removed message / Time-out / Blocked). A phone can now carry states: [{id, label}].
   python3 tools/live/blockers-8020-index.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)
rep('''PAGES.mute = { phones: [cur("moment=blocked&team=bayern"), later], note: note("when you're blocked the message bar becomes \\u201cChat disabled\\u201d, with a link to the Community guidelines; you can still read the chat.") };''',
    '''PAGES.mute = { phones: [cur("moment=blocked&team=bayern"), { src: "blockers-8020.html", label: "80-20", states: [{ id: "removed", label: "Message removed" }, { id: "muted", label: "Time-out" }, { id: "blocked", label: "Blocked" }] }], note: "<b>What changed:</b> every blocker is now the same Design System card, in plain words, with a way forward: a removed message shows in the chat where it was, a time-out counts down and gives the message bar back when it ends, and a block says what you can still do. Switch between them under the phone." };''')
# render the switch under a phone that has states
rep(''': '<div class="fp-phone empty">' + (ph && ph.empty || 'Placeholder') + '</div>') + '</figure>';''',
    ''': '<div class="fp-phone empty">' + (ph && ph.empty || 'Placeholder') + '</div>') + (ph && ph.states ? '<div class="seg fp-states" role="group" aria-label="State">' + ph.states.map(function (st, k) { return '<button type="button" data-st="' + st.id + '" aria-pressed="' + (k ? 'false' : 'true') + '">' + st.label + '</button>'; }).join("") + '</div>' : '') + '</figure>';''')
rep('''  .fp-orient .only { background: #fff; }''',
    '''  .fp-orient .only { background: #fff; }
  .fp-states { margin-top: -8px; background: #fff; box-shadow: 0 8px 20px -14px rgba(17, 17, 17, .35); }
  .fp-states button { white-space: nowrap; padding: 6px 10px; }''')
rep('''  // a phone shows once the prototype inside has drawn (not on the browser's blank white page)''',
    '''  // state switch under a phone: tell the phone which state to show
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".fp-states button"); if (!b) return;
    var fig = b.closest(".fp-col"), fr = fig && fig.querySelector("iframe");
    b.parentNode.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
    try { fr.contentWindow.postMessage({ fz: "state", id: b.getAttribute("data-st") }, "*"); } catch (err) {}
  });
  // a phone shows once the prototype inside has drawn (not on the browser's blank white page)''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
