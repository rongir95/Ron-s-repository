# Poll page, part 2: in the deck (?fp=), a phone with ?poll= waits for the deck's {fz:"sync"} before its first poll,
# and the deck sends it 600 ms after every phone in the set has drawn. "shown" restarts only phones already synced.
import sys
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80])
    return s.replace(a, b)
fz, idx = sys.argv[1], sys.argv[2]
s = open(fz).read()
old = 'const go = () => { if (this.state.screen === "fanzone" && !this.state.pollOn) { this._pollKind = P.autoPoll; this.pollStart(); } };'
new = 'const go = () => { if ((this._pollSynced || !new URLSearchParams(location.search).get("fp")) && this.state.screen === "fanzone" && !this.state.pollOn) { this._pollKind = P.autoPoll; this.pollStart(); } };'
assert s.count(old) == 3
# the first two are the auto-start paths; the third is pollSync's own
i = s.index(old); s = s[:i] + new + s[i+len(old):]
i = s.index(old); s = s[:i] + new + s[i+len(old):]
s = rep(s, '      if (e.data && (e.data.fz === "shown" || e.data.fz === "sync") && this.P.autoPoll) this.pollSync();',
           '      if (e.data && this.P.autoPoll && (e.data.fz === "sync" || (e.data.fz === "shown" && this._pollSynced))) this.pollSync();')
s = rep(s, '    const P = this.P; clearInterval(this._autoPollT); clearTimeout(this._pollSyncT);',
           '    const P = this.P; this._pollSynced = true; clearInterval(this._autoPollT); clearTimeout(this._pollSyncT);')
s = rep(s, '    this._pollSyncT = setTimeout(() => { go(); this._autoPollT = setInterval(go, 4000); }, 350);',
           '    this._pollSyncT = setTimeout(() => { go(); this._autoPollT = setInterval(go, 4000); }, 120);')
open(fz, 'w').write(s)
t = open(idx).read()
t = rep(t, 'all.forEach(function (x) { x.classList.add("ready"); try { x.contentWindow.postMessage({ fz: "sync" }, "*"); } catch (err) {} });',
           'all.forEach(function (x) { x.classList.add("ready"); setTimeout(function () { try { x.contentWindow.postMessage({ fz: "sync" }, "*"); } catch (err) {} }, 600); });')
open(idx, 'w').write(t)
print("ok")
# (applied after the above) send the sync once per set
t = open(idx).read()
t = rep(t, 'if (all.every(function (x) { return x.getAttribute("data-ok"); })) all.forEach(function (x) { x.classList.add("ready"); setTimeout(',
           'if (all.every(function (x) { return x.getAttribute("data-ok"); })) all.forEach(function (x) { x.classList.add("ready"); if (!x.hasAttribute("data-synced")) x.setAttribute("data-synced", "1"), setTimeout(')
open(idx, 'w').write(t)
