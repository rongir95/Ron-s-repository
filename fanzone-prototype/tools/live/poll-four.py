# Poll 80-20 (V3): a 4th answer, Erling Haaland (avatar exported from the Figma player component).
import sys
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80])
    return s.replace(a, b)
fz = sys.argv[1]
s = open(fz).read()
s = rep(s, '(s.v3Pcts && s.v3Pcts.length === 3) ? s.v3Pcts : [45, 25, 30]', '(s.v3Pcts && s.v3Pcts.length === 4) ? s.v3Pcts : [38, 22, 25, 15]')
s = rep(s, '(st.v3Pcts && st.v3Pcts.length === 3 ? st.v3Pcts : [45, 25, 30])', '(st.v3Pcts && st.v3Pcts.length === 4 ? st.v3Pcts : [38, 22, 25, 15])')
s = rep(s, '      { id: "mbappe", name: "Kylian Mbappé", img: "assets/poll80/mbappe.png" },\n    ];',
           '      { id: "mbappe", name: "Kylian Mbappé", img: "assets/poll80/mbappe.png" },\n      { id: "haaland", name: "Erling Haaland", img: "assets/poll80/haaland.png" },\n    ];')
s = rep(s, 'v3Pcts: [45, 25, 30]', 'v3Pcts: [38, 22, 25, 15]')
open(fz, 'w').write(s)
print("ok")
