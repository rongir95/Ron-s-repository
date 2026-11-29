// FanZone Motion Core
// Modules say WHAT moves (data-motion roles); this engine decides HOW, from the active style.
// Owner: motion owner. Do not edit outside a motion release.

const ATTR = {
  role: "data-motion",
  variant: "data-motion-variant",
  part: "data-motion-part",
  params: "data-motion-params",
  state: "data-state",
  value: "data-value",
  slot: "data-slot",
  todo: "data-motion-todo",
};

const TRANSFORM_KEYS = ["x", "y", "scale", "scaleX", "scaleY", "rotate"];

const state = {
  root: null,
  styles: {},
  roles: {},
  version: "0.0.0",
  style: "legacy",
  overrides: {},
  reducedMotion: "system",
  speed: 1,
  debug: false,
  observer: null,
  behaviors: {},
  running: new WeakMap(), // element -> Animation[]
  lastValue: new WeakMap(),
  drafts: {},          // styleName -> edited copy (the motion owner's draft)
  compareRelease: false, // true while holding "compare": play the released style
};

// ---------- small helpers ----------

const isEl = (n) => n && n.nodeType === 1;
const roleOf = (el) => el.getAttribute(ATTR.role);
const categoryOf = (role) => (role || "").split(".")[0];
const deepGet = (obj, path) =>
  path.split(".").reduce((o, k) => (o && k in o ? o[k] : undefined), obj);

function params(el) {
  const raw = el.getAttribute(ATTR.params);
  if (!raw) return {};
  try { return JSON.parse(raw); } catch { return {}; }
}

function prefersReduced() {
  if (state.reducedMotion === "on") return true;
  if (state.reducedMotion === "off") return false;
  return typeof matchMedia === "function" && matchMedia("(prefers-reduced-motion: reduce)").matches;
}

function activeStyleFor(el) {
  const slotEl = el.closest(`[${ATTR.slot}]`);
  const slot = slotEl && slotEl.getAttribute(ATTR.slot);
  const name = (slot && state.overrides[slot]) || state.style;
  const released = state.styles[name] || state.styles.legacy || {};
  const style = !state.compareRelease && state.drafts[name] ? state.drafts[name] : released;
  return { name, style };
}

// ---------- values: tokens or one-offs ----------

// Returns { value, source: "token"|"one-off"|"default", token? }
function resolveValue(style, raw, kind) {
  if (raw === undefined || raw === null) return { value: undefined, source: "default" };
  if (typeof raw === "number") return { value: raw, source: "one-off" };
  if (typeof raw === "string") {
    const tokens = style.tokens || {};
    const hit = deepGet(tokens, raw) ?? (kind && deepGet(tokens, `${kind}.${raw}`));
    if (hit !== undefined) {
      return { value: typeof hit === "object" && !Array.isArray(hit) ? hit : hit, source: "token", token: raw };
    }
    return { value: raw, source: "one-off" }; // e.g. "-100%", a raw cubic-bezier
  }
  return { value: raw, source: "one-off" };
}

function springToLinear({ stiffness = 200, damping = 20, mass = 1 }) {
  // Samples a damped spring into a CSS linear() easing.
  const pts = [];
  let x = 0, v = 0;
  const dt = 1 / 120;
  let t = 0;
  for (let i = 0; i < 240; i++) {
    const a = (-stiffness * (x - 1) - damping * v) / mass;
    v += a * dt; x += v * dt; t += dt;
    pts.push(x);
    if (i > 30 && Math.abs(x - 1) < 0.001 && Math.abs(v) < 0.001) break;
  }
  const step = Math.max(1, Math.floor(pts.length / 40));
  const out = pts.filter((_, i) => i % step === 0).map((p) => p.toFixed(3));
  out.push("1");
  return { easing: `linear(0, ${out.join(", ")})`, duration: Math.round(t * 1000) };
}

// ---------- resolving a phase through the fallback chain ----------

