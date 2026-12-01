/* Trivia sounds, made in the browser with Web Audio (no audio files).
   Soft, short, quiet by design. Several variants per sound to compare:
   TriviaSound.play(name[, arg]) — tap1, correct2c, trink1..4, wrong, coinB3/H1..H4 (arg = coin index), coinsB3/H1..H4 (arg = count), win. */
(() => {
  let ctx = null, master = null, volume = 0.7;
  const audio = (wake = true) => {
    if (!ctx) {
      ctx = new (window.AudioContext || window.webkitAudioContext)();
      master = ctx.createGain(); master.gain.value = volume;
      const lp = ctx.createBiquadFilter(); lp.type = "lowpass"; lp.frequency.value = 9000;   // keeps it soft
      master.connect(lp); lp.connect(ctx.destination);
    }
    if (wake && ctx.state === "suspended") ctx.resume();
    return ctx;
  };

  // one tone: frequency (optionally gliding to f2), soft attack, exponential fade
  const tone = (f, t0, dur, { type = "sine", vol = 0.08, attack = 0.004, f2 = null, out = null } = {}) => {
    const c = audio(), o = c.createOscillator(), g = c.createGain(), t = c.currentTime + t0;
    o.type = type; o.frequency.setValueAtTime(f, t);
    if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + dur * 0.8);
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(vol, t + attack);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g); g.connect(out || master); o.start(t); o.stop(t + dur + 0.05);
  };
  // a short filtered noise burst (the "tick" of something hitting)
  let noiseBuf = null;
  const noise = (t0, dur, { freq = 3000, q = 1, vol = 0.05, type = "bandpass" } = {}) => {
    const c = audio();
    if (!noiseBuf) { noiseBuf = c.createBuffer(1, c.sampleRate * 0.5, c.sampleRate); const d = noiseBuf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; }
    const s = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain(), t = c.currentTime + t0;
    s.buffer = noiseBuf; f.type = type; f.frequency.value = freq; f.Q.value = q;
    g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    s.connect(f); f.connect(g); g.connect(master); s.start(t); s.stop(t + dur + 0.02);
  };
  const bell = (f, t0, dur, vol) => { tone(f, t0, dur, { vol, attack: 0.003 }); tone(f * 2, t0, dur * 0.6, { vol: vol * 0.25, attack: 0.002 }); };
  // marimba-like: quick decay, a faint 4th harmonic
  const mallet = (f, t0, dur, vol) => { tone(f, t0, dur, { vol, attack: 0.002 }); tone(f * 4, t0, dur * 0.25, { vol: vol * 0.12, attack: 0.001 }); };
  const semis = (f, n) => f * Math.pow(2, n / 12);
  // an airy noise sweep, like the gloss passing over the button
  const sweep = (t0, dur, { from = 1800, to = 9000, q = 4, vol = 0.03 } = {}) => {
    const c = audio(); if (!noiseBuf) noise(0, 0.001, { vol: 0.00001 });
    const t = c.currentTime + t0, src = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain();
    src.buffer = noiseBuf; f.type = "bandpass"; f.Q.value = q;
    f.frequency.setValueAtTime(from, t); f.frequency.exponentialRampToValueAtTime(to, t + dur * 0.9);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + dur * 0.22); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    src.connect(f); f.connect(g); g.connect(master); src.start(t); src.stop(t + dur + 0.05);
  };
  const twinkles = (t0, list, vol = 0.012) => list.forEach((f, i) => tone(f, t0 + i * 0.03 + Math.random() * 0.01, 0.09, { vol, attack: 0.001 }));

  // a real metal coin: inharmonic partials that die at different speeds + a tiny tick, then a smaller bounce
  const clink = (f, t0, vol) => {
    [[1, 1, 0.35], [1.48, 0.6, 0.25], [2.05, 0.45, 0.18], [2.63, 0.3, 0.12], [3.2, 0.2, 0.08]].forEach(([r, v, d]) => tone(f * r, t0, d, { vol: vol * v, attack: 0.001 }));
    noise(t0, 0.012, { freq: 7000, q: 0.8, vol: vol * 0.6, type: "highpass" });
  };

  const S = {
    // TAP — picked: 1
    tap1: () => tone(900, 0, 0.04, { vol: 0.045, attack: 0.003, f2: 650 }),

    // CORRECT — round 4: "trink" — a tiny quick roll ("tr") straight into a bright ring ("ink"); 2c kept for comparison
    correct2c: () => { sweep(0, 0.5, { q: 2, vol: 0.02 }); tone(1318.5, 0.03, 0.75, { vol: 0.045, attack: 0.004 }); tone(1323, 0.03, 0.75, { vol: 0.035, attack: 0.004 }); tone(2637, 0.03, 0.3, { vol: 0.008, attack: 0.002 }); },
    trink1: () => {   // three very fast taps rising into the ring
      [1975.5, 2349, 2637].forEach((f, k) => tone(f, k * 0.022, 0.05, { vol: 0.02, attack: 0.001 }));
      bell(2637, 0.066, 0.55, 0.05); tone(2637 * 2.76, 0.066, 0.12, { vol: 0.006, attack: 0.001 });
    },
    trink2: () => {   // grace note: a short low "t" then the ring an octave up
      tone(1318.5, 0, 0.045, { vol: 0.035, attack: 0.001 });
      bell(2637, 0.04, 0.6, 0.05);
    },
    trink3: () => {   // a small bicycle-bell "trrink": the ring trembles for a moment, then settles
      const c = audio(), t = c.currentTime, o = c.createOscillator(), o2 = c.createOscillator(), g = c.createGain(), lfo = c.createOscillator(), lg = c.createGain();
      o.frequency.value = 2349; o2.frequency.value = 2349 * 2.41; lfo.frequency.value = 28; lg.gain.value = 0.5;
      const og2 = c.createGain(); og2.gain.value = 0.25;
      g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.05, t + 0.003); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.6);
      const trem = c.createGain(); trem.gain.setValueAtTime(1, t);
      lfo.connect(lg); lg.connect(trem.gain); lg.gain.setValueAtTime(0.5, t); lg.gain.exponentialRampToValueAtTime(0.001, t + 0.18);
      o.connect(trem); o2.connect(og2); og2.connect(trem); trem.connect(g); g.connect(master);
      [o, o2, lfo].forEach(x => { x.start(t); x.stop(t + 0.65); });
    },
    trink4: () => {   // the round-2 shimmer, but with the "tr" roll instead of the long sweep
      sweep(0, 0.16, { from: 3000, to: 9000, vol: 0.022 });
      [2093, 2349].forEach((f, k) => tone(f, k * 0.025, 0.05, { vol: 0.018, attack: 0.001 }));
      bell(2793.8, 0.05, 0.5, 0.045);
    },

    // WRONG — picked, kept as is
    wrong: () => { tone(220, 0, 0.24, { vol: 0.132, attack: 0.012, f2: 185 }); tone(110, 0, 0.2, { vol: 0.06, attack: 0.012 }); },   // +20 % (2026-11-30)

    // COINS — round 4: B3 "ti-ting" (two quick notes up) made deeper and heavier; B3 kept for comparison; i = which coin
    coinB3: (i = 0) => { const f = semis(4186, i); tone(f, 0, 0.16, { vol: 0.026, attack: 0.001 }); tone(f * 1.26, 0.06, 0.38, { vol: 0.026, attack: 0.001, f2: f * 1.25 }); },
    coinH1: (i = 0) => { const f = semis(2093, i); tone(f, 0, 0.18, { vol: 0.03, attack: 0.001 }); tone(f * 1.26, 0.06, 0.5, { vol: 0.03, attack: 0.001 }); tone(f * 2.52, 0.06, 0.18, { vol: 0.008, attack: 0.001 }); },   // an octave lower (C7)
    coinH2: (i = 0) => { const f = semis(1568, i); tone(f, 0, 0.2, { vol: 0.035, attack: 0.001 }); tone(f * 1.26, 0.065, 0.6, { vol: 0.035, attack: 0.001 }); tone(f * 2.76, 0.065, 0.2, { vol: 0.01, attack: 0.001 }); tone(f * 0.5, 0.065, 0.25, { vol: 0.012, attack: 0.002 }); },   // G6 with a body tone underneath
    coinH3: (i = 0) => { const f = semis(1318.5, i); tone(150, 0, 0.06, { vol: 0.05, attack: 0.002, f2: 90 }); tone(f, 0, 0.2, { vol: 0.032, attack: 0.001 }); tone(f * 1.26, 0.065, 0.7, { vol: 0.034, attack: 0.001 }); tone(f * 2.76, 0.065, 0.25, { vol: 0.012, attack: 0.001 }); tone(f * 4.1, 0.065, 0.1, { vol: 0.005, attack: 0.001 }); },  // E6, a soft thud of weight + metal overtones
    coinH4: (i = 0) => { const f = semis(1760, i); noise(0, 0.01, { freq: 5000, q: 0.8, vol: 0.025, type: "highpass" }); tone(f, 0, 0.2, { vol: 0.032, attack: 0.001 }); tone(f * 1.26, 0.06, 0.8, { vol: 0.03, attack: 0.001 }); tone(f * 1.26 + 4, 0.06, 0.8, { vol: 0.022, attack: 0.001 }); },  // A6, a tick and a longer, shimmering ring

    win: () => [1046.5, 1318.5, 1568, 2093].forEach((f, i) => bell(f, i * 0.09, 0.6, 0.05)),
  };
  // n coins landing one after another (the game lands them 170 ms apart)
  ["B3", "H1", "H2", "H3", "H4"].forEach(k => { S["coins" + k] = (n = 3) => { for (let i = 0; i < n; i++) setTimeout(() => S["coin" + k](i), i * 170); }; });

  // sound files (the user's picks): decoded once, played at their own loudness x the volume slider
  const files = {}, fileGain = { g: null };
  const load = url => {
    const c = audio(false);
    if (!files[url]) files[url] = fetch(url).then(r => r.arrayBuffer()).then(a => new Promise((ok, no) => c.decodeAudioData(a, ok, no))).then(buf => (files[url] = buf)).catch(() => (files[url] = null));
    return Promise.resolve(files[url]);
  };
  // play a file; gain scales its own loudness (0.5 = half as loud)
  const playFile = (url, gain = 1) => {
    const c = audio();
    if (!fileGain.g) { fileGain.g = c.createGain(); fileGain.g.gain.value = volume; fileGain.g.connect(c.destination); }
    const go = buf => { if (!(buf instanceof AudioBuffer)) return null; const src = c.createBufferSource(), g = c.createGain(); g.gain.value = gain; src.buffer = buf; src.connect(g); g.connect(fileGain.g); src.start(); return src; };
    if (files[url] instanceof AudioBuffer) return go(files[url]);   // returns the playing source (so it can be stopped)
    load(url).then(go);
  };

  let muted = false;
  window.TriviaSound = {
    play: (name, arg) => !muted && S[name] && S[name](arg),
    file: (url, gain) => muted ? null : playFile(url, gain),
    setMuted: m => { muted = !!m; },
    isMuted: () => muted,
    preload: urls => urls.forEach(load),
    setVolume: v => { volume = v; if (master) master.gain.value = v; if (fileGain.g) fileGain.g.gain.value = v; },
    unlock: () => audio(),
  };
})();
