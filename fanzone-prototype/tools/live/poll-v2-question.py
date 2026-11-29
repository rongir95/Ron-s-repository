# Poll V2 also asks "Who is the most clinical finisher?" (players instead of clubs; internal ids unchanged)
import sys
def rep(s, a, b):
    assert s.count(a) == 1, a[:80]
    return s.replace(a, b)
for p in sys.argv[1:]:
    s = open(p).read()
    s = rep(s, '>Who wins the league title?<', '>Who is the most clinical finisher?<')
    s = rep(s, '{ id: "fcb", name: "FC Bayern München", logo: "assets/vec/tiles/poll-logo-fcb.svg",', '{ id: "fcb", name: "Harry Kane", logo: "assets/poll80/kane.png",')
    s = rep(s, '{ id: "bvb", name: "Borussia Dortmund", logo: "assets/poll/logo-bvb.png",', '{ id: "bvb", name: "Kylian Mbappé", logo: "assets/poll80/mbappe.png",')
    s = rep(s, '{ id: "b04", name: "Bayer 04 Leverkusen", logo: "assets/poll/logo-b04.png",', '{ id: "b04", name: "Erling Haaland", logo: "assets/poll80/haaland.png",')
    open(p, 'w').write(s)
print("ok")
