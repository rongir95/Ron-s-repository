# Live and Coming Up cards on the match page: built in HTML (split team colours, crests, Bundesliga badge) instead of baked JPGs.
import sys
CARDS = {
  "0": ("#001F46", "#FFFFFF", "pred/img/logo-leipzig.png", "pred/img/logo-schalke.png"),
  "1": ("#1D9154", "#19171A", "pred/img/logo-bremen.png", "pred/img/logo-freiburg.png"),
  "2": ("#EC0139", "#FFD900", "assets/vec/bayern.svg", "pred/img/logo-dortmund.png"),
}
OLD = '<img src="assets/fixture/cr{i}.jpg" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;">'
def card(l, r, a, b):
    crest = 'position:absolute;top:47px;width:66px;height:66px;object-fit:contain;display:block;'
    return ('<span style="position:absolute;inset:0;display:flex;"><span style="flex:1;background:' + l + ';"></span><span style="flex:1;background:' + r + ';"></span></span>'
            '<img src="' + a + '" alt="" style="' + crest + 'left:38px;">'
            '<img src="' + b + '" alt="" style="' + crest + 'left:180px;">'
            '<span style="position:absolute;left:118px;top:56px;width:48px;height:48px;box-sizing:border-box;border-radius:7px;background:#fff;box-shadow:0 1px 4px rgba(0,0,0,.18);display:flex;align-items:center;justify-content:center;"><img src="assets/vec/bundesliga.svg" alt="Bundesliga" style="width:36px;height:36px;display:block;"></span>')
for p in sys.argv[1:]:
    s = open(p).read()
    for i, c in CARDS.items():
        o = OLD.replace("{i}", i)
        assert s.count(o) == 1, (p, i, s.count(o))
        s = s.replace(o, card(*c))
    open(p, 'w').write(s)
print("ok")
