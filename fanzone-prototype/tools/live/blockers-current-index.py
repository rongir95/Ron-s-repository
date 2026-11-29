#!/usr/bin/env python3
"""Patch for the live index: on Blockers & Mute the Current phone is blockers-8020.html?v=current (today's three
states from Figma 14:60275), and the state switch drives every phone on the slide.
   python3 tools/live/blockers-current-index.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)
rep('''PAGES.mute = { phones: [cur("moment=blocked&team=bayern"), { src: "blockers-8020.html"''',
    '''PAGES.mute = { phones: [{ src: "blockers-8020.html?v=current", label: "Current" }, { src: "blockers-8020.html"''')
rep('''    var fig = b.closest(".fp-col"), fr = fig && fig.querySelector("iframe");
    b.parentNode.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
    try { fr.contentWindow.postMessage({ fz: "state", id: b.getAttribute("data-st") }, "*"); } catch (err) {}''',
    '''    var set = b.closest(".fp-set");
    b.parentNode.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
    (set ? [].slice.call(set.querySelectorAll("iframe")) : []).forEach(function (fr) { try { fr.contentWindow.postMessage({ fz: "state", id: b.getAttribute("data-st") }, "*"); } catch (err) {} });''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
