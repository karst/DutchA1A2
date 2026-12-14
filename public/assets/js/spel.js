/* ==========================================================================
   Zinnenmixer — record words in your own voice, the game splices them into
   random (grammatical) sentences; translate them with English word tiles.
   Recordings are kept only in this browser (IndexedDB), never uploaded.
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".spel");
  if (!root) return;
  const api = window.LeerNL || { rate: () => 1, toast: () => {}, sfx: () => {}, stop: () => {} };
  const WORDS = JSON.parse(root.dataset.words);
  const TEMPLATES = JSON.parse(root.dataset.templates);
  const byId = Object.fromEntries(WORDS.map((w) => [w.id, w]));
  const slug = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
  const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];
  const shuffle = (arr) => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const ICON = (n, cls = "icon") => `<svg class="${cls}" aria-hidden="true"><use href="/assets/icons/icons.svg#${n}"/></svg>`;

  /* ---------------- storage (IndexedDB, this device only) ---------------- */
  const DB_NAME = "leernl-zinnenmixer";
  let dbp = null;
  const db = () => dbp || (dbp = new Promise((res, rej) => {
    const r = indexedDB.open(DB_NAME, 1);
    r.onupgradeneeded = () => r.result.createObjectStore("words");
    r.onsuccess = () => res(r.result);
    r.onerror = () => rej(r.error);
  }));
  const tx = async (mode, fn) => {
    const d = await db();
    return new Promise((res, rej) => {
      const t = d.transaction("words", mode);
      const out = fn(t.objectStore("words"));
      t.oncomplete = () => res(out && out.result);
      t.onerror = () => rej(t.error);
    });
  };
  const store = {
    put: (id, v) => tx("readwrite", (s) => s.put(v, id)),
    all: async () => {
      const d = await db();
      return new Promise((res) => {
        const out = {};
        const c = d.transaction("words").objectStore("words").openCursor();
        c.onsuccess = () => { const cur = c.result; if (cur) { out[cur.key] = cur.value; cur.continue(); } else res(out); };
        c.onerror = () => res(out);
      });
    },
    clear: () => tx("readwrite", (s) => s.clear()),
  };

  /* ---------------- audio ---------------- */
  let ctx = null;
  const audio = () => (ctx = ctx || new (window.AudioContext || window.webkitAudioContext)());
  let current = null;
  const stopSound = () => { if (current) { try { current.stop(); } catch {} current = null; } };

  // Trim silence at both ends and normalise loudness, so spliced words flow.
  function trim(buf) {
    const sr = buf.sampleRate;
    const ch = buf.numberOfChannels;
    const len = buf.length;
    const mono = new Float32Array(len);
    for (let c = 0; c < ch; c++) { const d = buf.getChannelData(c); for (let i = 0; i < len; i++) mono[i] += d[i] / ch; }
    const frame = Math.max(1, Math.round(sr * 0.01));
    const rms = [];
    for (let i = 0; i < len; i += frame) {
      let s = 0; const e = Math.min(len, i + frame);
      for (let j = i; j < e; j++) s += mono[j] * mono[j];
      rms.push(Math.sqrt(s / (e - i)));
    }
    const peak = Math.max(...rms, 0);
    if (peak < 0.003) return null; // silence: nothing recorded
    const thr = Math.max(0.006, peak * 0.12);
    let first = rms.findIndex((v) => v > thr);
    let last = rms.length - 1 - [...rms].reverse().findIndex((v) => v > thr);
    const start = Math.max(0, (first - 4) * frame);
    const end = Math.min(len, (last + 8) * frame);
    const out = mono.slice(start, end);
    let max = 0; for (const v of out) max = Math.max(max, Math.abs(v));
    const g = max > 0 ? 0.85 / max : 1;
    for (let i = 0; i < out.length; i++) out[i] *= g;
    const fade = Math.min(out.length, Math.round(sr * 0.008));
    for (let i = 0; i < fade; i++) { out[i] *= i / fade; out[out.length - 1 - i] *= i / fade; }
    return { sampleRate: sr, data: out };
  }

  // Play one or more stored clips back to back with a short pause between words.
  function playClips(clips, gap = 0.09) {
    stopSound(); api.stop();
    const c = audio();
    if (c.state === "suspended") c.resume();
    const sr = clips[0].sampleRate;
    const gapLen = Math.round(sr * gap);
    const total = clips.reduce((n, cl) => n + cl.data.length, 0) + gapLen * (clips.length - 1);
    const buf = c.createBuffer(1, total, sr);
    const d = buf.getChannelData(0);
    let o = 0;
    clips.forEach((cl, i) => { d.set(cl.data, o); o += cl.data.length + (i < clips.length - 1 ? gapLen : 0); });
    const src = c.createBufferSource();
    src.buffer = buf;
    src.playbackRate.value = api.rate();
    src.connect(c.destination);
    src.start();
    current = src;
    return new Promise((r) => (src.onended = r));
  }

  /* ---------------- recording ---------------- */
  const canRecord = window.isSecureContext && navigator.mediaDevices && window.MediaRecorder && window.indexedDB;
  if (!canRecord) root.querySelector(".spel-unsupported").hidden = false;
  let recs = {};          // id -> {sampleRate, data}
  let active = null;

  async function record(li) {
    const btn = li.querySelector(".spel-rec");
    if (!canRecord) { api.toast("Opnemen werkt alleen via https · Recording needs https."); return; }
    if (active && active.li === li) { active.rec.stop(); return; }
    if (active) active.rec.stop();
    let stream;
    try { stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } }); }
    catch { api.toast("Geen microfoon · No microphone access."); return; }
    audio(); // create/unlock audio context inside the tap
    const chunks = [];
    const rec = new MediaRecorder(stream);
    rec.ondataavailable = (e) => e.data.size && chunks.push(e.data);
    rec.onstop = async () => {
      stream.getTracks().forEach((t) => t.stop());
      clearTimeout(active && active.timer);
      btn.classList.remove("is-recording");
      active = null;
      try {
        const raw = await new Blob(chunks).arrayBuffer();
        const decoded = await audio().decodeAudioData(raw);
        const clip = trim(decoded);
        if (!clip) { api.toast("Ik hoorde niets · I didn't hear anything — try again."); return; }
        recs[li.dataset.id] = clip;
        await store.put(li.dataset.id, clip);
        refresh();
        playClips([clip]);
      } catch { api.toast("Opname mislukt · Recording failed — try again."); }
    };
    rec.start();
    btn.classList.add("is-recording");
    active = { li, rec, timer: setTimeout(() => rec.state === "recording" && rec.stop(), 3000) };
  }

  /* ---------------- word list UI ---------------- */
  const items = [...root.querySelectorAll(".spel-word")];
  items.forEach((li) => {
    li.querySelector(".spel-rec").addEventListener("click", () => record(li));
    li.querySelector(".spel-play").addEventListener("click", () => recs[li.dataset.id] && playClips([recs[li.dataset.id]]));
  });
  root.querySelector(".spel-clear").addEventListener("click", async () => {
    if (!confirmClear()) return;
    await store.clear(); recs = {}; refresh(); api.toast("Opnames gewist · Recordings deleted.");
  });
  // Two-tap confirm without a browser dialog: first tap arms, second tap within 4 s deletes.
  let armed = 0;
  function confirmClear() {
    const b = root.querySelector(".spel-clear");
    if (Date.now() - armed < 4000) { armed = 0; b.classList.remove("is-armed"); return true; }
    armed = Date.now(); b.classList.add("is-armed");
    api.toast("Tik nog een keer om alles te wissen · Tap again to delete all recordings.");
    setTimeout(() => b.classList.remove("is-armed"), 4000);
    return false;
  }

  function refresh() {
    let n = 0; const perLesson = {};
    items.forEach((li) => {
      const has = !!recs[li.dataset.id];
      li.classList.toggle("is-recorded", has);
      li.querySelector(".spel-play").disabled = !has;
      if (has) { n++; perLesson[li.dataset.lesson] = (perLesson[li.dataset.lesson] || 0) + 1; }
    });
    root.querySelector(".spel-count").textContent = n;
    root.querySelectorAll(".spel-group-count").forEach((el) => (el.textContent = perLesson[el.dataset.lesson] || 0));
    updateGame();
  }

  /* ---------------- sentence building ---------------- */
  const SLOT = /^\{([a-z]+?)(\d*)\}(.*)$/;
  function playable(t) {
    const need = {}; // cat -> number of distinct slots
    for (const tok of t.nl.split(" ")) {
      const m = tok.match(SLOT);
      if (m) { need[m[1]] = need[m[1]] || new Set(); need[m[1]].add(m[1] + m[2]); continue; }
      const id = slug(tok);
      if (!recs[id]) return false;
    }
    return Object.entries(need).every(([cat, keys]) =>
      WORDS.filter((w) => recs[w.id] && (w.cats || []).includes(cat)).length >= keys.size);
  }
  function build(t) {
    const fill = {}; const used = new Set();
    const nlTokens = []; const ids = [];
    for (const tok of t.nl.split(" ")) {
      const m = tok.match(SLOT);
      if (m) {
        const key = m[1] + m[2];
        if (!fill[key]) {
          const options = WORDS.filter((w) => recs[w.id] && (w.cats || []).includes(m[1]) && !used.has(w.id));
          fill[key] = pick(options); used.add(fill[key].id);
        }
        nlTokens.push(fill[key].nl + m[3]); ids.push(fill[key].id);
      } else {
        nlTokens.push(tok); ids.push(slug(tok));
      }
    }
    let nl = nlTokens.join(" ");
    nl = nl.charAt(0).toUpperCase() + nl.slice(1);
    const en = t.en.replace(/\{([a-z]+?)(\d*)\}/g, (_, c, n) => fill[c + n].en);
    const answer = en.split(/\s+/).map((w) => w.replace(/[.,!?]/g, "")).filter(Boolean);
    return { nl, en: en.charAt(0).toUpperCase() + en.slice(1), answer, ids };
  }

  /* ---------------- game ---------------- */
  const game = root.querySelector(".spel-game");
  const els = {
    empty: game.querySelector(".spel-game__empty"), play: game.querySelector(".spel-game__play"),
    listen: game.querySelector(".spel-listen"), score: game.querySelector(".spel-score"),
    showNl: game.querySelector(".spel-show-nl"), nl: game.querySelector(".spel-nl"),
    answer: game.querySelector(".spel-answer"), tiles: game.querySelector(".spel-tiles"),
    feedback: game.querySelector(".spel-feedback"), check: game.querySelector(".spel-check"),
    next: game.querySelector(".spel-next"),
  };
  let round = null, right = 0, total = 0, lastNl = "";

  function updateGame() {
    const any = TEMPLATES.some(playable);
    els.empty.hidden = any; els.play.hidden = !any;
    if (any && !round) newRound(false);
  }

  function newRound(autoplay = true) {
    const options = TEMPLATES.filter(playable);
    if (!options.length) { round = null; updateGame(); return; }
    let r, tries = 0;
    do { r = build(pick(options)); } while (r.nl === lastNl && ++tries < 8);
    lastNl = r.nl; round = r;
    els.nl.hidden = true; els.nl.textContent = r.nl;
    els.feedback.replaceChildren(); els.answer.replaceChildren();
    els.check.disabled = false; els.check.hidden = false;
    // distractors: English words that are not in the answer
    const lower = new Set(r.answer.map((w) => w.toLowerCase()));
    const pool = [...new Set(WORDS.flatMap((w) => w.en.split(/\s+/)).filter((w) => !lower.has(w.toLowerCase())))];
    const extra = shuffle(pool).slice(0, Math.min(3, Math.max(2, Math.round(r.answer.length / 2))));
    els.tiles.replaceChildren(...shuffle([...r.answer, ...extra]).map(tile));
    if (autoplay) say();
  }
  function tile(text) {
    const b = document.createElement("button");
    b.type = "button"; b.className = "tile-word state-layer"; b.textContent = text;
    b.addEventListener("click", () => {
      if (!round || round.done) return;
      (b.parentElement === els.tiles ? els.answer : els.tiles).append(b);
    });
    return b;
  }
  const say = () => round && playClips(round.ids.map((id) => recs[id]));

  els.listen.addEventListener("click", say);
  els.showNl.addEventListener("click", () => (els.nl.hidden = false));
  els.next.addEventListener("click", () => newRound(true));
  els.check.addEventListener("click", () => {
    if (!round || round.done) return;
    const given = [...els.answer.children].map((b) => b.textContent.toLowerCase());
    if (!given.length) { api.toast("Tik eerst woorden aan · Tap some words first."); return; }
    const ok = given.join(" ") === round.answer.join(" ").toLowerCase();
    round.done = true; total++; if (ok) right++;
    els.score.textContent = `${right} / ${total} goed`;
    els.check.hidden = true;
    els.nl.hidden = false;
    game.classList.remove("is-right", "is-wrong"); void game.offsetWidth;
    game.classList.add(ok ? "is-right" : "is-wrong");
    api.sfx(ok ? "correct" : "wrong");
    els.feedback.innerHTML = `<div class="feedback ${ok ? "feedback--right" : "feedback--wrong"}" role="status">
      ${ICON(ok ? "check_circle" : "cancel", "icon feedback__icon")}
      <div class="feedback__body"><b class="feedback__verdict">${ok ? "Goed! · Right!" : "Helaas · Not quite"}</b>
      <span class="feedback__nl body-large" lang="nl"></span><span class="feedback__en body-medium"></span></div></div>`;
    els.feedback.querySelector(".feedback__nl").textContent = round.nl;
    els.feedback.querySelector(".feedback__en").textContent = round.en;
  });

  /* ---------------- boot ---------------- */
  if (window.indexedDB) store.all().then((all) => { recs = all; refresh(); }).catch(() => refresh());
  else refresh();
})();
