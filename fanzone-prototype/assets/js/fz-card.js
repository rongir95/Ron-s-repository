/* One profile drawer for the whole deck.
   Tap any fan's avatar on any screen and the FanZone app's Other's Profile drawer opens over that screen:
   the same drawer, the same slide-up and scrim, the same content, wherever you are.
   The drawer is FanZone.dc.html?sheet=1 in a see-through frame over the page; it tells us when it closes.
   A page inside another page (e.g. FanZone inside the Match Programme phone) hands the tap up, so the drawer covers the whole phone. */
(function () {
  if (window.FZCARD) return; window.FZCARD = 1;
  var BASE = /\/(pred|trivia)\/[^\/]*$/.test(location.pathname) ? "../" : "";
  var SRC = BASE + "FanZone.dc.html?embed=1&start=home&sheet=1";
  var NOT = /logo|crest|flag|team|emoji|icon|badge|league|bvb|bayern|dortmund|sticker|gif|reaction|gift|trophy|medal|kit|ball|stadium|card-|poll80\/(kane|martinez|mbappe|haaland)|minigames|\.svg/i;
  var up = null;   // the page above us that also has the drawer: it shows it instead
  try { if (parent !== window) { parent.postMessage({ fz: "fzcard?" }, "*"); } } catch (x) {}

  // the drawer layer, made on first use (or once the page is idle) and kept
  var box = null, fr = null, ready = false, pend = null;
  function make() {
    if (box) return;
    var st = document.createElement("style");
    st.textContent = ".fzcard{position:fixed;inset:0;z-index:2147483000;pointer-events:none;visibility:hidden}" +
      ".fzcard.on{pointer-events:auto;visibility:visible}" +
      ".fzcard iframe{position:absolute;right:0;bottom:0;width:100%;height:100%;border:0;display:block;background:transparent;color-scheme:normal}" +
      "@media (min-width:620px){.fzcard iframe{width:400px;right:50%;transform:translateX(50%)}}";
    document.head.appendChild(st);
    box = document.createElement("div"); box.className = "fzcard"; box.setAttribute("aria-hidden", "true");
    fr = document.createElement("iframe"); fr.title = "Profile"; fr.tabIndex = -1; fr.src = SRC;
    fr.addEventListener("load", function () { setTimeout(function () { ready = true; if (pend) { send(pend); pend = null; } }, 120); });
    box.appendChild(fr); document.body.appendChild(box);
  }
  function send(m) { box.classList.add("on"); box.removeAttribute("aria-hidden"); try { fr.contentWindow.postMessage({ fz: "fancard", name: m.name, avatar: m.avatar }, "*"); } catch (x) {} }
  function open(name, avatar) {
    if (up) { try { up.postMessage({ fz: "fzcardOpen", name: name, avatar: avatar }, "*"); } catch (x) {} return; }
    make();   // shown once the drawer page is ready (no blank frame first)
    if (ready) send({ name: name, avatar: avatar }); else pend = { name: name, avatar: avatar };
  }
  addEventListener("message", function (e) {
    var d = e.data || {};
    if (d.fz === "fzcard?" && e.source && innerWidth <= 600) {   // only a phone-sized page takes its frames' taps (a stage of several phones lets each phone open its own)
     try { e.source.postMessage({ fz: "fzcard!" }, "*"); } catch (x) {} return; }
    if (d.fz === "fzcard!" && e.source === parent) { up = parent; return; }
    if (d.fz === "fzcardOpen" && d.name) { open(d.name, d.avatar || ""); return; }
    if (d.fz === "cardClosed" && fr && e.source === fr.contentWindow) { box.classList.remove("on"); box.setAttribute("aria-hidden", "true"); }
  });
  // pages inside this one hand their taps up to this drawer
  addEventListener("load", function () { if (innerWidth > 600) return; [].forEach.call(document.querySelectorAll("iframe"), function (f) { try { f.contentWindow.postMessage({ fz: "fzcard!" }, "*"); } catch (x) {} }); });
  // warm the drawer up once the page has settled, so the first tap opens at once (only a page on its own; a phone inside a stage loads it on first touch)
  addEventListener("load", function () { setTimeout(function () { if (up || parent !== window) return; if (window.requestIdleCallback) requestIdleCallback(make, { timeout: 3000 }); else setTimeout(make, 1500); }, 2500); });

  // is this a fan's face? round, avatar-sized, a photo (not a crest, a flag or an icon), not my own face by the message field
  function srcOf(el) {
    if (el.tagName === "IMG") return el.currentSrc || el.src || "";
    var b = getComputedStyle(el).backgroundImage; var m = b && b.match(/url\(["']?(.*?)["']?\)/); return m ? m[1] : "";
  }
  function round(el, w) { for (var k = 0, n = el; k < 3 && n && n.nodeType === 1; k++, n = n.parentElement) { var r = getComputedStyle(n).borderTopLeftRadius; if (/%/.test(r) ? parseFloat(r) >= 40 : parseFloat(r) >= w * .4) return true; } return false; }
  function mine(el) {
    if (el.closest("[data-me], .me, .mine, .you")) return true;
    // the face beside the message field (a short row that holds the field)
    for (var k = 0, n = el.parentElement; k < 3 && n; k++, n = n.parentElement) {
      if (n.getBoundingClientRect().height > 90) break;
      if (n.querySelector("input, textarea, [contenteditable=true]") || /(^|\n)\s*Message\s*(\n|$)/.test(n.innerText || "")) return true;
    }
    return false;
  }
  function face(t) {
    for (var k = 0, el = t; k < 4 && el && el.nodeType === 1 && el !== document.body; k++, el = el.parentElement) {
      if (el.closest(".fzcard")) return null;
      var s = srcOf(el); if (!s && el.tagName !== "IMG") { var im = el.querySelector && el.querySelector(":scope > img"); if (im) { el = im; s = srcOf(im); } }
      if (!s || /^data:image\/svg/.test(s) || NOT.test(s)) continue;
      var r = el.getBoundingClientRect(); if (r.width < 16 || r.width > 76 || Math.abs(r.width - r.height) > 4) continue;
      if (!round(el, r.width) || mine(el)) return null;
      return el;
    }
    return null;
  }
  function nameFor(el) {
    var n = el.getAttribute("data-fan") || el.getAttribute("data-name") || (el.closest("[data-fan]") || {}).getAttribute && el.closest("[data-fan]").getAttribute("data-fan");
    if (n) return n;
    for (var k = 0, p = el.parentElement; k < 4 && p; k++, p = p.parentElement) {
      var c = p.querySelectorAll(".nm, .name, .un, .user, .who, .au, .author, .uname, .fn, .n, b, strong, h4");
      for (var i = 0; i < c.length; i++) {
        if (c[i].contains(el)) continue;
        var tx = (c[i].childNodes.length && c[i].firstChild.nodeType === 3 ? c[i].firstChild.textContent : c[i].textContent || "").trim();
        if (tx.length >= 2 && tx.length <= 24 && /[A-Za-z]/.test(tx) && !/^(host|you|live|new|now|next|follow|following|join|vote|\d.*)$/i.test(tx)) return tx.replace(/\s+·.*$/, "");
      }
    }
    var a = (el.getAttribute("alt") || "").trim(); if (a && a.length <= 24 && !/avatar|profile|image|photo/i.test(a)) return a;
    return "Fan";
  }
  function tap(e) {
    if (e.button) return;
    var el = face(e.target); if (!el) return;
    e.stopPropagation(); e.preventDefault(); if (e.stopImmediatePropagation) e.stopImmediatePropagation();
    if (e.type !== "click") return;
    open(nameFor(el), srcOf(el));
  }
  // the page's own avatar handlers (old drawers, long-press menus) step aside for this one
  ["pointerdown", "mousedown", "touchstart", "click"].forEach(function (t) { addEventListener(t, function (e) { if (t !== "click" && face(e.target)) { if (!up) make(); e.stopPropagation(); if (e.stopImmediatePropagation) e.stopImmediatePropagation(); return; } if (t === "click") tap(e); }, { capture: true, passive: false }); });
  // a pointer over a face says it can be tapped
  addEventListener("pointerover", function (e) { var el = face(e.target); if (el) el.style.cursor = "pointer"; }, true);
})();
