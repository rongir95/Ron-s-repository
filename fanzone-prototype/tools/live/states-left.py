# State switcher: lifted out of the phone to the left of the phone row, as a titled vertical card
# with an icon per state and a yellow bar on the active one.
import sys
def rep(s, a, b):
    assert s.count(a) == 1, a[:80]
    return s.replace(a, b)
idx = sys.argv[1]
t = open(idx).read()
t = rep(t, '      el.innerHTML = setHTML(f);\n',
 '      el.innerHTML = setHTML(f);\n'
 '      el.querySelectorAll(".fp-states").forEach(function (s) { el.classList.add("has-states"); el.appendChild(s); });\n')
t = rep(t, "(ph && ph.states ? '<div class=\"seg fp-states\" role=\"group\" aria-label=\"State\">' + ph.states.map(function (st, k) { return '<button type=\"button\" data-st=\"' + st.id + '\" aria-pressed=\"' + (k ? 'false' : 'true') + '\">' + st.label + '</button>'; }).join(\"\") + '</div>' : '')",
 "(ph && ph.states ? '<div class=\"fp-states\" role=\"group\" aria-label=\"State\"><div class=\"fps-hd\">States</div>' + ph.states.map(function (st, k) { return '<button type=\"button\" data-st=\"' + st.id + '\" aria-pressed=\"' + (k ? 'false' : 'true') + '\"><span class=\"fps-ic\" style=\"--c:' + (st.color || '#111') + '\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><use href=\"#fpi-' + (st.icon || 'more') + '\"/></svg></span><span class=\"fps-tx\"><b>' + st.label + '</b>' + (st.sub ? '<small>' + st.sub + '</small>' : '') + '</span></button>'; }).join(\"\") + '</div>' : '')")
t = rep(t, 'states: [{ id: "removed", label: "Message removed" }, { id: "muted", label: "Time-out" }, { id: "blocked", label: "Blocked" }]',
 'states: [{ id: "removed", label: "Message removed", sub: "A moderator took it down", icon: "comment-x", color: "#E5484D" }, { id: "muted", label: "Time-out", sub: "Can\'t chat for 2:30", icon: "timer", color: "#B8A600" }, { id: "blocked", label: "Blocked", sub: "Chat is off for good", icon: "ban", color: "#E07A00" }]')
t = rep(t, '<symbol id="fpi-ban"',
 '<symbol id="fpi-comment-x" viewBox="0 0 24 24"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="m14.5 7.5-5 5M9.5 7.5l5 5"/></symbol>'
 '<symbol id="fpi-timer" viewBox="0 0 24 24"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M10 2h4"/></symbol><symbol id="fpi-ban"')
t = rep(t, '  .fp-states { position: absolute; left: 100%; top: 50%; transform: translateY(-50%); margin-left: 24px; grid-auto-flow: row; grid-auto-rows: auto; grid-auto-columns: auto; background: #fff; box-shadow: 0 8px 20px -14px rgba(17, 17, 17, .35); }\n  .fp-states button { white-space: nowrap; padding: 8px 14px; text-align: left; }\n',
 '''  .fp-set.has-states { position: relative; }
  .fp-states { position: absolute; right: calc(100% + 36px); top: 50%; transform: translateY(-50%); width: 200px; box-sizing: border-box; padding: 8px; display: flex; flex-direction: column; gap: 2px; background: rgba(255,255,255,.86); -webkit-backdrop-filter: blur(12px); backdrop-filter: blur(12px); border: 1px solid rgba(17,17,17,.07); border-radius: 16px; box-shadow: 0 1px 2px rgba(17,17,17,.06), 0 18px 40px -18px rgba(17,17,17,.28); }
  .fps-hd { padding: 6px 10px 8px; font-size: 10.5px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #8a9094; }
  .fp-states button { position: relative; display: flex; align-items: center; gap: 10px; width: 100%; padding: 9px 10px; border: 0; border-radius: 10px; background: transparent; text-align: left; cursor: pointer; color: #111; font: inherit; transition: background-color .18s ease; }
  .fp-states button:hover { background: rgba(17,17,17,.04); }
  .fp-states button[aria-pressed="true"] { background: #fff; box-shadow: 0 1px 2px rgba(17,17,17,.1), 0 0 0 1px rgba(17,17,17,.06); }
  .fp-states button::before { content: ""; position: absolute; left: -8px; top: 10px; bottom: 10px; width: 3px; border-radius: 0 3px 3px 0; background: #FFFA00; opacity: 0; transform: scaleY(.4); transition: opacity .2s ease, transform .25s cubic-bezier(.22,1,.36,1); }
  .fp-states button[aria-pressed="true"]::before { opacity: 1; transform: none; }
  .fps-ic { flex: none; width: 30px; height: 30px; border-radius: 9px; display: flex; align-items: center; justify-content: center; color: var(--c); background: color-mix(in srgb, var(--c) 12%, transparent); }
  .fps-ic svg { width: 16px; height: 16px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
  .fps-tx { min-width: 0; display: flex; flex-direction: column; gap: 2px; }
  .fps-tx b { font-size: 13px; font-weight: 700; line-height: 1.2; color: #111; }
  .fps-tx small { font-size: 11px; line-height: 1.25; color: #8a9094; white-space: nowrap; }
  .fp-states button:not([aria-pressed="true"]) .fps-ic { filter: saturate(.7); opacity: .85; }
''')
open(idx, 'w').write(t)
print("ok")
# note for the redesigned blockers (applied in the same pass)
