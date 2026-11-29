#!/usr/bin/env python3
"""Patch for screens.html: ?v=pollfix, Poll 80-20 Standalone (Figma 96:122316 / card 96:125229).
The match page (same as the predictions fixture page) with the poll card under the action bar:
"Poll is open" + timer + collapse, Bundesliga question, 3 players; tap one and the results fill in
with your avatar beside your pick.   python3 tools/live/poll8020-standalone.py screens.html"""
import sys, re
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)

CSS = '''
/* Poll 80-20 card (Figma 96:125229): 2px subtle border, radius 8, 12 padding */
.p8 { margin: 11px 8px 0; box-sizing: border-box; border: 2px solid rgba(249,250,250,.1); border-radius: 8px; background: #0C161C; padding: 12px; display: flex; flex-direction: column; gap: 12px; color: #F9FAFA; }
.p8 .hd { display: flex; align-items: center; justify-content: space-between; height: 24px; width: 100%; padding: 0; border: 0; background: transparent; cursor: pointer; font-family: inherit; color: #F9FAFA; }
.p8 .hd .t { display: flex; align-items: center; gap: 6px; font-weight: 700; font-size: 14px; line-height: 1; }
.p8 .hd .r { display: flex; align-items: center; gap: 4px; }
.p8 .hd .tm { width: 57px; box-sizing: border-box; padding: 4px 6px; font-size: 12px; letter-spacing: .12px; line-height: 1; white-space: nowrap; font-variant-numeric: tabular-nums; text-align: left; }
.p8 .hd img { display: block; width: 24px; height: 24px; }
.p8 .hd .cv { transition: transform .25s ease; }
.p8.shut .hd .cv { transform: rotate(180deg); }
.p8.shut .bd { display: none; }
.p8 .bd { display: flex; flex-direction: column; gap: 4px; }
.p8 .ans { display: flex; flex-direction: column; gap: 12px; padding-bottom: 12px; }
.p8 .q { display: flex; align-items: center; gap: 8px; }
.p8 .q div { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 4px; }
.p8 .q small { font-size: 12px; letter-spacing: .12px; color: #8D9295; line-height: 1.2; }
.p8 .q b { font-size: 16px; line-height: 1.2; }
.p8 .lbl { flex: none; min-height: 20px; box-sizing: border-box; padding: 4px 6px; border-radius: 8px; background: #6EDB98; color: #080E12; font-weight: 700; font-size: 12px; line-height: 1; text-transform: uppercase; display: flex; align-items: center; }
.p8 .lbl.out { background: #3D4549; color: #F9FAFA; }
.p8 .op { position: relative; display: flex; align-items: center; gap: 8px; height: 48px; width: 100%; box-sizing: border-box; padding: 0 8px; border: 0; border-radius: 12px; background: rgba(249,250,250,.12); overflow: hidden; cursor: pointer; text-align: left; font-family: inherit; color: #F9FAFA; }
.p8 .op .fl { position: absolute; left: 0; top: 0; bottom: 0; width: 0; background: rgba(249,250,250,.08); transition: width .8s cubic-bezier(.22,1,.36,1); }
.p8 .op .av { position: relative; width: 36px; height: 36px; border-radius: 50%; display: block; flex: none; }
.p8 .op .nm { position: relative; flex: 1; min-width: 0; font-size: 16px; line-height: 1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.p8 .op .me, .p8 .op .pc8 { display: none; position: relative; flex: none; }
.p8 .op .me { width: 24px; height: 24px; }
.p8 .op .pc8 { width: 32px; font-weight: 700; font-size: 16px; line-height: 1; text-align: right; }
.p8.done .op { cursor: default; }
.p8.done .op .pc8 { display: block; animation: p8In .3s ease; }
.p8.done .op.mine .me { display: block; animation: p8In .3s ease; }
@keyframes p8In { from { opacity: 0; } to { opacity: 1; } }
.p8 .ft { border-top: 1px solid rgba(249,250,250,.1); padding: 4px 0; }
.p8 .ft div { height: 24px; display: flex; align-items: center; gap: 6px; font-size: 12px; line-height: 1.52; color: #C5C7CA; }
.p8 .ft img { width: 32px; height: 16px; display: block; }
.fx#pollfix .tabs { margin-top: 18px; }
'''
rep('.fx .tabs { display: flex;', CSS.strip() + '\n.fx .tabs { display: flex;')

