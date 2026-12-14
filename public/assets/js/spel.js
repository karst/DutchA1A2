/* ==========================================================================
   Zinnenmixer — record words in your own voice, the game splices them into
   random (grammatical) sentences; translate them with English word tiles.
   Includes a personal profile (name, where you're from, age …) for personal
   sentences. Recordings + profile stay only in this browser, never uploaded.

   Playback uses a normal <audio> element with a generated WAV file (not Web
   Audio output): iPhones mute Web Audio when the silent switch is on, and
   phones only allow sound that starts from a tap.
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".spel");
  if (!root) return;
  const api = window.LeerNL || { rate: () => 1, toast: () => {}, sfx: () => {}, stop: () => {} };
  const BASE_WORDS = JSON.parse(root.dataset.words);
  const BASE_TEMPLATES = JSON.parse(root.dataset.templates);
  const PROFILE_TEMPLATES = JSON.parse(root.dataset.profileTemplates);
  const HELPERS = JSON.parse(root.dataset.profileWords); // extra words profile sentences need (e.g. geboren)
  const slug = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
  const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];
  const shuffle = (arr) => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const ICON = (n, cls = "icon") => `<svg class="${cls}" aria-hidden="true"><use href="/assets/icons/icons.svg#${n}"/></svg>`;

  /* ---------------- storage: recordings (IndexedDB) + profile (localStorage) ---------------- */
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
      const t = d.transaction("words", mode); fn(t.objectStore("words"));
      t.oncomplete = () => res(); t.onerror = () => rej(t.error);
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
  const PROFILE_KEY = "leernl-profiel";
  const loadProfile = () => { try { return JSON.parse(localStorage.getItem(PROFILE_KEY)) || {}; } catch { return {}; } };
  const saveProfile = (p) => { try { localStorage.setItem(PROFILE_KEY, JSON.stringify(p)); } catch {} };
  const clearProfile = () => { try { localStorage.removeItem(PROFILE_KEY); } catch {} };

  /* ---------------- Dutch numbers (for the age) ---------------- */
  const UNITS = ["", "een", "twee", "drie", "vier", "vijf", "zes", "zeven", "acht", "negen"];
  const TEENS = ["tien", "elf", "twaalf", "dertien", "veertien", "vijftien", "zestien", "zeventien", "achttien", "negentien"];
  const TENS = ["", "", "twintig", "dertig", "veertig", "vijftig", "zestig", "zeventig", "tachtig", "negentig"];
  function dutchNumber(n) {
    if (n < 10) return UNITS[n] || "nul";
    if (n < 20) return TEENS[n - 10];
    if (n < 100) {
      const u = n % 10, t = Math.floor(n / 10);
      if (!u) return TENS[t];
      return UNITS[u] + (UNITS[u].endsWith("e") ? "ën" : "en") + TENS[t];   // tweeëntwintig, negenentwintig
    }
    if (n === 100) return "honderd";
    if (n < 130) return "honderd" + dutchNumber(n - 100);
    return String(n);
  }

  /* ---------------- audio: decode/trim with Web Audio, PLAY with <audio> + WAV ---------------- */
  let ctx = null;
  const audioCtx = () => (ctx = ctx || new (window.AudioContext || window.webkitAudioContext)());
  const player = new Audio();
  player.preload = "auto";
  let lastUrl = null;

  function wav(samples, sr) {
    const buf = new ArrayBuffer(44 + samples.length * 2);
    const v = new DataView(buf);
    const w = (o, s) => [...s].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
    w(0, "RIFF"); v.setUint32(4, 36 + samples.length * 2, true); w(8, "WAVE"); w(12, "fmt ");
    v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
    v.setUint32(24, sr, true); v.setUint32(28, sr * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true);
    w(36, "data"); v.setUint32(40, samples.length * 2, true);
    for (let i = 0; i < samples.length; i++) v.setInt16(44 + i * 2, Math.max(-1, Math.min(1, samples[i])) * 0x7fff, true);
    return new Blob([buf], { type: "audio/wav" });
  }
  // Called synchronously inside a tap: lets phones play later sounds on this element.
  let unlocked = false;
  function unlock() {
    if (unlocked) return;
    unlocked = true;
    try {
      player.src = URL.createObjectURL(wav(new Float32Array(800), 8000));
      player.play().catch(() => {});
    } catch {}
    try { audioCtx().resume(); } catch {}
  }
  function playSamples(samples, sr) {
    api.stop();
    player.pause();
    if (lastUrl) URL.revokeObjectURL(lastUrl);
    lastUrl = URL.createObjectURL(wav(samples, sr));
    player.src = lastUrl;
    player.playbackRate = api.rate();
    return player.play().catch(() => api.toast("Afspelen lukt niet · Couldn't play — tap the speaker again."));
  }
  // Clips back to back with a short pause between words.
  function playClips(clips, gap = 0.09) {
    const sr = clips[0].sampleRate;
    const g = Math.round(sr * gap);
    const total = clips.reduce((n, c) => n + c.data.length, 0) + g * (clips.length - 1);
    const out = new Float32Array(total);
    let o = 0;
    clips.forEach((c, i) => {
      // all clips are stored at the same rate on one device; resample if not
      const d = c.sampleRate === sr ? c.data : resample(c.data, c.sampleRate, sr);
      out.set(d.subarray(0, Math.min(d.length, total - o)), o); o += d.length + (i < clips.length - 1 ? g : 0);
    });
    return playSamples(out, sr);
  }
  function resample(data, from, to) {
    const n = Math.round(data.length * to / from), out = new Float32Array(n);
    for (let i = 0; i < n; i++) { const x = i * from / to, j = Math.floor(x), f = x - j; out[i] = (data[j] || 0) * (1 - f) + (data[j + 1] || 0) * f; }
    return out;
  }

  // Trim silence at both ends and normalise loudness, so spliced words flow.
  function trim(buf) {
    const sr = buf.sampleRate, ch = buf.numberOfChannels, len = buf.length;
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
    if (peak < 0.002) return null; // silence: nothing recorded
    const thr = Math.max(0.003, peak * 0.07);   // low threshold keeps soft endings (s, t, n)
    const first = rms.findIndex((v) => v > thr);
    const last = rms.length - 1 - [...rms].reverse().findIndex((v) => v > thr);
    const out = mono.slice(Math.max(0, (first - 5) * frame), Math.min(len, (last + 15) * frame));
    let max = 0; for (const v of out) max = Math.max(max, Math.abs(v));
    const gain = max > 0 ? 0.85 / max : 1;
    for (let i = 0; i < out.length; i++) out[i] *= gain;
    const fade = Math.min(out.length >> 1, Math.round(sr * 0.008));
    for (let i = 0; i < fade; i++) { out[i] *= i / fade; out[out.length - 1 - i] *= i / fade; }
    return { sampleRate: sr, data: out };
  }
  const decode = (ab) => new Promise((res, rej) => {
    const p = audioCtx().decodeAudioData(ab, res, rej);   // callback form for older Safari
    if (p && p.then) p.then(res, rej);
  });

  /* ---------------- recording ---------------- */
  const canRecord = window.isSecureContext && navigator.mediaDevices && window.MediaRecorder && window.indexedDB;
  if (!canRecord) root.querySelector(".spel-unsupported").hidden = false;
  let recs = {};
  let active = null;

  async function record(li) {
    unlock(); // inside the tap, before anything async
    const btn = li.querySelector(".spel-rec");
    if (!canRecord) { api.toast("Opnemen werkt alleen via https · Recording needs https."); return; }
    if (active && active.li === li) { finish(); return; }
    if (active) finish(true);
    let stream;
    try { stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } }); }
    catch { api.toast("Geen microfoon · No microphone access."); return; }
    const chunks = [];
    const rec = new MediaRecorder(stream);
    rec.ondataavailable = (e) => e.data && e.data.size && chunks.push(e.data);
    rec.onstop = async () => {
      stream.getTracks().forEach((t) => t.stop());
      clearTimeout(active && active.timer);
      btn.classList.remove("is-recording", "is-finishing");
      active = null;
      try {
        const raw = await new Blob(chunks, { type: rec.mimeType || "" }).arrayBuffer();
        const clip = trim(await decode(raw));
        if (!clip) { api.toast("Ik hoorde niets · I didn't hear anything — try again, a bit closer to the mic."); return; }
        recs[li.dataset.id] = clip;
        await store.put(li.dataset.id, clip);
        refresh();
        playClips([clip]); // preview (may be blocked on some phones — the 'face' button plays it too)
      } catch { api.toast("Opname mislukt · Recording failed — try again."); }
    };
    rec.start();
    btn.classList.add("is-recording");
    active = { li, rec, stopping: false, timer: setTimeout(() => finish(true), 5000) };
    watchSilence(stream, active);
  }

  // Stop recording. A tap keeps recording a little longer so word endings aren't cut off;
  // the automatic stop already has silence at the end, so it stops right away.
  const TAIL_MS = 600;
  function finish(now = false) {
    const a = active;
    if (!a || a.stopping) return;
    a.stopping = true;
    a.li.querySelector(".spel-rec").classList.add("is-finishing");
    setTimeout(() => { if (a.rec.state === "recording") a.rec.stop(); }, now ? 0 : TAIL_MS);
  }

  // Auto-stop: once speech has started, stop after ~0.7 s of quiet.
  function watchSilence(stream, a) {
    let c;
    try { c = audioCtx(); c.resume(); } catch { return; }
    let srcNode, an;
    try { srcNode = c.createMediaStreamSource(stream); an = c.createAnalyser(); an.fftSize = 1024; srcNode.connect(an); }
    catch { return; }
    const buf = new Float32Array(an.fftSize);
    const t0 = performance.now();
    let noise = 0, nNoise = 0, spoke = false, quietSince = 0;
    const tick = () => {
      if (active !== a || a.stopping || a.rec.state !== "recording") { try { srcNode.disconnect(); } catch {} return; }
      an.getFloatTimeDomainData(buf);
      let s = 0; for (const v of buf) s += v * v;
      const rms = Math.sqrt(s / buf.length);
      const now = performance.now();
      if (now - t0 < 250 && !spoke) { noise += rms; nNoise++; }            // learn the room noise first
      const floor = nNoise ? noise / nNoise : 0.003;
      const loud = rms > Math.max(0.015, floor * 4);
      if (loud) { spoke = true; quietSince = 0; }
      else if (spoke) {
        quietSince = quietSince || now;
        if (now - quietSince > 700) { finish(true); return; }
      }
      setTimeout(tick, 40);
    };
    tick();
  }
  function wireWord(li) {
    li.querySelector(".spel-rec").addEventListener("click", () => record(li));
    li.querySelector(".spel-play").addEventListener("click", () => { unlock(); recs[li.dataset.id] && playClips([recs[li.dataset.id]]); });
  }
  let items = [...root.querySelectorAll(".spel-words .spel-word")];
  items.forEach(wireWord);

  /* ---------------- profile ---------------- */
  const form = root.querySelector(".profiel-form");
  const meList = root.querySelector(".profiel-words");
  let profile = loadProfile();
  let ME_WORDS = [];

  const GENDER = {
    man: { nl: "man", en: "man", cat: "me_gender" }, vrouw: { nl: "vrouw", en: "woman", cat: "me_gender" },
    "non-binair": { nl: "non-binair", en: "non-binary", cat: "me_nb" },
  };
  function profileWords(p) {
    const w = [];
    const add = (nl, en, cats, note, plain) => { if (nl) w.push({ id: (plain ? "" : "me-") + slug(nl), nl, en, cats, note }); };
    if (p.naam) add(p.naam.trim(), p.naam.trim(), ["me_name", "name"], "jouw naam · your name");
    if (p.herkomst) add(p.herkomst.trim(), p.herkomst.trim(), ["me_from", "place"], "waar je vandaan komt · where you're from");
    if (p.geboren) add(p.geboren.trim(), p.geboren.trim(), ["me_born", "place"], "waar je geboren bent · where you were born");
    if (p.woonplaats) add(p.woonplaats.trim(), p.woonplaats.trim(), ["me_home", "place"], "waar je woont · where you live");
    const age = parseInt(p.leeftijd, 10);
    if (age > 0 && age < 130) add(dutchNumber(age), String(age), ["me_age"], `${age}`);
    if (p.ik === "non-binair") add("non-binair", "non-binary", ["me_nb"], "");
    if (p.geboren) HELPERS.forEach((h) => add(h.nl, h.en, [], h.note, true)); // literal words in sentences: plain id
    // de-duplicate (e.g. born and living in the same place)
    const seen = {};
    return w.filter((x) => { if (seen[x.id]) { seen[x.id].cats = [...new Set([...seen[x.id].cats, ...x.cats])]; return false; } seen[x.id] = x; return true; });
  }
  function renderProfile() {
    Object.entries(profile).forEach(([k, v]) => { const el = form.elements[k]; if (el) el.value = v; });
    ME_WORDS = profileWords(profile);
    meList.replaceChildren(...ME_WORDS.map((w) => {
      const li = document.createElement("li");
      li.className = "spel-word"; li.dataset.id = w.id; li.dataset.lesson = "profiel";
      li.innerHTML = `<span class="spel-word__text"><b lang="nl"></b> <span class="en"></span></span>
        <button type="button" class="icon-btn icon-btn--sm audio-btn--record state-layer spel-rec">${ICON("mic")}${ICON("stop", "icon icon--stop")}</button>
        <button type="button" class="icon-btn icon-btn--sm icon-btn--tonal state-layer spel-play" disabled>${ICON("face")}</button>`;
      li.querySelector("b").textContent = w.nl;
      li.querySelector(".en").textContent = w.note || w.en;
      li.querySelector(".spel-rec").setAttribute("aria-label", `Neem op · Record: ${w.nl}`);
      li.querySelector(".spel-play").setAttribute("aria-label", `Luister naar jezelf · Play: ${w.nl}`);
      wireWord(li);
      return li;
    }));
    root.querySelector(".profiel-words-wrap").hidden = !ME_WORDS.length;
    items = [...root.querySelectorAll(".spel-word")];
    refresh();
  }
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    profile = Object.fromEntries([...new FormData(form)].map(([k, v]) => [k, String(v).trim()]).filter(([, v]) => v));
    saveProfile(profile); renderProfile(); round = null; updateGame();
    api.toast("Profiel bewaard op dit apparaat · Profile saved on this device. Now record your words below.");
  });

  /* ---------------- word list + delete ---------------- */
  const clearBtn = root.querySelector(".spel-clear");
  let armed = 0;
  clearBtn.addEventListener("click", async () => {
    if (Date.now() - armed > 4000) {
      armed = Date.now(); clearBtn.classList.add("is-armed");
      api.toast("Tik nog een keer om alles te wissen · Tap again to delete all recordings and your profile.");
      setTimeout(() => clearBtn.classList.remove("is-armed"), 4000);
      return;
    }
    armed = 0; clearBtn.classList.remove("is-armed");
    await store.clear(); recs = {}; clearProfile(); profile = {}; form.reset(); renderProfile();
    api.toast("Alles gewist · Recordings and profile deleted.");
  });

  function allWords() {
    const words = BASE_WORDS.map((w) => ({ ...w, cats: [...(w.cats || [])] }));
    // the gender word the learner picked also counts as "their" word
    if (profile.ik && GENDER[profile.ik] && GENDER[profile.ik].cat === "me_gender") {
      const g = words.find((w) => w.nl === GENDER[profile.ik].nl);
      if (g) g.cats.push("me_gender");
    }
    return [...words, ...ME_WORDS];
  }
  function refresh() {
    let n = 0; const perLesson = {};
    items.forEach((li) => {
      const has = !!recs[li.dataset.id];
      li.classList.toggle("is-recorded", has);
      li.querySelector(".spel-play").disabled = !has;
      if (has && li.dataset.lesson !== "profiel") { n++; perLesson[li.dataset.lesson] = (perLesson[li.dataset.lesson] || 0) + 1; }
    });
    root.querySelector(".spel-count").textContent = n;
    root.querySelectorAll(".spel-group-count").forEach((el) => (el.textContent = perLesson[el.dataset.lesson] || 0));
    updateGame();
  }

  /* ---------------- sentence building ---------------- */
  const SLOT = /^\{([a-z_]+?)(\d*)\}(.*)$/;
  const slotRe = /\{([a-z_]+?)(\d*)\}/g;
  function playable(t, words) {
    const need = {};
    for (const tok of t.nl.split(" ")) {
      const m = tok.match(SLOT);
      if (m) { (need[m[1]] = need[m[1]] || new Set()).add(m[1] + m[2]); continue; }
      if (!recs[slug(tok)]) return false;
    }
    return Object.entries(need).every(([cat, keys]) =>
      words.filter((w) => recs[w.id] && (w.cats || []).includes(cat)).length >= keys.size);
  }
  function build(t, words) {
    const fill = {}; const used = new Set(); const nlTokens = []; const ids = [];
    for (const tok of t.nl.split(" ")) {
      const m = tok.match(SLOT);
      if (m) {
        const key = m[1] + m[2];
        if (!fill[key]) {
          fill[key] = pick(words.filter((w) => recs[w.id] && (w.cats || []).includes(m[1]) && !used.has(w.id)));
          used.add(fill[key].id);
        }
        nlTokens.push(fill[key].nl + m[3]); ids.push(fill[key].id);
      } else { nlTokens.push(tok); ids.push(slug(tok)); }
    }
    let nl = nlTokens.join(" "); nl = nl.charAt(0).toUpperCase() + nl.slice(1);
    const en = t.en.replace(slotRe, (_, c, n) => fill[c + n].en);
    const answer = en.split(/\s+/).map((w) => w.replace(/[.,!?]/g, "")).filter(Boolean);
    return { nl, en: en.charAt(0).toUpperCase() + en.slice(1), answer, ids, personal: !!t.personal };
  }

  /* ---------------- game ---------------- */
  const game = root.querySelector(".spel-game");
  const els = {
    empty: game.querySelector(".spel-game__empty"), play: game.querySelector(".spel-game__play"),
    listen: game.querySelector(".spel-listen"), score: game.querySelector(".spel-score"),
    showNl: game.querySelector(".spel-show-nl"), nl: game.querySelector(".spel-nl"),
    answer: game.querySelector(".spel-answer"), tiles: game.querySelector(".spel-tiles"),
    feedback: game.querySelector(".spel-feedback"), check: game.querySelector(".spel-check"),
    next: game.querySelector(".spel-next"), badge: game.querySelector(".spel-personal"),
  };
  let round = null, right = 0, total = 0, lastNl = "";
  const templates = () => [...BASE_TEMPLATES, ...PROFILE_TEMPLATES.map((t) => ({ ...t, personal: true }))];

  function updateGame() {
    const words = allWords();
    const any = templates().some((t) => playable(t, words));
    els.empty.hidden = any; els.play.hidden = !any;
    if (any && !round) newRound(false);
  }
  function newRound(autoplay = true) {
    const words = allWords();
    const ok = templates().filter((t) => playable(t, words));
    if (!ok.length) { round = null; updateGame(); return; }
    const mine = ok.filter((t) => t.personal);
    const poolT = mine.length && Math.random() < 0.4 ? mine : ok;   // ~40% personal sentences when possible
    let r, tries = 0;
    do { r = build(pick(poolT), words); } while (r.nl === lastNl && ++tries < 8);
    lastNl = r.nl; round = r;
    els.badge.hidden = !r.personal;
    els.nl.hidden = true; els.nl.textContent = r.nl;
    els.feedback.replaceChildren(); els.answer.replaceChildren();
    els.check.hidden = false;
    const lower = new Set(r.answer.map((w) => w.toLowerCase()));
    const pool = [...new Set(BASE_WORDS.flatMap((w) => w.en.split(/\s+/)).filter((w) => !lower.has(w.toLowerCase())))];
    const extra = shuffle(pool).slice(0, Math.min(3, Math.max(2, Math.round(r.answer.length / 2))));
    els.tiles.replaceChildren(...shuffle([...r.answer, ...extra]).map(tile));
    if (autoplay) say();
  }
  function tile(text) {
    const b = document.createElement("button");
    b.type = "button"; b.className = "tile-word state-layer"; b.textContent = text;
    b.addEventListener("click", () => { if (round && !round.done) (b.parentElement === els.tiles ? els.answer : els.tiles).append(b); });
    return b;
  }
  const say = () => round && playClips(round.ids.map((id) => recs[id]));

  els.listen.addEventListener("click", () => { unlock(); say(); });
  els.showNl.addEventListener("click", () => (els.nl.hidden = false));
  els.next.addEventListener("click", () => { unlock(); newRound(true); });
  els.check.addEventListener("click", () => {
    if (!round || round.done) return;
    const given = [...els.answer.children].map((b) => b.textContent.toLowerCase());
    if (!given.length) { api.toast("Tik eerst woorden aan · Tap some words first."); return; }
    const ok = given.join(" ") === round.answer.join(" ").toLowerCase();
    round.done = true; total++; if (ok) right++;
    els.score.textContent = `${right} / ${total} goed`;
    els.check.hidden = true; els.nl.hidden = false;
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
  const boot = () => renderProfile();
  if (window.indexedDB) store.all().then((all) => { recs = all; boot(); }).catch(boot);
  else boot();
})();
