# New landscape page: Choose your team (Current, Figma 56:212932) -> landscape.html?v=team
import sys
def rep(s, a, b):
    assert s.count(a) == 1, a[:80]
    return s.replace(a, b)
idx = sys.argv[1]
t = open(idx).read()
t = rep(t, '{"id": "lpin", "name": "Pinned image", "cat": "Activations", "kind": "land", "screens": 2}',
           '{"id": "lpin", "name": "Pinned image", "cat": "Activations", "kind": "land", "screens": 2}, {"id": "lteam", "name": "Choose your team", "cat": "Activations", "kind": "land", "screens": 2}')
t = rep(t, '"lpin": "image",', '"lpin": "image", "lteam": "shirt",')
t = rep(t, '    PAGES.lquiz = { land: [cur, nxt],',
           '    PAGES.lteam = { land: [{ q: "v=team", label: "Current" }, nxt], note: "<b>Current:</b> in landscape, choosing your team sits over the match, bottom right: the question with its timer bar and a crest for each team. Tap one to pick it. The 80-20 version isn\'t designed yet." };\n    PAGES.lquiz = { land: [cur, nxt],')
open(idx, 'w').write(t)
print("ok")
