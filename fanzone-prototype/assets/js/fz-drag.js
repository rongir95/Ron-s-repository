/* Every drawer in the deck can be dragged: up to its high state (just under the status bar), down to its low state, further down to close.
   Injected by the deck into each screen (and the screens inside them); finds drawers by shape, no markup needed. */
(function () {
  if (window.__fzDragOn) return; window.__fzDragOn = 1;
  var D = document, HIGH = 54, ZONE = 64;
  function isSheet(el) {
    if (!el || el === D.body || el === D.documentElement || el.nodeType !== 1) return false;
    var cs = getComputedStyle(el); if (cs.position !== "absolute" && cs.position !== "fixed") return false;
    if ((parseFloat(cs.borderTopLeftRadius) || 0) < 8) return false;
    var r = el.getBoundingClientRect(), vw = innerWidth, vh = innerHeight;
    return r.width >= vw - 4 && r.left <= 2 && Math.abs(r.bottom - vh) <= 3 && r.top > 30 && r.height > 120;
  }
  function sheetAt(t, y) { for (var e = t; e && e !== D.body; e = e.parentElement) if (isSheet(e)) { var r = e.getBoundingClientRect(); return y - r.top <= ZONE ? e : null; } return null; }
  function closeOf(sh) {
    var c = sh.querySelector('[data-close], [aria-label="Close"], [aria-label="close"], .x, .close, .cls');
    if (c && c.getBoundingClientRect().width) return c;
    var r = sh.getBoundingClientRect(), under = null;
    sh.style.pointerEvents = "none"; try { under = D.elementFromPoint(r.left + r.width / 2, Math.max(2, r.top - 12)); } finally { sh.style.pointerEvents = ""; }
    if (under && under !== D.body && under !== D.documentElement) { var cs = getComputedStyle(under); if ((cs.position === "absolute" || cs.position === "fixed") && under.getBoundingClientRect().height >= innerHeight - 4) return under; }
    return null;
  }
  var S = null, eat = false;
  function setTop(sh, top, anim) {
    var p = sh.offsetParent || D.body, pr = p.getBoundingClientRect();
    sh.style.transition = anim ? "top .42s cubic-bezier(.32,.72,0,1), height .42s cubic-bezier(.32,.72,0,1), transform .42s cubic-bezier(.32,.72,0,1)" : "none";
    sh.style.top = (top - pr.top - (p.clientTop || 0) + (p === D.body ? 0 : p.scrollTop || 0)) + "px"; sh.style.height = ((sh.__fzBot || innerHeight) - top) + "px"; sh.style.maxHeight = "none"; sh.style.bottom = "auto"; sh.style.boxSizing = "border-box";
  }
  D.addEventListener("pointerdown", function (e) {
    if (e.button) return; var sh = sheetAt(e.target, e.clientY); if (!sh) return;
    if (!sh.__fzLow) { sh.__fzLow = sh.getBoundingClientRect().top; sh.__fzBot = sh.getBoundingClientRect().bottom; }
    S = { sh: sh, y: e.clientY, t0: sh.getBoundingClientRect().top, on: false, id: e.pointerId };
    if (e.pointerType === "mouse" && !e.target.closest("input, textarea, button, a, [role=button], [data-close]")) e.preventDefault();   // no text selection while dragging
  }, true);
  addEventListener("pointermove", function (e) {
    if (!S) return; var dy = e.clientY - S.y;
    if (!S.on) { if (Math.abs(dy) < 6) return; S.on = true; S.sh.__fzTr = S.sh.__fzTr == null ? S.sh.style.transform : S.sh.__fzTr; }
    e.preventDefault();
    var low = S.sh.__fzLow, top = S.t0 + dy;
    if (top < HIGH) top = HIGH - Math.sqrt(HIGH - top);
    if (top <= low) { setTop(S.sh, top, false); S.sh.style.transform = "none"; }
    else { setTop(S.sh, low, false); S.sh.style.transform = "translateY(" + (top - low) + "px)"; }
  }, { passive: false });
  function up(e) {
    if (!S) return; var s = S; S = null; if (!s.on) return; eat = true; setTimeout(function () { eat = false; }, 50);
    var sh = s.sh, low = sh.__fzLow, top = s.t0 + (e.clientY - s.y);
    if (top > low + 90) {
      var c = closeOf(sh);
      if (c) { sh.style.transition = "transform .3s ease"; sh.style.transform = "translateY(100%)"; setTimeout(function () { c.click(); setTimeout(function () { reset(sh); }, 450); }, 200); return; }
      top = low;
    }
    setTop(sh, top < (low + HIGH) / 2 ? HIGH : low, true); sh.style.transform = sh.__fzTr || "";
    if (sh.__fzTr === "") sh.style.removeProperty("transform");
  }
  function reset(sh) { sh.__fzLow = 0; ["top", "height", "maxHeight", "transition", "transform", "bottom", "boxSizing"].forEach(function (k) { sh.style[k] = ""; }); sh.__fzTr = null; }
  addEventListener("pointerup", up, true); addEventListener("pointercancel", up, true);
  D.addEventListener("click", function (e) { if (eat) { e.stopPropagation(); e.preventDefault(); eat = false; } }, true);
  // a drawer that closed some other way comes back at its low state next time
  setInterval(function () {
    [].forEach.call(D.querySelectorAll("[style*='max-height: none']"), function (sh) {
      var r = sh.getBoundingClientRect(), cs = getComputedStyle(sh);
      if (cs.display === "none" || cs.visibility === "hidden" || r.top >= innerHeight - 2 || r.height === 0) { reset(sh); }
    });
  }, 500);
  // the screens inside this one get it too
  setInterval(function () {
    [].forEach.call(D.querySelectorAll("iframe"), function (f) { try { var w = f.contentWindow, d = w.document; if (w.__fzDragOn || !d.head) return; var sc = d.createElement("script"); sc.textContent = window.__fzDragSrc; d.head.appendChild(sc); } catch (err) {} });
  }, 1000);
})();
