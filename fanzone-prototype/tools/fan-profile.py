"""Inject a light fan-profile sheet into a standalone page (comments / reactions lists).
Tap an avatar or a name in .cm / .rl rows and the fan's profile slides up (same look as the deck's fan profiles)."""
import sys
CSS = r'''
/* fan profile sheet: tap an avatar or a name in comments / reactions */
.fp-scrim { position: absolute; inset: 0; z-index: 40; background: rgba(0,0,0,.55); opacity: 0; pointer-events: none; transition: opacity .3s ease; }
.fp-sheet { position: absolute; left: 0; right: 0; top: 96px; bottom: 0; z-index: 41; border-radius: 16px 16px 0 0; overflow: hidden; background: linear-gradient(180deg, var(--tc1, #6E0A3F) 0, var(--tc2, #3A0A28) 150px, #0C1114 260px); box-shadow: 0 -1px 0 rgba(249,250,250,.18); transform: translateY(102%); transition: transform .45s cubic-bezier(.32,.72,0,1); color: #F9FAFA; font-family: "DAZN Oscine", sans-serif; }
body.fp-open .fp-sheet { transform: none; } body.fp-open .fp-scrim { opacity: 1; pointer-events: auto; }
.fp-sheet * { box-sizing: border-box; }
.fp-grab { position: absolute; left: 50%; top: 6px; width: 36px; height: 4px; margin-left: -18px; border-radius: 2px; background: rgba(249,250,250,.35); }
.fp-ib { position: absolute; top: 16px; width: 32px; height: 32px; border-radius: 50%; background: rgba(12,17,20,.4); display: grid; place-items: center; cursor: pointer; }
.fp-ib.l { left: 16px; } .fp-ib.r { right: 16px; } .fp-ib svg { width: 16px; height: 16px; display: block; }
.fp-scr { position: absolute; inset: 0; overflow-y: auto; scrollbar-width: none; padding-bottom: 40px; } .fp-scr::-webkit-scrollbar { display: none; }
.fp-top { display: flex; align-items: center; padding: 56px 16px 0; }
.fp-av { position: relative; width: 96px; height: 96px; flex: none; border-radius: 50%; border: 3px solid var(--tc0, #A50044); padding: 5px; }
.fp-av > * { width: 100%; height: 100%; border-radius: 50%; display: grid; place-items: center; object-fit: cover; font-weight: 700; font-size: 32px; }
.fp-who { flex: 1; min-width: 0; padding-left: 12px; display: flex; flex-direction: column; gap: 8px; }
.fp-bub { align-self: flex-start; max-width: 100%; height: 36px; padding: 12px; border-radius: 18px; background: linear-gradient(270deg, rgba(249,250,250,.6) 2%, #F9FAFA 51%); color: #080E12; font-size: 12px; line-height: 12px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; box-shadow: 0 4px 2px rgba(0,0,0,.12), 0 14px 7px rgba(0,0,0,.16); }
.fp-nm { font-weight: 700; font-size: 20px; line-height: 1.32; }
.fp-tf { display: flex; align-items: center; gap: 16px; padding: 24px 16px 12px 24px; }
.fp-mf { flex: 1; display: flex; align-items: center; gap: 8px; min-width: 0; }
.fp-mf .cr { position: relative; width: 32px; height: 32px; border-radius: 50%; display: grid; place-items: center; flex: none; background: var(--tc0, #A50044); }
.fp-mf .cr img { width: 24px; height: 24px; object-fit: contain; display: block; }
.fp-mf .cr svg { position: absolute; left: 8px; top: -14px; width: 16px; height: 16px; }
.fp-mf small { display: block; font-size: 12px; color: #B3B9BB; } .fp-mf b { display: block; margin-top: 6px; font-size: 16px; }
.fp-fl { display: flex; align-items: center; gap: 8px; font-weight: 700; font-size: 16px; }
.fp-fl .st { display: flex; } .fp-fl .st i { width: 32px; height: 32px; border-radius: 50%; margin-right: -12px; display: grid; place-items: center; background: #F9FAFA; box-shadow: 0 0 0 1.5px #2A0A20; font-style: normal; font-size: 12px; }
.fp-fl .st i img { width: 22px; height: 22px; object-fit: contain; } .fp-fl .st i.n { margin-right: 0; background: #3D4549; color: #F9FAFA; }
.fp-btnw { height: 64px; display: flex; align-items: center; padding: 0 24px; }
.fp-btn { all: unset; box-sizing: border-box; flex: 1; min-height: 48px; padding: 12px; border-radius: 16px; background: #F3F4F6; color: #060606; font-weight: 700; font-size: 16px; display: flex; align-items: center; justify-content: center; gap: 8px; cursor: pointer; }
.fp-btn.on { background: transparent; color: #F9FAFA; box-shadow: inset 0 0 0 1.5px rgba(249,250,250,.4); }
.fp-cnt { display: flex; align-items: center; justify-content: center; gap: 36px; height: 32px; font-size: 12px; color: #C5C7CA; }
.fp-cnt i { width: 1px; height: 31px; background: rgba(249,250,250,.2); } .fp-cnt b { font-weight: 700; }
.fp-sec { margin: 24px 16px 12px; font-size: 16px; }
.fp-chips { display: flex; gap: 8px; padding: 0 16px; overflow: hidden; }
.fp-chip { flex: none; height: 36px; padding: 0 14px 0 6px; border-radius: 18px; background: rgba(249,250,250,.1); display: flex; align-items: center; gap: 8px; font-size: 14px; }
.fp-chip img { width: 24px; height: 24px; border-radius: 50%; object-fit: contain; display: block; }
.cm .av, .cm .u b, .rl { cursor: pointer; }
'''
HTML = r'''<div class="fp-scrim" id="fpScrim"></div>
<section class="fp-sheet" id="fpSheet" aria-label="Fan profile"><i class="fp-grab"></i>
  <span class="fp-ib l" aria-hidden="true"><svg viewBox="0 0 16 16" fill="#F9FAFA"><circle cx="3" cy="8" r="1.4"/><circle cx="8" cy="8" r="1.4"/><circle cx="13" cy="8" r="1.4"/></svg></span>
  <span class="fp-ib r" id="fpX" role="button" aria-label="Close"><svg viewBox="0 0 16 16" fill="none" stroke="#F9FAFA" stroke-width="1.8" stroke-linecap="round"><path d="M3.5 3.5l9 9M12.5 3.5l-9 9"/></svg></span>
  <div class="fp-scr">
    <div class="fp-top"><div class="fp-av" id="fpAv"></div><div class="fp-who"><div class="fp-bub" id="fpBub"></div><div class="fp-nm" id="fpNm"></div></div></div>
    <div class="fp-tf"><div class="fp-mf"><span class="cr"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 13.5 1 5l4 3.2L8 2.5l3 5.7L15 5l-1 8.5z" fill="#F5B800"/></svg><img id="fpCrest" alt=""></span><span><small>My Favorite</small><b id="fpTeam"></b></span></div>
      <div class="fp-fl"><span class="st"><i><img src="assets/img/logo-chelsea.png" alt=""></i><i><img src="assets/img/logo-realmadrid.png" alt=""></i><i class="n">+3</i></span>Following</div></div>
    <div class="fp-btnw"><button type="button" class="fp-btn" id="fpBtn"></button></div>
    <div class="fp-cnt"><span>Following <b id="fpFing"></b> fans</span><i></i><span>Followed by <b id="fpFby"></b> Fans</span></div>
    <div class="fp-sec">Interests you share</div>
    <div class="fp-chips"><span class="fp-chip"><img id="fpChipCrest" alt=""><span id="fpChipTeam"></span></span><span class="fp-chip"><img src="assets/img/in-football.png" alt="">Football</span><span class="fp-chip"><img src="assets/img/in-laliga.png" alt="">LaLiga</span></div>
  </div>
</section>
'''
JS = r'''<script>
/* fan profile: tap an avatar or a name in comments / reactions */
(function () {
  var TEAMS = [
    { n: "Barcelona", c: "assets/img/logo-barcelona.png", t0: "#A50044", t1: "#6E0A3F", t2: "#3A0A28", s: "More than a club. Always Barça. 💙❤️" },
    { n: "Bayern Munich", c: "assets/img/logo-bayern.png", t0: "#DC052D", t1: "#7A0A1E", t2: "#3A0A12", s: "Mia san mia! ❤️" },
    { n: "Borussia Dortmund", c: "assets/poll/logo-bvb.png", t0: "#FFD900", t1: "#5E5200", t2: "#2B2600", s: "Black and yellow forever! 🖤💛" },
    { n: "Real Madrid", c: "assets/img/logo-realmadrid.png", t0: "#FEBE10", t1: "#3B3F6B", t2: "#1E2140", s: "Hala Madrid! 🤍" }
  ];
  var b = document.body, $ = function (id) { return document.getElementById(id); }, on = false, base = 0;
  function h(n) { var x = 0; for (var i = 0; i < n.length; i++) x = (x * 31 + n.charCodeAt(i)) >>> 0; return x; }
  function setBtn(nm) { $("fpBtn").classList.toggle("on", on); $("fpBtn").textContent = on ? "✓ Following" : "Follow " + nm; $("fpFby").textContent = base + (on ? 1 : 0); }
  function open(nm, avEl) {
    var k = h(nm), t = TEAMS[k % TEAMS.length], s = $("fpSheet").style;
    s.setProperty("--tc0", t.t0); s.setProperty("--tc1", t.t1); s.setProperty("--tc2", t.t2);
    var av = $("fpAv"); av.innerHTML = "";
    var img = avEl && avEl.querySelector("img");
    if (img) { var i = document.createElement("img"); i.src = img.src; i.alt = ""; av.appendChild(i); }
    else { var d = document.createElement("span"); d.textContent = (avEl && avEl.textContent.trim()) || nm.charAt(0); d.style.background = getComputedStyle(avEl).backgroundColor; d.style.color = getComputedStyle(avEl).color; av.appendChild(d); }
    $("fpNm").textContent = nm; $("fpBub").textContent = t.s; $("fpTeam").textContent = t.n; $("fpCrest").src = t.c; $("fpChipCrest").src = t.c; $("fpChipTeam").textContent = t.n;
    $("fpFing").textContent = 40 + k % 300; base = 20 + (k >>> 3) % 400; on = false; setBtn(nm);
    $("fpBtn").onclick = function () { on = !on; setBtn(nm); };
    b.classList.add("fp-open");
  }
  function close() { b.classList.remove("fp-open"); }
  $("fpX").addEventListener("click", close); $("fpScrim").addEventListener("click", close);
  document.addEventListener("click", function (e) {
    var row = e.target.closest && (e.target.closest(".rl") || ((e.target.closest(".cm .av") || e.target.closest(".cm .u b")) && e.target.closest(".cm")));
    if (!row) return;
    var nmEl = row.querySelector(".u b") || row.querySelector("b"); var nm = nmEl ? nmEl.textContent.trim() : "Fan";
    if (nm === "You") return;
    e.stopPropagation(); open(nm, row.querySelector(".av"));
  }, true);
  window.addEventListener("message", function (e) { var d = e.data || {}; if (d.fz === "state" || d.fz === "shown") close(); });
})();
</script>
'''
for p in sys.argv[1:]:
    s = open(p).read()
    if 'id="fpSheet"' in s: print(p, 'already'); continue
    s = s.replace('</style>', CSS + '</style>', 1)
    i = s.rindex('</body>')
    s = s[:i] + HTML + JS + s[i:]
    open(p, 'w').write(s); print(p, 'ok')
