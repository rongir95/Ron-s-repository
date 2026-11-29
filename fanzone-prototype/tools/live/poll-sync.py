# Poll page: both phones' polls start together. The deck posts {fz:"sync"} once every phone in a set has drawn,
# and {fz:"shown"} when the slide shows; on either, a phone with ?poll= restarts its poll so the enter plays in step.
import sys
def rep(s, a, b):
    assert s.count(a) == 1, a[:80]
    return s.replace(a, b)
fz, idx = sys.argv[1], sys.argv[2]
s = open(fz).read()
s = rep(s, '      if (e.data && e.data.fz === "shown" && new URLSearchParams(location.search).get("moment") === "focus")',
 '      if (e.data && (e.data.fz === "shown" || e.data.fz === "sync") && this.P.autoPoll) this.pollSync();\n'
 '      if (e.data && e.data.fz === "shown" && new URLSearchParams(location.search).get("moment") === "focus")')
s = rep(s, '  pollStart() {\n',
 '  // restart the auto poll now, so phones side by side enter together\n'
 '  pollSync() {\n'
 '    const P = this.P; clearInterval(this._autoPollT); clearTimeout(this._pollSyncT);\n'
 '    const go = () => { if (this.state.screen === "fanzone" && !this.state.pollOn) { this._pollKind = P.autoPoll; this.pollStart(); } };\n'
 '    this.pollEnd(true);\n'
 '    this._pollSyncT = setTimeout(() => { go(); this._autoPollT = setInterval(go, 4000); }, 350);\n'
 '  }\n'
 '  pollStart() {\n')
open(fz, 'w').write(s)
t = open(idx).read()
t = rep(t, 'if (all.every(function (x) { return x.getAttribute("data-ok"); })) all.forEach(function (x) { x.classList.add("ready"); });',
 'if (all.every(function (x) { return x.getAttribute("data-ok"); })) all.forEach(function (x) { x.classList.add("ready"); try { x.contentWindow.postMessage({ fz: "sync" }, "*"); } catch (err) {} });')
open(idx, 'w').write(t)
print("ok")
