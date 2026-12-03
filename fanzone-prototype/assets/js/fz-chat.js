/* One FanZone chat for the whole deck.
   Every phone that shows the match chat takes its messages from this list, on one shared clock:
   message k of the list arrives at k * STEP ms on the wall clock, so two phones side by side
   show the same messages at the same moment, whichever page they are.
   FZCHAT.recent(n)  -> the last n messages up to now (seed the chat with these)
   FZCHAT.onTick(cb) -> cb(message) each time a new message arrives
   A message is { key, name, text, avatar, host } (host: the FanZone host, with the HOST tag). */
(function () {
  var HOST = "assets/pinned/host-avatar.png";
  var POOL = [
    { name: "Ayaka", text: "Mia san mia‼️", avatar: "uploads/4-d33fc601.png" },
    { name: "Hina", text: "Musiala is unplayable tonight, Dortmund can’t get near him", avatar: "uploads/18.png" },
    { name: "Kaito", text: "Kane offside AGAIN", avatar: "uploads/12.png" },
    { name: "Sora", text: "SO CLOSE ‼️ Musiala hits the post 🔥🔥", avatar: "uploads/19.png" },
    { name: "Misaki", text: "What a pass from Kimmich! Who’s scoring next? Drop your picks", avatar: HOST, host: true },
    { name: "Ren", text: "Kobel with the save of the season, what a wall", avatar: "assets/img/av110.png" },
    { name: "Ai", text: "how is that not a yellow 😡", avatar: "uploads/1-fd1da97a.png" },
    { name: "Haruto", text: "Guirassy has been so quiet this half, Dortmund need to get him on the ball more or Bayern just run the game", avatar: "assets/img/av124.png" },
    { name: "Yuki", text: "var check… here we go again 😒", avatar: "uploads/13.png" },
    { name: "Riku", text: "Neuer rushing off his line every time, he’s giving me a heart attack 😬", avatar: "uploads/1-fd1da97a.png" },
    { name: "Nao", text: "Olise’s work rate is insane", avatar: "uploads/14.png" },
    { name: "Misaki", text: "The midfielders are also playing well. Their passes are accurate.", avatar: HOST, host: true },
    { name: "Emi", text: "still 0-0 and my nerves are gone 😭", avatar: "uploads/8.png" },
    { name: "Taiga", text: "Adeyemi coming on changes everything, Dortmund finally have pace on the break", avatar: "assets/img/av139.png" },
    { name: "Kenji", text: "that Musiala turn 🤯", avatar: "uploads/2-ac602cb6.png" },
    { name: "Rina", text: "Bayern need to stop giving the ball away in their own half, BVB are pressing every mistake", avatar: "assets/img/av190.png" },
    { name: "Mei", text: "Der Klassiker never disappoints ❤️", avatar: "uploads/11.png" },
    { name: "Aoi", text: "penalty!!!", avatar: "uploads/18.png" },
    { name: "Misaki", text: "Another good chance! Shoot!", avatar: HOST, host: true },
    { name: "Yui", text: "Olise vs Schlotterbeck is the matchup to watch second half", avatar: "uploads/3-0a35ccd5.png" },
    { name: "Sana", text: "ref is a joke", avatar: "uploads/19.png" },
    { name: "Daiki", text: "CORNER", avatar: "uploads/12.png" },
    { name: "Akari", text: "Bayern’s high line is so risky against Adeyemi’s pace, one ball over the top and it’s a 1v1 every time", avatar: "uploads/15-0b0a6991.png" },
    { name: "Ryo", text: "foul all day", avatar: "uploads/4-d33fc601.png" },
    { name: "Misaki", text: "Echte Liebe or Mia san mia? Tell us who you’re backing tonight", avatar: HOST, host: true },
    { name: "Sho", text: "why is he shooting from there 😭", avatar: "uploads/13.png" },
    { name: "Miku", text: "level at the break, this is exactly the Klassiker we were promised 👏", avatar: "uploads/18.png" }
  ];
  var STEP = 2800, L = POOL.length;
  function tick() { return Math.floor(Date.now() / STEP); }
  function at(k) { var m = POOL[((k % L) + L) % L], o = { key: k }; for (var p in m) o[p] = m[p]; return o; }
  function recent(n) { var t = tick(), out = []; for (var k = t - n + 1; k <= t; k++) out.push(at(k)); return out; }
  function onTick(cb) {
    var last = tick();
    (function loop() {
      var now = Date.now(), next = (Math.floor(now / STEP) + 1) * STEP;
      setTimeout(function () { var t = tick(); while (last < t) { last++; if (held()) continue; try { cb(at(last)); } catch (e) {} } loop(); }, next - now + 20);
    })();
  }
  // scroll the chat yourself: scrolled up, it holds still and no new messages come in; back at the bottom they flow again.
  // FZCHAT.scroll(el) makes a bottom-anchored chat scrollable; FZCHAT.hold(fn) adds another "scrolled up?" check (a page that scrolls its own way).
  var SC = [], HOLDS = [], css = false;
  function held() { for (var i = 0; i < SC.length; i++) if (SC[i]._up && SC[i].isConnected) return true; for (var j = 0; j < HOLDS.length; j++) try { if (HOLDS[j]()) return true; } catch (e) {} return false; }
  function stick(c) { if (!c._up) { c.scrollTop = c.scrollHeight; c._last = c.scrollTop; } }
  function scroll(c) {
    if (!c || c._fzs) return c; c._fzs = true; c._last = 0;
    if (!css) { css = true; var st = document.createElement("style"); st.textContent = ".fzs { overflow: hidden; overflow-y: auto !important; scrollbar-width: none; overscroll-behavior: contain; justify-content: flex-start !important; } .fzs::-webkit-scrollbar { display: none; } .fzs > :first-child { margin-top: auto; }"; document.head.appendChild(st); }
    c.classList.add("fzs");
    // only your own scroll up holds it (ours only ever moves down)
    c.addEventListener("scroll", function () { var gap = c.scrollHeight - c.scrollTop - c.clientHeight; if (c.scrollTop < c._last - 2 && gap > 12) c._up = true; else if (gap <= 12) c._up = false; c._last = c.scrollTop; }, { passive: true });
    SC.push(c); if (SC.length === 1) (function pin() { SC.forEach(stick); requestAnimationFrame(pin); })();
    return c;
  }
  function hold(fn) { HOLDS.push(fn); }
  // pages whose chat is #chat.chat get it without asking
  function auto() { var c = document.getElementById("chat"); if (c && c.classList.contains("chat")) scroll(c); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", auto); else setTimeout(auto, 0);
  window.FZCHAT = { POOL: POOL, STEP: STEP, HOST: HOST, tick: tick, at: at, recent: recent, onTick: onTick, scroll: scroll, hold: hold, held: held };
})();
