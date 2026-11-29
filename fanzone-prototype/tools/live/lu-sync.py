# Live updates page: Red card and Goal play in lockstep. Same art timings (ball = hand), no auto-expand on Goal,
# and in the deck both wait for {fz:"sync"} (sent to every phone on the slide at once); "shown" replays once synced.
import sys
def rep(s, a, b):
    assert s.count(a) == 1, a[:80]
    return s.replace(a, b)
p = sys.argv[1]; s = open(p).read()
s = rep(s, 'animation: luBallIn .9s cubic-bezier(.2,.9,.25,1.1) .4s both;', 'animation: luBallIn .7s cubic-bezier(.2,.9,.25,1.15) .45s both;')
s = rep(s, 'animation: luBallMini .6s cubic-bezier(.2,.9,.25,1.2) .15s both;', 'animation: luBallMini .5s cubic-bezier(.2,.9,.25,1.2) .15s both;')
s = rep(s, '          if (this.luKind() === "goal") { const id = this.state.feed.length; clearTimeout(this._luT4); this._luT4 = setTimeout(() => this.setState(st => ({ feed: st.feed.map(x => x.lu && !x.opened ? Object.assign({}, x, { open: true, opened: true }) : x) })), 2600); }\n', '')
s = rep(s, '      if (e.data && e.data.fz === "shown" && new URLSearchParams(location.search).get("moment") === "liveupdate") { this.luReset(); this.luSoon(1800); return; }',
           '      if (e.data && new URLSearchParams(location.search).get("moment") === "liveupdate" && (e.data.fz === "sync" || (e.data.fz === "shown" && this._luSynced))) { this._luSynced = true; clearTimeout(this._luFb); this.luReset(); this.luSoon(1800); return; }')
s = rep(s, '        else if (m === "liveupdate") this.luSoon(1800);',
           '        else if (m === "liveupdate") { if (!new URLSearchParams(location.search).get("fp")) this.luSoon(1800); /* in the deck: starts on the deck\x27s "sync" */ }')
open(p, 'w').write(s); print("ok")

# v2 (applied after the above): start on "sync" or "shown" only when visible (a hidden iframe has 0 width), ignore a repeat within 1.5 s