// phase: "enter" | "exit" | "press" | "release" | "value" | "loop" | "state:<name>"
// Returns { spec, level, styleName }  level: "variant"|"role"|"category"|"inherited-cut"
function resolvePhase(el, phase) {
  const role = roleOf(el);
  const variant = el.getAttribute(ATTR.variant);
  const { name, style } = activeStyleFor(el);
  const reduced = prefersReduced();

  const stateKey = (block) => {
    const s = phase.slice(6);
    return block && block.state ? (block.state[s] ? s : block.state.default ? "default" : null) : null;
  };
  const pick = (block) => {
    if (!block) return undefined;
    if (phase.startsWith("state:")) {
      const k = stateKey(block);
      return k ? block.state[k] : undefined;
    }
    return block[phase];
  };
  const tail = (block) => (phase.startsWith("state:") ? ["state", stateKey(block)] : [phase]);

  if (reduced && style.reducedMotion) {
    const rm = style.reducedMotion;
    const r = pick(rm.roles && rm.roles[role]) || pick(rm.categories && rm.categories[categoryOf(role)]) || pick(rm) || rm.default;
    if (r) return { spec: r, level: "reduced", styleName: name };
  }

  const roleDef = style.roles && style.roles[role];
  const varDef = roleDef && variant && roleDef.variants && roleDef.variants[variant];
  let spec = pick(varDef);
  if (spec) return { spec, level: "variant", styleName: name, path: ["roles", role, "variants", variant, ...tail(varDef)] };
  spec = pick(roleDef);
  if (spec) return { spec, level: "role", styleName: name, path: ["roles", role, ...tail(roleDef)] };
  const catDef = style.categories && style.categories[categoryOf(role)];
  spec = pick(catDef);
  if (spec) return { spec, level: "category", styleName: name, path: ["categories", categoryOf(role), ...tail(catDef)] };
  return { spec: { type: "cut" }, level: "inherited-cut", styleName: name, path: null };
}

// ---------- building keyframes ----------

function transformOf(style, obj) {
  if (!obj) return undefined;
  const parts = [];
  for (const k of TRANSFORM_KEYS) {
    if (obj[k] === undefined) continue;
    let v = resolveValue(style, obj[k], "distance").value;
    if (typeof v === "number" && (k === "x" || k === "y")) v = `${v}px`;
    if (k === "x") parts.push(`translateX(${v})`);
    if (k === "y") parts.push(`translateY(${v})`);
    if (k === "scale" || k === "scaleX" || k === "scaleY") parts.push(`${k}(${v})`);
    if (k === "rotate") parts.push(`rotate(${typeof v === "number" ? v + "deg" : v})`);
  }
  return parts.length ? parts.join(" ") : undefined;
}

function frameOf(style, obj) {
  if (!obj) return {};
  const f = {};
  const tr = transformOf(style, obj);
  if (tr) f.transform = tr;
  for (const [k, raw] of Object.entries(obj)) {
    if (TRANSFORM_KEYS.includes(k)) continue;
    f[k] = resolveValue(style, raw).value;
  }
  return f;
}

function keyframesFor(style, spec, phase) {
  if (Array.isArray(spec.keyframes)) {
    return spec.keyframes.map((k) => {
      const { offset, easing, ...rest } = k;
      const f = frameOf(style, rest);
      if (offset !== undefined) f.offset = offset;
      if (easing) f.easing = resolveValue(style, easing, "easing").value;
      return f;
    });
  }
  const rest = { transform: "none", opacity: 1 };
  const isOut = phase === "exit";
  const from = spec.from ? { ...rest, ...frameOf(style, spec.from) } : null;
  const to = spec.to ? { ...rest, ...frameOf(style, spec.to) } : null;
  if (isOut) return [from || {}, to || { opacity: 0 }];
  return [from || {}, to || rest];
}

function timingFor(style, spec, extraDelay = 0, reverse = false) {
  let duration = resolveValue(style, spec.duration ?? "duration.base", "duration").value;
  let easing = resolveValue(style, spec.easing ?? "easing.standard", "easing").value;
  if (spec.spring) {
    const s = resolveValue(style, spec.spring, "spring").value;
    const lin = springToLinear(typeof s === "object" ? s : {});
    easing = lin.easing;
    if (spec.duration === undefined) duration = lin.duration;
  }
  const delay = (resolveValue(style, spec.delay ?? 0, "delay").value || 0) + extraDelay;
  return {
    duration: (Number(duration) || 0) / state.speed,
    delay: delay / state.speed,
    easing: typeof easing === "string" ? easing : "ease",
    iterations: spec.iterations === "infinite" ? Infinity : spec.iterations || 1,
    direction: reverse ? "reverse" : spec.direction || "normal",
    fill: "both",
  };
}

