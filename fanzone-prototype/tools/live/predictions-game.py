#!/usr/bin/env python3
"""Patch for the live index: the Predictions slide shows the three screens of the "Predictions · Game" artifact
(pred/: Standalone game, inside FanZone, widget on the match page). Our Scores phone moves to its own slide;
our Fixture page phone was the same idea as the widget, so it goes.
   python3 tools/live/predictions-game.py index.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)
rep('{"id": "predictions", "name": "Predictions + Leaderboard", "cat": "General", "kind": "new", "screens": 2}',
    '{"id": "predictions", "name": "Predictions + Leaderboard", "cat": "General", "kind": "new", "screens": 3}, {"id": "predscores", "name": "Predictions on Scores", "cat": "General", "kind": "new", "screens": 1}')
rep('var FP_ICON = {', 'var FP_ICON = {"predscores": "chart-up", ')
rep('''    PAGES.predictions = { phones: [{ src: "screens.html?v=predict", label: "Scores", plain: true }, { src: "screens.html?v=predictfix", label: "Fixture page" }], note: "<b>New:</b> predictions outside FanZone. On Scores, tap Predict under a match: the drawer opens, pick an answer and it shows your prediction. The fixture page has the prediction card too." };''',
    '''    PAGES.predictions = { phones: [{ src: "pred/game.html", label: "Standalone", plain: true }, { src: "pred/fanzone.html", label: "In FanZone", plain: true }, { src: "pred/match.html", label: "Widget · Match page", plain: true }], note: "<b>New:</b> the Predictions game in three places: on its own, inside FanZone, and as a widget on the match page. On the match page, pick a team in the widget, then Predict more opens the game as a sheet." };
    PAGES.predscores = { phones: [{ src: "screens.html?v=predict", label: "Scores", plain: true }], note: "<b>New:</b> predictions on Scores. Tap Predict under a match: the drawer opens, pick an answer and it shows your prediction." };''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
