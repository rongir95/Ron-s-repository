# Free 4 artifact file slots (512 cap) for motion/: repoint byte-identical duplicates to their originals.
import sys
MAP = {"uploads/5-77ed6223.png": "uploads/19.png", "uploads/9-244c1b8c.png": "uploads/18.png",
       "assets/img/mw-nfl2.png": "assets/img/mw-nfl.png", "assets/img/mw-ufc2.png": "assets/img/mw-ufc.png"}
for p in sys.argv[1:]:
    s = open(p).read()
    for a, b in MAP.items(): s = s.replace(a, b)
    open(p, 'w').write(s)
print("ok")