// ---------- playing ----------

function cancelRunning(el) {
  const list = state.running.get(el);
  if (list) list.forEach((a) => { try { a.cancel(); } catch {} });
  state.running.delete(el);
}

function track(el, anim, keep = false) {
  const list = state.running.get(el) || [];
  list.push(anim);
  state.running.set(el, list);
  anim.finished.then(() => {
    const l = state.running.get(el) || [];
    state.running.set(el, l.filter((a) => a !== anim));
    if (!keep && anim.effect && anim.effect.getTiming().iterations !== Infinity) {
      try { anim.commitStyles(); anim.cancel(); } catch {}
    }
  }).catch(() => {});
  return anim;
}

function playSpec(el, spec, phase, style, extraDelay = 0, reverse = false) {
  const type = spec.type || "animate";
  if (type === "cut") {
    const hold = (resolveValue(style, spec.hold ?? spec.delay ?? 0, "delay").value || 0) / state.speed;
    if (!hold) return Promise.resolve();
    if (phase === "enter") {
      el.style.visibility = "hidden";
      return new Promise((r) => setTimeout(() => { el.style.visibility = ""; r(); }, hold));
    }
    return new Promise((r) => setTimeout(r, hold));
  }
  if (type === "behavior") {
    const fn = state.behaviors[spec.name];
    if (!fn) { console.warn(`[motion] unknown behavior "${spec.name}"`); return Promise.resolve(); }
    const resolved = {};
    for (const [k, v] of Object.entries(spec.params || {})) resolved[k] = resolveValue(style, v).value;
    return Promise.resolve(fn(el, { ...resolved, ...params(el) }, { phase, style, speed: state.speed, layer: fxLayer() }));
  }
  if (typeof el.animate !== "function") return Promise.resolve();
  const anim = track(el, el.animate(keyframesFor(style, spec, phase), timingFor(style, spec, extraDelay, reverse)), reverse);
  return anim.finished.catch(() => {});
}

function playParts(el, spec, phase, style, baseDelay = 0, reverse = false) {
  if (!spec.parts) return [];
  const out = [];
  for (const [name, partSpec] of Object.entries(spec.parts)) {
    const nodes = el.querySelectorAll(`[${ATTR.part}="${name}"]`);
    const stagger = resolveValue(style, partSpec.stagger ?? 0, "stagger").value || 0;
    nodes.forEach((node, i) => {
      out.push(playSpec(node, partSpec, phase, style, reverse ? 0 : baseDelay + i * stagger, reverse));
    });
  }
  return out;
}

function run(el, phase, opts = {}) {
  if (!isEl(el) || !roleOf(el)) return Promise.resolve();
  const { spec, level } = resolvePhase(el, phase);
  const { style } = activeStyleFor(el);
  if (phase !== "loop") cancelRunning(el);
  const extra = opts.delay || 0;
  const rev = !!opts.reverse;
  if (rev) el.querySelectorAll(`[${ATTR.part}]`).forEach(cancelRunning);
  const p = [playSpec(el, spec, phase, style, rev ? 0 : extra, rev), ...playParts(el, spec, phase, style, rev ? 0 : extra, rev)];
  if (state.debug) el.setAttribute("data-motion-resolved", `${phase}:${level}`);
  return Promise.all(p);
}

// ---------- built-in behaviors ----------

function fxLayer() {
  let layer = state.root && state.root.querySelector(":scope > [data-motion-fx-layer]");
  if (!layer && state.root) {
    layer = document.createElement("div");
    layer.setAttribute("data-motion-fx-layer", "");
    layer.style.cssText = "position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:9999";
    if (getComputedStyle(state.root).position === "static") state.root.style.position = "relative";
    state.root.appendChild(layer);
  }
  return layer;
}

