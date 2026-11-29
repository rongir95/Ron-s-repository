#!/usr/bin/env python3
"""Patch for the live FanZone.dc.html: Poll V3 becomes the Poll 80-20 card (Figma 38:187302 / card 96:118671):
6/8 inset, 2px subtle border, radius 8, #0C161C; "Poll is open" + timer + circled chevron; Bundesliga label,
"Who is the most clinical finisher?" + green OPEN chip; 3 players on 48px rows. After you vote every row
fills with its %, and your avatar sits beside your pick. Footer: fans + "5.7K fans Voted".
   python3 tools/live/poll8020-fanzone.py FanZone.dc.html"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit('expected %d: %s' % (n, a[:90]))
    s = s.replace(a, b)

# ---- template: the V3 section body
start = s.index('<section class="fz-poll {{ pollCls }}" aria-label="Poll" style="position:relative;pointer-events:auto;box-sizing:border-box;padding:8px;background:rgba(8,14,18,.64);')
end = s.index('</section>', start) + len('</section>')
if 'v3Toggle' not in s[start:end]: raise SystemExit('not the v3 section')
NEW = '''<section class="fz-poll {{ pollCls }}" aria-label="Poll" style="position:relative;pointer-events:auto;box-sizing:border-box;padding:6px 8px;background:#080E12;font-family:'DAZN Oscine',sans-serif;color:#F9FAFA;">
            <!-- Poll 80-20 (Figma 38:187302 / 96:118671) -->
            <div style="box-sizing:border-box;border:2px solid rgba(249,250,250,.1);border-radius:8px;background:#0C161C;padding:12px;display:flex;flex-direction:column;gap:12px;">
              <button onClick="{{ v3Toggle }}" aria-label="{{ v3ToggleLabel }}" style="display:flex;align-items:center;justify-content:space-between;height:24px;width:100%;box-sizing:border-box;padding:0;border:0;background:transparent;cursor:pointer;font-family:inherit;color:#F9FAFA;">
                <span style="display:flex;align-items:center;gap:6px;"><img src="assets/poll80/icon.svg" alt="" width="24" height="24" style="display:block;"><span style="font-weight:700;font-size:14px;line-height:1;white-space:nowrap;">Poll is open</span></span>
                <span style="display:flex;align-items:center;gap:4px;">
                  <span style="width:57px;box-sizing:border-box;padding:4px 6px;text-align:left;font-weight:400;font-size:12px;letter-spacing:.12px;line-height:1;white-space:nowrap;font-variant-numeric:tabular-nums;">{{ v3Timer }}</span>
                  <img src="assets/poll80/chev.svg" alt="" width="24" height="24" style="display:block;transform:rotate({{ v3ChevRot }}deg);transition:transform .25s ease;">
                </span>
              </button>
              <sc-if value="{{ v3Open }}" hint-placeholder-val="{{ true }}">
              <div style="display:flex;flex-direction:column;gap:4px;">
                <div style="display:flex;flex-direction:column;gap:12px;padding-bottom:12px;">
                  <div style="display:flex;align-items:center;gap:8px;">
                    <div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:4px;">
                      <span style="font-size:12px;letter-spacing:.12px;line-height:1.2;color:#8D9295;">Bundesliga</span>
                      <span style="font-weight:700;font-size:16px;line-height:1.2;color:#F9FAFA;">Who is the most clinical finisher?</span>
                    </div>
                    <span style="flex-shrink:0;min-height:20px;box-sizing:border-box;padding:4px 6px;border-radius:8px;background:#6EDB98;color:#080E12;font-weight:700;font-size:12px;line-height:1;text-transform:uppercase;display:flex;align-items:center;">Open</span>
                  </div>
                  <sc-for list="{{ v3Options }}" as="o" hint-placeholder-count="3">
                    <button onClick="{{ o.pick }}" disabled="{{ v3Voted }}" aria-label="{{ o.name }}" style="position:relative;display:flex;align-items:center;gap:8px;height:48px;width:100%;box-sizing:border-box;padding:0 8px;border:0;border-radius:12px;background:rgba(249,250,250,.12);overflow:hidden;cursor:pointer;text-align:left;font-family:inherit;color:#F9FAFA;">
                      <span aria-hidden="true" style="position:absolute;left:0;top:0;bottom:0;width:{{ o.fillW }}%;background:rgba(249,250,250,.08);transition:width .8s cubic-bezier(.22,1,.36,1);"></span>
                      <img src="{{ o.img }}" alt="" width="36" height="36" style="position:relative;flex-shrink:0;display:block;width:36px;height:36px;border-radius:50%;">
                      <span style="position:relative;flex:1;min-width:0;font-weight:400;font-size:16px;line-height:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{{ o.name }}</span>
                      <sc-if value="{{ o.mine }}" hint-placeholder-val="{{ false }}">
                        <img src="assets/poll80/me.png" alt="Your vote" width="24" height="24" style="position:relative;flex-shrink:0;display:block;animation:fzFadeIn .3s ease;">
                      </sc-if>
                      <sc-if value="{{ o.showPct }}" hint-placeholder-val="{{ false }}">
                        <span style="position:relative;flex-shrink:0;width:32px;text-align:right;font-weight:700;font-size:16px;line-height:1;color:#F9FAFA;animation:fzFadeIn .3s ease;">{{ o.pct }}%</span>
                      </sc-if>
                    </button>
                  </sc-for>
                </div>
                <div style="border-top:1px solid rgba(249,250,250,.1);padding:4px 0;">
                  <div style="height:24px;display:flex;align-items:center;gap:6px;"><img src="assets/poll80/fans.png" alt="" width="32" height="16" style="display:block;"><span style="font-size:12px;line-height:1.52;color:#C5C7CA;white-space:nowrap;">{{ v3Fans }} fans Voted</span></div>
                </div>
              </div>
              </sc-if>
            </div>
          </section>'''
s = s[:start] + NEW + s[end:]
rep('<!-- Poll V3 (FanZone Updates "Fanzone new poll" 9114:72508 / poll section 9114:73248): scrim section over the chat, 8px inset card, 2px subtle border, radius 12 -->',
    '<!-- Poll V3 = Poll 80-20 (Figma 38:187302): card over the chat -->')

# ---- data
rep('''    const base = s.v3Pcts || [41, 17, 21, 21];
    const O = [
      { id: "arsenal", name: "Arsenal", crest: "assets/icons/arsenal.svg" },
      { id: "realmadrid", name: "Real Madrid", crest: "assets/img/logo-realmadrid.png" },
      { id: "bayern", name: "Bayern Munich", crest: "assets/vec/tiles/img-logo-bayern.svg" },
      { id: "barcelona", name: "Barcelona", crest: "assets/img/logo-barcelona.png" },
    ];''', '''    const base = (s.v3Pcts && s.v3Pcts.length === 3) ? s.v3Pcts : [45, 25, 30];
    const O = [
      { id: "kane", name: "Harry Kane", img: "assets/poll80/kane.png" },
      { id: "martinez", name: "Lautaro Martínez", img: "assets/poll80/martinez.png" },
      { id: "mbappe", name: "Kylian Mbappé", img: "assets/poll80/mbappe.png" },
    ];''')
rep('      v3Voted: voted,\n', '      v3Voted: voted, v3Fans: voted ? "5.8K" : "5.7K",\n')
rep('return Object.assign({}, o, { pct: base[i], mine, showPct: voted && !mine, fillW: voted ? base[i] : 0,',
    'return Object.assign({}, o, { pct: base[i], mine, showPct: voted, fillW: voted ? base[i] : 0,')
rep('''            const p = (st.v3Pcts || [41, 17, 21, 21]).slice();
            const j = p.indexOf(Math.max(...p.filter((_, k) => k !== i)));
            const amt = Math.min(6, p[j] - 5);''', '''            const p = (st.v3Pcts && st.v3Pcts.length === 3 ? st.v3Pcts : [45, 25, 30]).slice();
            const j = p.indexOf(Math.max(...p.filter((_, k) => k !== i)));
            const amt = Math.min(2, p[j] - 5);''')
rep('v3Pcts: [41, 17, 21, 21], cpPcts:', 'v3Pcts: [45, 25, 30], cpPcts:')
open(p, 'w', encoding='utf-8').write(s); print('ok')
