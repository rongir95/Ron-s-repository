# States panel: placed 64px left of the phones, never closer than 32px to the slide's left edge
# (applied on top of states-left.py; sets .fp-states left via JS, on render, on show and on resize)
import sys
def rep(s, a, b):
    assert s.count(a) == 1, a[:80]
    return s.replace(a, b)
idx = sys.argv[1]; s = open(idx).read()
s = rep(s, '  .fp-set.has-states { position: relative; }\n', "  /* the states panel hangs off the slide's left edge, in line with the title */\n")
s = rep(s, '.fp-states { position: absolute; right: calc(100% + 36px); top: 50%;', '.fp-states { position: absolute; left: 32px; right: auto; top: 50%;')
s = rep(s, '      el.querySelectorAll(".fp-states").forEach(function (s) { el.classList.add("has-states"); el.appendChild(s); });\n',
           '      el.querySelectorAll(".fp-states").forEach(function (s) { el.classList.add("has-states"); el.appendChild(s); });\n      placeStates(el);\n')
s = rep(s, '  function setHTML(f) {', '''  // the states panel: 120px left of the phones, never closer than 32px to the slide's edge
  function placeStates(set) {
    (set ? [set] : [].slice.call(document.querySelectorAll(".fp-set.has-states"))).forEach(function (el) {
      var p = el.querySelector(":scope > .fp-states"), row = el.parentNode; if (!p || !row) return;
      var phones = [].slice.call(el.querySelectorAll(".fp-col")); if (!phones.length) return;
      var left = Math.min.apply(null, phones.map(function (c) { return c.getBoundingClientRect().left; })) - row.getBoundingClientRect().left;
      p.style.left = Math.max(32, left - p.offsetWidth - 120) + "px";
    });
  }
  window.addEventListener("resize", function () { requestAnimationFrame(function () { placeStates(); }); });
  function setHTML(f) {''')
s = rep(s, '      stillIntro(el);\n', '      stillIntro(el);\n      if (el.classList.contains("has-states")) requestAnimationFrame(function () { placeStates(el); });\n')
open(idx, 'w').write(s)
print("ok")