state.behaviors.count = (el, p, ctx) => {
  const to = Number(el.getAttribute(ATTR.value)) || 0;
  const from = state.lastValue.has(el) ? state.lastValue.get(el) : to;
  state.lastValue.set(el, to);
  const dur = (Number(p.duration) || 400) / ctx.speed;
  const fmt = (n) => Math.round(n).toLocaleString();
  return new Promise((resolve) => {
    const start = performance.now();
    const tick = (now) => {
      const k = Math.min(1, (now - start) / dur);
      el.textContent = fmt(from + (to - from) * (1 - Math.pow(1 - k, 3)));
      if (k < 1) requestAnimationFrame(tick); else resolve();
    };
    requestAnimationFrame(tick);
  });
};

// ---------- wiring: enter, state, value, press, loop ----------

function hasPhase(el, phase) {
  return resolvePhase(el, phase).level !== "inherited-cut";
}

function attachPress(el) {
  if (el.__motionPress) return;
  el.__motionPress = true;
  el.addEventListener("pointerdown", () => { if (hasPhase(el, "press")) run(el, "press"); });
  const up = () => { if (hasPhase(el, "release")) run(el, "release"); };
  el.addEventListener("pointerup", up);
  el.addEventListener("pointerleave", up);
}

function prepare(el, { entering }) {
  attachPress(el);
  if (el.hasAttribute(ATTR.value)) state.lastValue.set(el, Number(el.getAttribute(ATTR.value)) || 0);
  if (hasPhase(el, "loop")) run(el, "loop");
  if (entering) run(el, "enter");
}

function scan(node, entering) {
  if (!isEl(node)) return;
  if (node.hasAttribute(ATTR.role)) prepare(node, { entering });
  node.querySelectorAll(`[${ATTR.role}]`).forEach((el) => prepare(el, { entering }));
}

function onMutations(muts) {
  for (const m of muts) {
    if (m.type === "childList") {
      m.addedNodes.forEach((n) => {
        if (isEl(n) && n.hasAttribute("data-motion-fx-layer")) return;
        scan(n, true);
      });
    } else if (m.type === "attributes") {
      const el = m.target;
      if (!roleOf(el)) continue;
      if (m.attributeName === ATTR.state) {
        const s = el.getAttribute(ATTR.state);
        if (s !== m.oldValue) run(el, `state:${s}`);
      } else if (m.attributeName === ATTR.value) {
        if (el.getAttribute(ATTR.value) !== m.oldValue) run(el, "value");
      } else if (m.attributeName === ATTR.role) {
        prepare(el, { entering: false });
      }
    }
  }
}

// ---------- audit ----------

function audit(root = state.root) {
  const report = {
    version: state.version,
    style: state.style,
    untagged: [],
    unknownRoles: [],
    inheritedCuts: [],
    authoredCuts: [],
    oneOffs: [],
    customBehaviors: [],
    unverified: [],
    strayMotion: [],
    todos: [],
  };
  if (!root) return report;
  const interactive = "button, a[href], input, select, textarea, [role=button], [onclick]";
  const describe = (el) => {
    const r = roleOf(el);
    const label = (el.getAttribute("aria-label") || el.textContent || "").trim().slice(0, 40);
    return { role: r, label, slot: el.closest(`[${ATTR.slot}]`)?.getAttribute(ATTR.slot) || null, el };
  };
  root.querySelectorAll(interactive).forEach((el) => {
    if (el.closest("[data-motion-ignore]")) return;
    if (!el.closest(`[${ATTR.role}]`)) report.untagged.push(describe(el));
  });
  root.querySelectorAll(`[${ATTR.role}]`).forEach((el) => {
    const role = roleOf(el);
    if (!state.roles[role]) report.unknownRoles.push(describe(el));
    if (el.hasAttribute(ATTR.todo)) report.todos.push({ ...describe(el), todo: el.getAttribute(ATTR.todo) });
    const def = state.roles[role] || {};
    const phases = new Set(def.phases || ["enter"]);
    const states = def.states || [];
    const list = [];
    phases.forEach((p) => { if (p === "state") states.forEach((s) => list.push(`state:${s.startsWith("<") ? "any" : s}`)); else list.push(p); });
    list.forEach((phase) => {
      const { spec, level } = resolvePhase(el, phase);
      const entry = { ...describe(el), phase, level };
      if (level === "inherited-cut") report.inheritedCuts.push(entry);
      else if ((spec.type || "animate") === "cut") report.authoredCuts.push(entry);
      if (spec.type === "behavior") report.customBehaviors.push({ ...entry, behavior: spec.name });
      if (spec._unverified) report.unverified.push({ ...entry, note: spec._unverified });
      const scanVals = (s, where) => {
        for (const k of ["duration", "delay", "easing", "stagger", "hold"]) {
          if (typeof s[k] === "number" || (typeof s[k] === "string" && s[k].includes("("))) {
            report.oneOffs.push({ ...entry, field: `${where}${k}`, value: s[k] });
          }
        }
        if (s.parts) for (const [n, ps] of Object.entries(s.parts)) scanVals(ps, `${where}${n}.`);
      };
      scanVals(spec, "");
    });
  });
  root.querySelectorAll("*").forEach((el) => {
    if (el.closest("[data-motion-fx-layer], [data-motion-ignore]")) return;
    const cs = getComputedStyle(el);
    const anim = cs.animationName && cs.animationName !== "none";
    const trans = cs.transitionDuration && cs.transitionDuration.split(",").some((d) => parseFloat(d) > 0);
    if (anim || trans) report.strayMotion.push({ el, animation: anim ? cs.animationName : null, transition: trans ? cs.transitionProperty : null });
  });
  return report;
}

