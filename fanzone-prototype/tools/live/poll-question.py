# Every poll in the deck asks the same question: "Who is the most clinical finisher?"
import sys
def rep(s, a, b):
    assert s.count(a) == 1, a[:80]
    return s.replace(a, b)
fz, land = sys.argv[1], sys.argv[2]
s = open(fz).read()
s = rep(s, '>Who will win the Champions League this season?</div>', '>Who is the most clinical finisher?</div>')
s = rep(s, 'const P = [["arsenal", "Arsenal"], ["realmadrid", "Real Madrid"], ["bayern", "Bayern Munich"], ["barcelona", "Barcelona"]];',
           'const P = [["kane", "Harry Kane"], ["martinez", "Lautaro Martínez"], ["mbappe", "Kylian Mbappé"], ["haaland", "Erling Haaland"]];')
open(fz, 'w').write(s)
t = open(land).read()
t = rep(t, 'Who&rsquo;s the best player?', 'Who is the most clinical finisher?')
t = rep(t, 'var O = [["Harry Kane", 58], ["Guirassy", 42]], pT = 0;', 'var O = [["Kane", 58], ["Haaland", 42]], pT = 0;')
open(land, 'w').write(t)
print("ok")
