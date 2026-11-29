#!/usr/bin/env python3
"""Patch for the live index: the phones on a slide appear together (each waits until all of them have drawn).
   python3 tools/live/phones-together.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
a = '''      if (ok || Date.now() - t0 > 8000) { fr.classList.add("ready"); var set = fr.closest(".fp-set"); if (set) startLoads(set); return; }'''
b = '''      if (ok || Date.now() - t0 > 8000) {
        fr.setAttribute("data-ok", "1"); var set = fr.closest(".fp-set");
        if (set) {
          startLoads(set);
          var all = [].slice.call(set.querySelectorAll("iframe"));
          if (all.every(function (x) { return x.getAttribute("data-ok"); })) all.forEach(function (x) { x.classList.add("ready"); });
        } else fr.classList.add("ready");
        return;
      }'''
if s.count(a) != 1: raise SystemExit('fpReady not found')
s = s.replace(a, b); open(p, 'w', encoding='utf-8').write(s); print('ok')
