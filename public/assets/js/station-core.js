/* ==========================================================================
   Op tijd! — shared core: helpers, Dutch numbers, announcement pieces and audio.
   Announcements are built from separately recorded pieces (audio/<folder>/<slug>.nl.mp3),
   like real announcements, after an ORIGINAL synthesized chime (no NS/Schiphol/GVB sounds).
   Missing pieces: the text is shown instead. Playback = one generated WAV through an <audio>
   element (works with the iPhone silent switch; unlocked inside the first tap). Nothing is saved.
   Used by station-trein.js, station-schiphol.js, station-bus.js, station-rit.js and station.js.
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".station");
  if (!root) return;
  const DATA = JSON.parse(root.dataset.station);
  const HAVE = JSON.parse(root.dataset.have);          // { folder: [slug, …] }
  const LETTERS = JSON.parse(root.dataset.letters);    // { a: "aa", b: "bee", … }
  const NS = "http://www.w3.org/2000/svg";

  // File name for a slug: Windows can't check out nul.nl.mp3 etc. Keep in sync with audio_name() in layout.php.
  const AUDIO_RESERVED = { nul: "0" };
  const fileName = (s) => (/^(con|prn|aux|nul|com[1-9]|lpt[1-9])$/.test(s) ? AUDIO_RESERVED[s] || s + "_" : s);
  const U = {
    slug: (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, ""),
    pick: (a) => a[Math.floor(Math.random() * a.length)],
    shuffle: (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; },
    rnd: (a, b) => a + Math.floor(Math.random() * (b - a + 1)),
    make: (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; },
    svgEl: (tag, attrs = {}, parent) => { const e = document.createElementNS(NS, tag); for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v); if (parent) parent.append(e); return e; },
    svgText: (parent, x, y, text, cls, attrs = {}) => { const t = U.svgEl("text", { x, y, class: cls, ...attrs }, parent); t.textContent = text; return t; },
    ICON: (n, cls = "icon") => `<svg class="${cls}" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${n}"/></svg>`,
    hhmm: (sec) => { const m = Math.floor(sec / 60); return `${String(Math.floor(m / 60) % 24).padStart(2, "0")}:${String(m % 60).padStart(2, "0")}`; },
    // Clock time with minutes ≥ 10 (so a time is said as two clear numbers: "veertien twaalf").
    niceTime: (sec) => { let m = Math.floor(sec / 60); while (m % 60 < 10) m++; return m * 60; },
  };

  /* ---------------- Dutch numbers ---------------- */
  const UNITS = ["", "een", "twee", "drie", "vier", "vijf", "zes", "zeven", "acht", "negen"];
  const TEENS = ["tien", "elf", "twaalf", "dertien", "veertien", "vijftien", "zestien", "zeventien", "achttien", "negentien"];
  const TENS = ["", "", "twintig", "dertig", "veertig", "vijftig", "zestig", "zeventig", "tachtig", "negentig"];
  function dutchNumber(n) {   // keep in sync with dutch_number() in layout.php
    if (n < 10) return UNITS[n] || "nul";
    if (n < 20) return TEENS[n - 10];
    const u = n % 10, t = Math.floor(n / 10);
    if (!u) return TENS[t];
    return UNITS[u] + (UNITS[u].endsWith("e") ? "ën" : "en") + TENS[t];
  }

  /* ---------------- announcement pieces ----------------
     piece = { nl (spoken text = audio name), folder, show (subtitle text, "" = none), en (meaning), comma (pause after), tight (no gap before) } */
  const A = {
    p: (def, folder, comma = false) => ({ nl: def.nl, folder: def.folder || folder, show: def.nl, en: def.en, comma }),
    word: (nl, en, folder, comma = false, show = nl) => ({ nl, folder, show, en, comma }),
    num: (n, comma = false) => ({ nl: dutchNumber(n), folder: "station", show: String(n), en: String(n), comma }),
    // A letter said by its Dutch name (recorded in letters/): "D" → "dee".
    letter: (ch, { show = ch, en = ch, tight = false, comma = false } = {}) => ({ nl: LETTERS[ch.toLowerCase()], folder: "letters", show, en, tight, comma }),
    // "14.12" → veertien · twaalf
    time: (sec, comma = true) => {
      const m = Math.floor(sec / 60), h = Math.floor(m / 60) % 24, mm = m % 60;
      return [{ ...A.num(h), show: `${h}.${String(mm).padStart(2, "0")}`, en: String(h) }, { ...A.num(mm, comma), show: "", en: `:${String(mm).padStart(2, "0")}` }];
    },
    // Subtitle text: pieces without visible text pass their comma to the piece before.
    text: (ps) => {
      let out = "";
      ps.forEach((p, i) => {
        if (p.show === "") { if (p.comma) out += ","; return; }
        out += (i && !p.tight ? " " : "") + p.show + (p.comma ? "," : "");
      });
      return out.trim().replace(/,+/g, ",").replace(/:,/g, ":").replace(/([^.!?:])$/, "$1.");
    },
    en: (ps) => ps.filter((p) => p.en).map((p) => p.en).join(" ").replace(/(\d+) :(\d\d)/g, "$1:$2"),
  };

  /* ---------------- audio ---------------- */
  let ctx = null;
  const actx = () => (ctx = ctx || new (window.AudioContext || window.webkitAudioContext)());
  const player = new Audio(); player.preload = "auto";
  let lastUrl = null, unlocked = false;
  const SR = 44100;
  function wav(samples, sr) {
    const buf = new ArrayBuffer(44 + samples.length * 2), v = new DataView(buf);
    const w = (o, s) => [...s].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
    w(0, "RIFF"); v.setUint32(4, 36 + samples.length * 2, true); w(8, "WAVE"); w(12, "fmt ");
    v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, sr, true);
    v.setUint32(28, sr * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); w(36, "data"); v.setUint32(40, samples.length * 2, true);
    for (let i = 0; i < samples.length; i++) v.setInt16(44 + i * 2, Math.max(-1, Math.min(1, samples[i])) * 0x7fff, true);
    return new Blob([buf], { type: "audio/wav" });
  }
  function unlock() {
    if (unlocked) return; unlocked = true;
    try { player.src = URL.createObjectURL(wav(new Float32Array(800), 8000)); player.play().catch(() => {}); } catch {}
    try { actx().resume(); } catch {}
  }
  // Original chimes (our own soft bells — not copies of any real station, airport or metro sound).
  const CHIMES = {
    train: [[659.25, 0], [880, 0.42]],
    airport: [[523.25, 0], [659.25, 0.28], [783.99, 0.56]],
    metro: [[987.77, 0], [783.99, 0.22]],
  };
  const chimeCache = {};
  function chime(kind = "train") {
    if (chimeCache[kind]) return chimeCache[kind];
    const notes = CHIMES[kind] || CHIMES.train, len = Math.round(SR * (notes[notes.length - 1][1] + 0.95)), out = new Float32Array(len);
    const decay = kind === "metro" ? 5 : 3.2;
    for (const [f, start] of notes) {
      const s0 = Math.round(start * SR);
      for (let i = 0; s0 + i < len; i++) {
        const t = i / SR, env = Math.min(1, t / 0.01) * Math.exp(-t * decay);
        out[s0 + i] += env * (0.32 * Math.sin(2 * Math.PI * f * t) + 0.1 * Math.sin(2 * Math.PI * f * 2 * t) + 0.04 * Math.sin(2 * Math.PI * f * 3 * t));
      }
    }
    return (chimeCache[kind] = out);
  }
  const clips = new Map();
  const has = (folder, s) => (HAVE[folder] || []).includes(s);
  const decode = (ab) => new Promise((res, rej) => { const p = actx().decodeAudioData(ab, res, rej); if (p && p.then) p.then(res, rej); });
  function resample(data, from, to) {
    if (from === to) return data;
    const n = Math.round(data.length * to / from), out = new Float32Array(n);
    for (let i = 0; i < n; i++) { const x = i * from / to, j = Math.floor(x), f = x - j; out[i] = (data[j] || 0) * (1 - f) + (data[j + 1] || 0) * f; }
    return out;
  }
  function loadClip(folder, text) {
    const s = U.slug(text || "");
    if (!s || !has(folder, s)) return Promise.resolve(null);
    const key = folder + "/" + s;
    if (clips.has(key)) return clips.get(key);
    const pr = fetch(`/audio/${folder}/${fileName(s)}.nl.mp3`).then((r) => (r.ok ? r.arrayBuffer() : Promise.reject()))
      .then(decode).then((b) => resample(b.getChannelData(0), b.sampleRate, SR)).catch(() => null);
    clips.set(key, pr);
    return pr;
  }
  const preload = (ps) => (ps || []).forEach((p) => p.nl && loadClip(p.folder, p.nl));
  // Build one WAV: chime + every piece with short gaps. Resolves { complete, url }.
  async function render(ps, kind) {
    const parts = await Promise.all(ps.map((p) => (p.nl ? loadClip(p.folder, p.nl) : Promise.resolve("skip"))));
    const complete = parts.every((x) => x !== null);
    if (!complete) return { complete, url: null };
    const chunks = kind ? [chime(kind), new Float32Array(Math.round(SR * 0.3))] : [];
    ps.forEach((p, i) => {
      if (parts[i] === "skip") return;
      const next = ps[i + 1];
      chunks.push(parts[i], new Float32Array(Math.round(SR * (p.comma ? 0.28 : next && next.tight ? 0.02 : 0.06))));
    });
    const total = chunks.reduce((n, c) => n + c.length, 0), out = new Float32Array(total);
    let o = 0; for (const c of chunks) { out.set(c, o); o += c.length; }
    return { complete, url: URL.createObjectURL(wav(out, SR)) };
  }
  function play(url, onended) {
    if (lastUrl && lastUrl !== url) URL.revokeObjectURL(lastUrl);
    lastUrl = url; player.src = url; player.playbackRate = 1;
    player.onended = onended || null;
    player.play().catch(() => onended && setTimeout(onended, 300));
  }
  function playChime(kind, onended) { play(URL.createObjectURL(wav(chime(kind), SR)), onended); }
  function stopAudio() { player.onended = null; player.pause(); }

  window.OpTijd = { root, DATA, U, A, dutchNumber, audio: { unlock, render, play, playChime, preload, stop: stopAudio }, scenes: {} };
})();