# clone the predictions fixture page, with the poll card in place of the prediction card
m = re.search(r'<div class="scr fx" id="predictfix".*?\n  <div class="home-ind"></div>\n</div>\n', s, re.S)
if not m: raise SystemExit('predictfix block not found')
blk = m.group(0)
blk = blk.replace('id="predictfix"', 'id="pollfix"')
c = re.search(r'    <div class="pc" id="pfCard">.*?\n(?=    <div class="tabs">)', blk, re.S)
if not c: raise SystemExit('pfCard not found')
OPTS = [("kane", "Harry Kane"), ("martinez", "Lautaro Martínez"), ("mbappe", "Kylian Mbappé")]
CARD = ('    <section class="p8" id="p8Card" aria-label="Poll">\n'
        '      <button type="button" class="hd" id="p8Hd" aria-label="Collapse poll"><span class="t"><img src="assets/poll80/icon.svg" alt="">Poll is open</span>'
        '<span class="r"><span class="tm" id="p8Tm">01m 30s</span><img class="cv" src="assets/poll80/chev.svg" alt=""></span></button>\n'
        '      <div class="bd"><div class="ans">\n'
        '        <div class="q"><div><small>Bundesliga</small><b>Who is the most clinical finisher?</b></div><span class="lbl" id="p8Lbl">Open</span></div>\n'
        + ''.join('        <button type="button" class="op" data-k="%d"><span class="fl"></span><img class="av" src="assets/poll80/%s.png" alt=""><span class="nm">%s</span><img class="me" src="assets/poll80/me.png" alt="Your vote"><span class="pc8"></span></button>\n' % (i, k, n) for i, (k, n) in enumerate(OPTS))
        + '      </div>\n'
        '      <div class="ft"><div><img src="assets/poll80/fans.png" alt=""><span id="p8Fans">5.7K fans Voted</span></div></div></div>\n'
        '    </section>\n')
blk = blk[:c.start()] + CARD + blk[c.end():]
rep('<script>\n(function () {\n  var v = new URLSearchParams(location.search).get("v") || "browser";', blk + '<script>\n(function () {\n  var v = new URLSearchParams(location.search).get("v") || "browser";')

JS = '''  if (v === "pollfix") {
    var pc = $("p8Card"), tm = $("p8Tm"), hd = $("p8Hd"), ops = [].slice.call(pc.querySelectorAll(".op")), secs = 90, T = null;
    var BASE = [45, 25, 30];
    function two(n) { return (n < 10 ? "0" : "") + n; }
    function tick() { tm.textContent = two(Math.floor(secs / 60)) + "m " + two(secs % 60) + "s"; }
    function reset() {
      clearInterval(T); secs = 90; tick(); pc.className = "p8"; hd.setAttribute("aria-label", "Collapse poll");
      var l = $("p8Lbl"); l.textContent = "Open"; l.classList.remove("out"); $("p8Fans").textContent = "5.7K fans Voted";
      ops.forEach(function (o) { o.classList.remove("mine"); o.querySelector(".fl").style.width = "0"; });
      T = setInterval(function () { if (secs > 0) { secs--; tick(); } if (!secs) { clearInterval(T); var l = $("p8Lbl"); l.textContent = "Closed"; l.classList.add("out"); pc.classList.add("done"); show(BASE); } }, 1000);
    }
    function show(p) { ops.forEach(function (o, i) { o.querySelector(".pc8").textContent = p[i] + "%"; o.querySelector(".fl").style.width = p[i] + "%"; }); }
    ops.forEach(function (o, i) { o.addEventListener("click", function () {
      if (pc.classList.contains("done")) return;
      var p = BASE.slice(), j = i === 0 ? 2 : 0; p[i] += 2; p[j] -= 2;
      o.classList.add("mine"); pc.classList.add("done"); show(p); $("p8Fans").textContent = "5.8K fans Voted";
    }); });
    hd.addEventListener("click", function () { var shut = pc.classList.toggle("shut"); hd.setAttribute("aria-label", shut ? "Expand poll" : "Collapse poll"); });
    reset();
    window.addEventListener("message", function (e) { if (e.data && e.data.fz === "shown") reset(); });
  }
'''
rep('  if (v === "predictfix") {', JS + '  if (v === "predictfix") {')
rep('   ?v=scores    Scores, odds off', '   ?v=pollfix   Poll 80-20 Standalone (Figma 96:122316): the poll card on the match page.\n   ?v=scores    Scores, odds off')
open(p, 'w', encoding='utf-8').write(s); print('ok')