// ---------- public API ----------

export const motion = {
  get version() { return state.version; },
  get style() { return state.style; },

  async init({ root, style = "legacy", overrides = {}, reducedMotion = "system", debug = false, base = "./motion/" } = {}) {
    state.root = root || document.body;
    const [styles, roles, version] = await Promise.all([
      fetch(base + "styles.json").then((r) => r.json()),
      fetch(base + "roles.json").then((r) => r.json()),
      fetch(base + "VERSION.txt").then((r) => r.text()).catch(() => "0.0.0"),
    ]);
    state.styles = styles;
    state.roles = roles.roles || {};
    state.version = version.trim();
    state.style = style;
    state.overrides = overrides || {};
    state.reducedMotion = reducedMotion;
    state.debug = debug;
    scan(state.root, false);
    state.observer = new MutationObserver(onMutations);
    state.observer.observe(state.root, {
      subtree: true, childList: true, attributes: true, attributeOldValue: true,
      attributeFilter: [ATTR.state, ATTR.value, ATTR.role],
    });
    return motion;
  },

  setStyle(name) { state.style = name; },
  setOverrides(map) { state.overrides = map || {}; },
  setReducedMotion(mode) { state.reducedMotion = mode; },
  setSpeed(x) { state.speed = Math.max(0.05, Number(x) || 1); },
  styles() { return Object.keys(state.styles); },

  play(roleOrEl, el, phase = "enter") {
    const target = isEl(roleOrEl) ? roleOrEl : el;
    if (!isEl(target)) return Promise.resolve();
    if (!isEl(roleOrEl) && roleOrEl) target.setAttribute(ATTR.role, roleOrEl);
    return run(target, phase);
  },

  replay(el, phase = "enter", opts = {}) { return run(el, phase, opts); },
  rewind(el, phase = "enter") { return run(el, phase, { reverse: true }); },

  async remove(el) {
    if (!isEl(el)) return;
    if (roleOf(el)) await run(el, "exit");
    el.remove();
  },

  registerBehavior(name, fn) { state.behaviors[name] = fn; },

  // ---- drafts (Motion Studio) ----
  release(name = state.style) { return state.styles[name]; },
  draft(name = state.style) {
    if (!state.drafts[name]) state.drafts[name] = JSON.parse(JSON.stringify(state.styles[name] || {}));
    return state.drafts[name];
  },
  hasDraft(name = state.style) { return !!state.drafts[name]; },
  setDraft(name, obj) { if (obj) state.drafts[name] = obj; else delete state.drafts[name]; },
  discardDraft(name = state.style) { delete state.drafts[name]; },
  setCompareRelease(on) { state.compareRelease = !!on; },
  resolveFor(el, phase, opts = {}) {
    const prev = state.compareRelease;
    state.compareRelease = !!opts.release;
    try { return resolvePhase(el, phase); } finally { state.compareRelease = prev; }
  },
  resolve(el, phase) { return resolvePhase(el, phase); },
  audit,
};

export default motion;
