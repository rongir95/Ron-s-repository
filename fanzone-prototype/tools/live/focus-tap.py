#!/usr/bin/env python3
"""Patch for the live FanZone.dc.html: the focus-mode demo shows a finger tap on the toggle before it switches
(the finger comes in, presses, a ripple spreads, the finger lifts).   python3 tools/live/focus-tap.py FanZone.dc.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)
rep('''    const on = () => { this.setState({ fzFocus: true, focusTip: false, atBottom: true }); this._focusT = setTimeout(off, 5000); };
    const off = () => { this.setState({ fzFocus: false, atBottom: true }); this._focusT = setTimeout(on, 4000); };''',
    '''    const on = () => this.demoTap(() => { this.setState({ fzFocus: true, focusTip: false, atBottom: true }); this._focusT = setTimeout(off, 5000); });
    const off = () => this.demoTap(() => { this.setState({ fzFocus: false, atBottom: true }); this._focusT = setTimeout(on, 4000); });''')
rep('''  luKind() {''', '''  // a finger taps the focus toggle: it comes in, presses, a ripple spreads, then it lifts
  demoTap(done) {
    const btn = document.querySelector('button[aria-label="Show top messages only"]');
    if (!btn) { done(); return; }
    if (!document.getElementById("fzTapCss")) {
      const st = document.createElement("style"); st.id = "fzTapCss";
      st.textContent = ".fz-finger{position:fixed;z-index:99999;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;background:radial-gradient(circle at 40% 35%,rgba(255,255,255,.55),rgba(255,255,255,.22) 60%,rgba(255,255,255,.12));box-shadow:0 0 0 1.5px rgba(255,255,255,.75),0 6px 18px rgba(0,0,0,.45);pointer-events:none;opacity:0;transform:translate(26px,34px) scale(1.25);transition:opacity .3s ease,transform .45s cubic-bezier(.2,.8,.2,1)}"
        + ".fz-finger.in{opacity:1;transform:none}.fz-finger.down{transform:scale(.78);transition:transform .12s ease}.fz-finger.up{opacity:0;transform:translate(14px,22px) scale(1.15);transition:opacity .35s ease,transform .4s ease}"
        + ".fz-ripple{position:fixed;z-index:99998;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;border:2px solid #FFFA00;pointer-events:none;animation:fzRipple .55s cubic-bezier(.2,.8,.2,1) forwards}"
        + "@keyframes fzRipple{from{transform:scale(.5);opacity:.9}to{transform:scale(1.9);opacity:0}}";
      document.head.appendChild(st);
    }
    const r = btn.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
    const f = document.createElement("div"); f.className = "fz-finger"; f.style.left = x + "px"; f.style.top = y + "px";
    document.body.appendChild(f);
    requestAnimationFrame(() => requestAnimationFrame(() => f.classList.add("in")));
    this._focusT = setTimeout(() => {
      f.classList.add("down");
      const rp = document.createElement("div"); rp.className = "fz-ripple"; rp.style.left = x + "px"; rp.style.top = y + "px";
      document.body.appendChild(rp); setTimeout(() => rp.remove(), 700);
      this._focusT = setTimeout(() => {
        f.classList.remove("down"); f.classList.add("up"); setTimeout(() => f.remove(), 500);
        done();
      }, 150);
    }, 650);
  }
  luKind() {''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
