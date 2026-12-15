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
  // Duolingo words that fit sentences (data/spel-duo.json): categories + glosses by Dutch word, and their templates.
  // They play once imported + recorded in "Overig" (id "x-…"); game words can get extra categories (twee → num).
  const DUO = (() => { try { return JSON.parse(root.dataset.duo); } catch { return { words: [], templates: [], kinds: {} }; } })();
  const DUO_BY = new Map(DUO.words.map((w) => [w.nl.toLowerCase(), w]));
  const slug = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
  const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];
  const shuffle = (arr) => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const ICON = (n, cls = "icon") => `<svg class="${cls}" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${n}"/></svg>`;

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

  // Dutch place names → English (profile places); unknown names stay as they are
  const PLACE_EN = {"Nederland": "the Netherlands", "Holland": "Holland", "België": "Belgium", "Duitsland": "Germany", "Frankrijk": "France", "Engeland": "England", "Schotland": "Scotland", "Wales": "Wales", "Ierland": "Ireland", "Noord-Ierland": "Northern Ireland", "Groot-Brittannië": "Great Britain", "Verenigd Koninkrijk": "the United Kingdom", "Luxemburg": "Luxembourg", "Zwitserland": "Switzerland", "Oostenrijk": "Austria", "Italië": "Italy", "Spanje": "Spain", "Portugal": "Portugal", "Griekenland": "Greece", "Turkije": "Turkey", "Polen": "Poland", "Tsjechië": "the Czech Republic", "Slowakije": "Slovakia", "Hongarije": "Hungary", "Roemenië": "Romania", "Bulgarije": "Bulgaria", "Kroatië": "Croatia", "Servië": "Serbia", "Slovenië": "Slovenia", "Bosnië": "Bosnia", "Albanië": "Albania", "Noorwegen": "Norway", "Zweden": "Sweden", "Denemarken": "Denmark", "Finland": "Finland", "IJsland": "Iceland", "Estland": "Estonia", "Letland": "Latvia", "Litouwen": "Lithuania", "Oekraïne": "Ukraine", "Rusland": "Russia", "Wit-Rusland": "Belarus", "Moldavië": "Moldova", "Georgië": "Georgia", "Armenië": "Armenia", "Cyprus": "Cyprus", "Malta": "Malta", "Marokko": "Morocco", "Algerije": "Algeria", "Tunesië": "Tunisia", "Egypte": "Egypt", "Libië": "Libya", "Ethiopië": "Ethiopia", "Eritrea": "Eritrea", "Somalië": "Somalia", "Kenia": "Kenya", "Nigeria": "Nigeria", "Ghana": "Ghana", "Zuid-Afrika": "South Africa", "Kameroen": "Cameroon", "Soedan": "Sudan", "Syrië": "Syria", "Irak": "Iraq", "Iran": "Iran", "Afghanistan": "Afghanistan", "Libanon": "Lebanon", "Jordanië": "Jordan", "Israël": "Israel", "Saoedi-Arabië": "Saudi Arabia", "Jemen": "Yemen", "Pakistan": "Pakistan", "India": "India", "Bangladesh": "Bangladesh", "Nepal": "Nepal", "China": "China", "Japan": "Japan", "Zuid-Korea": "South Korea", "Noord-Korea": "North Korea", "Vietnam": "Vietnam", "Thailand": "Thailand", "Indonesië": "Indonesia", "Maleisië": "Malaysia", "Filipijnen": "the Philippines", "de Filipijnen": "the Philippines", "Australië": "Australia", "Nieuw-Zeeland": "New Zealand", "Amerika": "America", "Verenigde Staten": "the United States", "de Verenigde Staten": "the United States", "Canada": "Canada", "Mexico": "Mexico", "Brazilië": "Brazil", "Argentinië": "Argentina", "Chili": "Chile", "Colombia": "Colombia", "Peru": "Peru", "Venezuela": "Venezuela", "Suriname": "Suriname", "Curaçao": "Curaçao", "Aruba": "Aruba", "Bonaire": "Bonaire", "Sint Maarten": "Sint Maarten", "Antillen": "the Antilles", "Cuba": "Cuba", "Jamaica": "Jamaica", "Den Haag": "The Hague", "'s-Gravenhage": "The Hague", "Brussel": "Brussels", "Antwerpen": "Antwerp", "Gent": "Ghent", "Brugge": "Bruges", "Luik": "Liège", "Leuven": "Leuven", "Londen": "London", "Parijs": "Paris", "Berlijn": "Berlin", "Keulen": "Cologne", "Aken": "Aachen", "München": "Munich", "Rome": "Rome", "Milaan": "Milan", "Napels": "Naples", "Venetië": "Venice", "Florence": "Florence", "Turijn": "Turin", "Lissabon": "Lisbon", "Wenen": "Vienna", "Praag": "Prague", "Warschau": "Warsaw", "Krakau": "Krakow", "Boedapest": "Budapest", "Boekarest": "Bucharest", "Kopenhagen": "Copenhagen", "Athene": "Athens", "Moskou": "Moscow", "Sint-Petersburg": "Saint Petersburg", "Kiev": "Kyiv", "Kyiv": "Kyiv", "Genève": "Geneva", "Zürich": "Zurich", "Rijsel": "Lille", "Duinkerken": "Dunkirk", "Straatsburg": "Strasbourg", "Edinburgh": "Edinburgh", "Peking": "Beijing", "Kaapstad": "Cape Town", "Jeruzalem": "Jerusalem", "Caïro": "Cairo", "Mexico-Stad": "Mexico City", "Havana": "Havana"};
  const PLACE_INDEX = Object.fromEntries(Object.entries(PLACE_EN).map(([k, v]) => [slug(k), v]));
  const placeEn = (nl) => PLACE_INDEX[slug(nl)] || nl;
  const GENDER = {
    man: { nl: "man", en: "man", cat: "me_gender" }, vrouw: { nl: "vrouw", en: "woman", cat: "me_gender" },
    "non-binair": { nl: "non-binair", en: "non-binary", cat: "me_nb" },
  };
  function profileWords(p) {
    const w = [];
    const add = (nl, en, cats, note, plain) => { if (nl) w.push({ id: (plain ? "" : "me-") + slug(nl), nl, en, cats, note }); };
    if (p.naam) add(p.naam.trim(), p.naam.trim(), ["me_name", "name"], "jouw naam · your name");
    const place = (nl, cats, note) => { const en = placeEn(nl); add(nl, en, cats, en !== nl ? `${note} — English: ${en}` : note); };
    if (p.herkomst) place(p.herkomst.trim(), ["me_from", "place"], "waar je vandaan komt · where you're from");
    if (p.geboren) place(p.geboren.trim(), ["me_born", "place"], "waar je geboren bent · where you were born");
    if (p.woonplaats) place(p.woonplaats.trim(), ["me_home", "place"], "waar je woont · where you live");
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
    const next = Object.fromEntries([...new FormData(form)].map(([k, v]) => [k, String(v).trim()]).filter(([, v]) => v));
    if (!Object.keys(next).length) { api.toast("Vul eerst iets in · Type something in at least one field first."); return; }
    profile = next;
    saveProfile(profile); renderProfile(); round = null; updateGame();
    api.toast("Profiel bewaard op dit apparaat · Profile saved. Now record your own words, right below the form.");
    const wrap = root.querySelector(".profiel-words-wrap");
    if (!wrap.hidden) wrap.scrollIntoView({ behavior: "smooth", block: "center" });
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

  /* ---------------- unlocked words only ----------------
     A word is playable once its lesson is finished, or when the learner imported it
     (Duolingo / word list, see woorden.js). Hidden words keep their recordings in the browser. */
  let HIDDEN = new Set();
  function applyUnlocks() {
    const WL = window.LeerNLWords;
    if (!WL || !api.progress) return;
    const known = WL.knownSet(), done = (id) => api.progress.done(id);
    HIDDEN = new Set(BASE_WORDS.filter((w) => !WL.unlocked(w, { done, known })).map((w) => w.id));
    if (!HIDDEN.size) return;
    root.querySelectorAll(".spel-words .spel-word").forEach((li) => { if (HIDDEN.has(li.dataset.id)) li.remove(); });
    root.querySelectorAll(".spel-group").forEach((g) => { if (!g.querySelector(".spel-word")) g.remove(); });
    HIDDEN.forEach((id) => { delete recs[id]; });
    items = [...root.querySelectorAll(".spel-words .spel-word")];
    const total = BASE_WORDS.length - HIDDEN.size;
    root.querySelectorAll(".spel-total").forEach((el) => (el.textContent = total));
    const note = root.querySelector(".spel-locked-note");
    if (note) {
      note.hidden = false;
      note.textContent = `${HIDDEN.size} more word${HIDDEN.size === 1 ? "" : "s"} appear here when you finish the lessons they're in (or import them from Duolingo on the progress page).`;
    }
  }
  /* ---------------- Overig · Other: imported words the game doesn't have ----------------
     Duolingo / own-list words that aren't game words. Recorded ones come up as single words to
     translate (they can't go into the sentence templates). Ids start with "x-" (own recordings). */
  let OTHER = [];
  function buildOther() {
    const WL = window.LeerNLWords;
    const box = root.querySelector(".spel-overig");
    if (!WL || !box) return;
    const have = new Set();
    [...BASE_WORDS, ...HELPERS].forEach((w) => { have.add(slug(w.nl)); have.add(slug(WL.headword(w.nl))); });
    const seen = new Set();
    OTHER = WL.imported().map((w) => {
      const d = DUO_BY.get(w.nl.trim().toLowerCase());
      const en = WL.cleanEn(w.en || "");
      const id = "x-" + slug(w.nl);
      // curated words: our own English first (then Duolingo's), categories, gloss and note
      const meanings = [...new Set([...(d ? [d.en] : []), ...en.split(/,\s*/).filter(Boolean)])];
      return { id, nl: w.nl.trim(), en: d ? d.en : en, gloss: d && d.gloss, note: d && d.note, cats: d ? [...(d.cats || [])] : [],
        meanings, skill: w.skill || "", source: w.source };
    }).filter((w) => {
      if (!w.meanings.length || w.id === "x-" || seen.has(w.id)) return false;
      seen.add(w.id);
      return !have.has(slug(w.nl)) && !have.has(slug(WL.headword(w.nl)));
    });
    // group per Duolingo skill (duome only keeps the skill's number = its place in the course); own-list words last
    const groups = new Map();
    const key = (w) => (w.source !== "duolingo" ? 1e9 : w.skill || 1e8);
    [...OTHER].sort((a, b) => key(a) - key(b)).forEach((w) => {
      const g = w.source !== "duolingo" ? "Jouw lijst · Your list" : w.skill ? `Duolingo · deel ${w.skill} · part ${w.skill}` : "Duolingo";
      if (!groups.has(g)) groups.set(g, []);
      groups.get(g).push(w);
    });
    box.replaceChildren(...[...groups].map(([name, list]) => {
      const d = document.createElement("details");
      d.className = "card spel-group spel-group--other";
      d.innerHTML = `<summary class="title-medium"><span></span> <span class="en body-medium">— <span class="spel-group-count"></span> / ${list.length}</span></summary><ul class="spel-words"></ul>`;
      d.querySelector("summary > span").textContent = name;
      d.querySelector(".spel-group-count").dataset.lesson = "overig:" + name;
      d.querySelector("ul").append(...list.map((w) => {
        const li = document.createElement("li");
        li.className = "spel-word"; li.dataset.id = w.id; li.dataset.lesson = "overig:" + name;
        li.innerHTML = `<span class="spel-word__text"><b lang="nl"></b> <span class="en"></span></span>
          <button type="button" class="icon-btn icon-btn--sm audio-btn--record state-layer spel-rec">${ICON("mic")}${ICON("stop", "icon icon--stop")}</button>
          <button type="button" class="icon-btn icon-btn--sm icon-btn--tonal state-layer spel-play" disabled>${ICON("face")}</button>`;
        li.querySelector("b").textContent = w.nl;
        li.querySelector(".en").textContent = w.en;
        const k = (w.cats || []).map((c) => DUO.kinds[c]).find(Boolean);
        if (k) li.querySelector(".spel-word__text").append(Object.assign(document.createElement("span"), { className: "spel-kind label-small", textContent: `${k.nl} · ${k.en}`, title: "Past in zinnen · Fits into sentences" }));
        li.querySelector(".spel-rec").setAttribute("aria-label", `Neem op · Record: ${w.nl}`);
        li.querySelector(".spel-play").setAttribute("aria-label", `Luister naar jezelf · Play your recording: ${w.nl}`);
        wireWord(li);
        return li;
      }));
      return d;
    }));
    root.querySelector(".spel-overig-empty").hidden = OTHER.length > 0;
    root.querySelector(".spel-oprogress").hidden = !OTHER.length;
    root.querySelector("#tab-overig .spel-tab__badge").hidden = !OTHER.length;
    root.querySelectorAll(".spel-ototal").forEach((el) => (el.textContent = OTHER.length));
  }
  const otherRecorded = () => OTHER.filter((w) => recs[w.id]);
  function allWords() {
    const words = BASE_WORDS.filter((w) => !HIDDEN.has(w.id)).map((w) => {
      const d = DUO_BY.get(w.nl.toLowerCase());
      return { ...w, cats: [...new Set([...(w.cats || []), ...(d ? d.cats || [] : [])])] };
    });
    // the gender word the learner picked also counts as "their" word
    if (profile.ik && GENDER[profile.ik] && GENDER[profile.ik].cat === "me_gender") {
      const g = words.find((w) => w.nl === GENDER[profile.ik].nl);
      if (g) g.cats.push("me_gender");
    }
    return [...words, ...ME_WORDS, ...OTHER];
  }
  // A plain word in a template is a game word ("ik") or an imported word recorded in Overig ("x-eet").
  const litId = (tok) => { const s = slug(tok); return recs[s] || !recs["x-" + s] ? s : "x-" + s; };
  const litRecorded = (tok) => !!(recs[slug(tok)] || recs["x-" + slug(tok)]);
  function refresh() {
    let n = 0, nOther = 0; const perLesson = {};
    items.forEach((li) => {
      const has = !!recs[li.dataset.id];
      li.classList.toggle("is-recorded", has);
      li.querySelector(".spel-play").disabled = !has;
      if (has && li.dataset.lesson !== "profiel") {
        perLesson[li.dataset.lesson] = (perLesson[li.dataset.lesson] || 0) + 1;
        if (li.dataset.lesson.startsWith("overig:")) nOther++; else n++;
      }
    });
    root.querySelectorAll(".spel-ocount").forEach((el) => (el.textContent = nOther));
    root.querySelectorAll(".spel-count").forEach((el) => (el.textContent = n));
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
      if (!litRecorded(tok.replace(/[.,!?]+$/, ""))) return false;
    }
    return Object.entries(need).every(([cat, keys]) =>
      words.filter((w) => recs[w.id] && (w.cats || []).includes(cat)).length >= keys.size);
  }
  const PROPER = ["name", "place", "day", "me_name", "me_from", "me_born", "me_home"];   // keep the English capital (Monday, Utrecht …)
  // Word-for-word meaning: the word's "gloss" (or its English), lower-case unless it's a name/place.
  function glossOf(w) {
    const g = w.gloss || w.en;
    const keep = g === "I" || /^I /.test(g) || /^[A-Z]/.test(w.nl) || (w.cats || []).some((c) => PROPER.includes(c));
    return keep ? g : g.charAt(0).toLowerCase() + g.slice(1);
  }
  function build(t, words) {
    const index = {}; words.forEach((w) => { if (!index[w.id]) index[w.id] = w; });
    const fill = {}; const used = new Set(); const nlTokens = []; const ids = []; const parts = [];
    t.nl.split(" ").forEach((tok, i) => {
      const m = tok.match(SLOT);
      let w, text, punct;
      if (m) {
        const key = m[1] + m[2];
        if (!fill[key]) {
          fill[key] = pick(words.filter((x) => recs[x.id] && (x.cats || []).includes(m[1]) && !used.has(x.id)));
          used.add(fill[key].id);
        }
        w = fill[key]; text = w.nl; punct = m[3];
      } else {
        text = tok.replace(/[.,!?]+$/, ""); punct = tok.slice(text.length);
        const id = litId(text);
        w = index[id] || { id, nl: text, en: text };
      }
      nlTokens.push(text + punct); ids.push(w.id);
      parts.push({ nl: text, gloss: (t.gloss && t.gloss[i]) || glossOf(w) });
    });
    const cap = (x) => x.charAt(0).toUpperCase() + x.slice(1);
    parts[0].nl = cap(parts[0].nl);
    const fillEn = (x, how = (w) => w.en) => cap(aAn(x.replace(slotRe, (_, c, n) => how(fill[c + n]))));
    const en = fillEn(t.en);
    // Typing mode also accepts a place in Dutch (Nederland) and without "the" (Netherlands).
    const isPlace = (w) => (w.cats || []).includes("place");
    const variants = (x) => [x, fillEn(x, (w) => (isPlace(w) ? w.nl : w.en)), fillEn(x, (w) => (isPlace(w) ? w.en.replace(/^the /i, "") : w.en))];
    const answer = en.split(/\s+/).map((w) => w.replace(/[.,!?]/g, "")).filter(Boolean);
    return { nl: cap(nlTokens.join(" ")), en, answer, ids, parts, personal: !!t.personal,
      alts: [...new Set([t.en, ...(t.alt || [])].flatMap(variants))].filter((x) => x !== en), sep: t.sep || [], note: t.note || "" };
  }

  // One "Overig" word: answer = its first meaning; typing also accepts the other meanings,
  // with or without to/the/a ("to walk" = "walk").
  function buildSingle(w) {
    const primary = w.meanings[0];
    const bare = (m) => m.replace(/^(to|the|a|an)\s+/i, "");
    const alts = [...new Set(w.meanings.flatMap((m) => [m, bare(m)]))].filter((x) => x !== primary);
    return { nl: w.nl.charAt(0).toUpperCase() + w.nl.slice(1), en: primary, answer: primary.split(/\s+/).filter(Boolean), ids: [w.id],
      parts: [{ nl: w.nl, gloss: primary }], personal: false, single: true, alts, sep: [],
      note: w.meanings.length > 1 ? `Ook goed · Also right: ${w.meanings.slice(1).join(", ")}` : "" };
  }

  // English "a" → "an" before a vowel sound (an apple, an owl); not before "you"-sounds (a uniform, a European)
  const aAn = (x) => x.replace(/\b([Aa]) (?=([a-z]+))/g, (m, a, next) => (/^[aeiou]/.test(next) && !/^(uni|use|usu|eu|one|once)/.test(next) ? `${a}n ` : m));

  /* ---------------- typing: forgiving comparison (we're not testing English spelling) ---------------- */
  const ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
    "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"];
  const TENS_EN = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"];
  const enNumber = (n) => n < 20 ? ONES[n] : n < 100 ? TENS_EN[Math.floor(n / 10)] + (n % 10 ? " " + ONES[n % 10] : "")
    : n < 1000 ? ONES[Math.floor(n / 100)] + " hundred" + (n % 100 ? " " + enNumber(n % 100) : "") : String(n);
  const CONTRACTIONS = {
    "i'm": "i am", "you're": "you are", "we're": "we are", "they're": "they are", "he's": "he is", "she's": "she is",
    "it's": "it is", "isn't": "is not", "aren't": "are not", "don't": "do not", "doesn't": "does not", "i've": "i have",
    "haven't": "have not", "hasn't": "has not", "who's": "who is", "where's": "where is", "how's": "how is", "what's": "what is",
  };
  // the same contractions typed without the apostrophe
  const NO_APOSTROPHE = { im: "i am", ive: "i have", youre: "you are", theyre: "they are", dont: "do not", doesnt: "does not",
    isnt: "is not", arent: "are not", havent: "have not", hasnt: "has not" };
  function words_(text) {
    let x = " " + text.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’‘`´]/g, "'") + " ";
    x = x.replace(/[a-z]+'[a-z]+/g, (w) => CONTRACTIONS[w] || w.replace(/'/g, ""));
    x = x.replace(/\d+/g, (d) => " " + enNumber(parseInt(d, 10)) + " ").replace(/\band\b/g, " and ");
    return x.replace(/[^a-z]+/g, " ").trim().split(" ").filter(Boolean)
      .flatMap((w) => (NO_APOSTROPHE[w] || w).split(" "));
  }
  function lev(a, b) {
    const d = Array.from({ length: a.length + 1 }, (_, i) => [i]);
    for (let j = 1; j <= b.length; j++) d[0][j] = j;
    for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) {
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1); // swapped letters
    }
    return d[a.length][b.length];
  }
  const typoOk = (given, want) => lev(given, want) <= (want.length <= 3 ? 0 : want.length <= 6 ? 1 : 2);
  // Dutch (dictation) is stricter: at most one letter off, short words (de/het/en …) must be exact;
  // a missing accent (tweeentwintig) counts as a typo. Digits may be typed as numbers.
  const stripAccents = (x) => x.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  function wordsNl(text) {
    return text.toLowerCase().replace(/[’‘`´]/g, "'").replace(/\d+/g, (d) => " " + dutchNumber(parseInt(d, 10)) + " ")
      .replace(/[.,!?;:"“”()]+/g, " ").trim().split(/\s+/).filter(Boolean);
  }
  const typoOkNl = (g, w) => stripAccents(g) === stripAccents(w) || (w.length > 3 && lev(g, w) <= 1);
  // Word-level alignment. Returns the cost (missing / extra / wrong words) and, per word, what happened:
  // ok · typo (accepted, shown in yellow) · wrong · extra · missing.
  function compare(givenText, wantText, lang = "en") {
    const g = lang === "nl" ? wordsNl(givenText) : words_(givenText);
    const w = lang === "nl" ? wordsNl(wantText) : words_(wantText);
    const near = lang === "nl" ? typoOkNl : typoOk;
    const D = Array.from({ length: g.length + 1 }, (_, i) => Array.from({ length: w.length + 1 }, (_, j) => (i ? (j ? 0 : i) : j)));
    for (let i = 1; i <= g.length; i++) for (let j = 1; j <= w.length; j++)
      D[i][j] = Math.min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (near(g[i - 1], w[j - 1]) ? 0 : 1));
    const ops = [];
    let i = g.length, j = w.length;
    while (i > 0 || j > 0) {
      if (i > 0 && j > 0 && D[i][j] === D[i - 1][j - 1] + (near(g[i - 1], w[j - 1]) ? 0 : 1)) {
        const kind = g[i - 1] === w[j - 1] ? "ok" : near(g[i - 1], w[j - 1]) ? "typo" : "wrong";
        ops.unshift({ kind, given: g[i - 1], want: w[j - 1] }); i--; j--;
      } else if (i > 0 && (j === 0 || D[i][j] === D[i - 1][j] + 1)) { ops.unshift({ kind: "extra", given: g[i - 1] }); i--; }
      else { ops.unshift({ kind: "missing", want: w[j - 1] }); j--; }
    }
    return { cost: D[g.length][w.length], typos: ops.filter((o) => o.kind === "typo"), ops, words: w.length };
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
    tilebox: game.querySelector(".spel-tilebox"), typebox: game.querySelector(".spel-typebox"),
    input: game.querySelector(".spel-input"), hint: root.querySelector(".spel-personal-hint"),
    typeLabel: game.querySelector(".spel-typebox__label"), typeSmall: game.querySelector(".spel-typebox__small"),
  };
  let mode = "tiles";
  const typing = () => mode !== "tiles";
  const LABELS = {
    type: ["Typ de Engelse vertaling · Type the English translation", "(small typos are fine)", "en"],
    dictee: ["Typ wat je hoort, in het Nederlands · Type what you hear, in Dutch", "(one or two small typos are fine)", "nl"],
  };
  function setMode(m) {
    mode = m;
    game.querySelectorAll(".spel-mode__btn").forEach((x) => x.setAttribute("aria-pressed", String(x.dataset.mode === m)));
    els.tilebox.hidden = m !== "tiles"; els.typebox.hidden = !typing();
    if (typing()) {
      const [label, small, lang] = LABELS[m];
      els.typeLabel.textContent = label + " "; els.typeSmall.textContent = small; els.input.lang = lang;
    }
    // dictation: don't show the Dutch before you've answered
    els.showNl.hidden = m === "dictee";
    if (m === "dictee" && round && !round.done) els.nl.hidden = true;
    if (typing() && round && !round.done) els.input.focus();
  }
  game.querySelectorAll(".spel-mode__btn").forEach((b) => b.addEventListener("click", () => setMode(b.dataset.mode)));
  let round = null, right = 0, total = 0, lastNl = "";
  const templates = () => [...BASE_TEMPLATES, ...DUO.templates, ...PROFILE_TEMPLATES.map((t) => ({ ...t, personal: true }))];

  // Which words does a sentence still need? (null = can't be made with this profile at all)
  function missingFor(t, words) {
    const miss = new Set();
    for (const tok of t.nl.split(" ")) {
      const m = tok.match(SLOT);
      if (m) {
        const c = words.filter((w) => (w.cats || []).includes(m[1]));
        if (!c.length) return null;
        if (!c.some((w) => recs[w.id])) miss.add(c[0].nl);
        continue;
      }
      const core = tok.replace(/[.,!?]+$/, "");
      if (HIDDEN.has(slug(core))) return null;          // needs a word that isn't unlocked yet
      if (!litRecorded(core)) miss.add(core.toLowerCase());
    }
    return [...miss];
  }
  function personalHint(words) {
    const opts = PROFILE_TEMPLATES.map((t) => missingFor(t, words)).filter(Boolean);
    if (!ME_WORDS.length || !opts.length || opts.some((m) => !m.length)) { els.hint.hidden = true; return; }
    const best = opts.sort((a, b) => a.length - b.length)[0];
    els.hint.hidden = false;
    els.hint.innerHTML = `${ICON("face")} <span><b>Over jou:</b> record <b class="spel-personal-hint__words" lang="nl"></b> to get sentences about you.</span>
      <button type="button" class="btn btn--text btn--sm state-layer spel-hint-go">${ICON("mic")} Opnemen · Record</button>`;
    els.hint.querySelector(".spel-personal-hint__words").textContent = best.join(", ");
    els.hint.querySelector(".spel-hint-go").addEventListener("click", () => goToWord(best[0]));
  }
  function updateGame() {
    const words = allWords();
    personalHint(words);
    const any = templates().some((t) => playable(t, words)) || otherRecorded().length > 0;
    els.empty.hidden = any; els.play.hidden = !any;
    if (any && !round) newRound(false);
  }
  function newRound(autoplay = true) {
    const words = allWords();
    const ok = templates().filter((t) => playable(t, words));
    const others = otherRecorded();
    if (!ok.length && !others.length) { round = null; updateGame(); return; }
    // recorded "Overig" words: about 1 in 4 rounds (all rounds while no sentence can be made yet)
    const single = others.length && (!ok.length || Math.random() < 0.25);
    const mine = ok.filter((t) => t.personal);
    const poolT = mine.length && Math.random() < 0.4 ? mine : ok;   // ~40% personal sentences when possible
    let r, tries = 0;
    do { r = single ? buildSingle(pick(others)) : build(pick(poolT), words); } while (r.nl === lastNl && ++tries < 8);
    lastNl = r.nl; round = r;
    els.badge.hidden = !r.personal;
    els.next.lastChild.textContent = r.single ? " Volgende · Next" : " Nieuwe zin · New sentence";
    els.nl.hidden = true; els.nl.textContent = r.nl;
    els.feedback.replaceChildren(); els.answer.replaceChildren();
    els.check.hidden = false;
    els.input.value = ""; els.input.disabled = false;
    if (typing() && autoplay) els.input.focus();
    const lower = new Set(r.answer.map((w) => w.toLowerCase()));
    const pool = r.single
      ? [...new Set(OTHER.filter((w) => w.id !== r.ids[0]).map((w) => w.meanings[0]).filter((m) => !/\s/.test(m) && !lower.has(m.toLowerCase())))]
      : [...new Set(BASE_WORDS.flatMap((w) => w.en.split(/\s+/)).filter((w) => !lower.has(w.toLowerCase())))];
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
  els.input.addEventListener("keydown", (e) => {
    if (e.key !== "Enter") return;
    e.preventDefault();
    if (round && round.done) { unlock(); newRound(true); } else els.check.click();
  });
  els.check.addEventListener("click", () => {
    if (!round || round.done) return;
    let ok, typed = "", result = null, tooMany = false;
    if (typing()) {
      typed = els.input.value.trim();
      if (!typed) { api.toast(mode === "dictee" ? "Typ eerst wat je hoort · Type what you hear first." : "Typ eerst je vertaling · Type your translation first."); els.input.focus(); return; }
      if (mode === "dictee") {
        result = compare(typed, round.nl, "nl");
        const allowed = result.words >= 5 ? 2 : 1;
        tooMany = result.cost === 0 && result.typos.length > allowed;
        ok = result.cost === 0 && !tooMany;
      } else {
        result = [round.en, ...round.alts].map((a) => compare(typed, a)).sort((a, b) => a.cost - b.cost || a.typos.length - b.typos.length)[0];
        ok = result.cost === 0;
      }
      els.input.disabled = true;
    } else {
      const given = [...els.answer.children].map((b) => b.textContent.toLowerCase());
      if (!given.length) { api.toast("Tik eerst woorden aan · Tap some words first."); return; }
      ok = given.join(" ") === round.answer.join(" ").toLowerCase();
    }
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
    const body = els.feedback.querySelector(".feedback__body");
    const line = (cls, label, text) => {
      const p = document.createElement("span"); p.className = `${cls} body-medium`;
      p.append(Object.assign(document.createElement("b"), { textContent: label }), document.createTextNode(text));
      body.append(p);
    };
    if (result) body.append(yourAnswer(result, tooMany, ok));
    if (round.single) { if (round.note) body.append(make("span", "body-medium", round.note)); }
    else els.feedback.append(breakdown(round));
  });

  // Your typed answer, word by word: typos in yellow with the right word, wrong/missing words marked.
  function yourAnswer(res, tooMany, ok) {
    const p = make("span", "feedback__typed body-medium");
    p.append(make("b", "", "Jij typte · You typed: "));
    res.ops.forEach((o) => {
      if (o.kind === "ok") p.append(make("span", "ans ans--ok", o.given));
      else if (o.kind === "typo") {
        const m = make("mark", "ans ans--typo", o.given);
        m.title = `typfout · typo → ${o.want}`;
        p.append(m, make("span", "ans__fix", `→ ${o.want}`));
      } else if (o.kind === "wrong") p.append(make("span", "ans ans--wrong", o.given), make("span", "ans__fix", `→ ${o.want}`));
      else if (o.kind === "extra") p.append(make("s", "ans ans--extra", o.given));
      else p.append(make("span", "ans ans--missing", o.want));
      p.append(" ");
    });
    if (res.typos.length && (ok || tooMany)) {
      const n = res.typos.length;
      p.append(make("span", "feedback__typonote", tooMany
        ? `Te veel typfouten (${n}) · Too many typos — check the yellow words.`
        : n === 1 ? "Kleine typfout · Small typo — still right!" : `${n} kleine typfouten · ${n} small typos — still right!`));
    }
    return p;
  }

  /* ---------------- zinsontleding: word for word ---------------- */
  const make = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  function breakdown(r) {
    const box = make("div", "ontleding");
    const title = make("p", "label-large ontleding__title");
    title.innerHTML = `${ICON("translate")} <span><span lang="nl">Woord voor woord</span> · Word for word</span>`;
    const wrap = make("div", "ontleding__wrap");
    const row = make("ol", "ontleding__row");
    r.parts.forEach((p) => {
      const li = make("li", "ontleding__w");
      const nlEl = make("b", "", p.nl); nlEl.lang = "nl";
      li.append(nlEl, make("span", "", p.gloss));
      row.append(li);
    });
    wrap.append(row); box.append(title, wrap);
    // separable verbs: [first index, second index, infinitive, English], e.g. Ik druk een foto af → afdrukken
    r.sep.forEach(([a, b, inf, en], k) => {
      [a, b].forEach((i) => { row.children[i].classList.add("is-sep"); row.children[i].dataset.sep = k; });
      const p = make("p", "ontleding__sep body-medium");
      const pair = make("b", "", `${r.parts[a].nl.toLowerCase()} … ${r.parts[b].nl.toLowerCase()}`); pair.lang = "nl";
      const infEl = make("b", "", inf); infEl.lang = "nl";
      p.append(pair, " = ", infEl, ` · ${en} — `, make("span", "en", "one verb in two parts"));
      const together = r.parts.filter((_, i) => i !== b).map((x, i) => (i === a ? (a === 0 ? inf.charAt(0).toUpperCase() + inf.slice(1) : inf) : x.nl));
      const q = make("p", "ontleding__together body-medium");
      const t = make("span", "", together.join(" ")); t.lang = "nl";
      q.append(make("b", "", "Samen · Together: "), t);
      box.append(p, q);
    });
    if (r.note) box.append(make("p", "ontleding__note body-medium", r.note));
    requestAnimationFrame(() => drawLinks(wrap));
    return box;
  }
  // Draw a line under the two parts of a separable verb (across lines when the row wraps).
  function drawLinks(wrap) {
    const old = wrap.querySelector("svg"); if (old) old.remove();
    const groups = {};
    wrap.querySelectorAll(".is-sep").forEach((li) => (groups[li.dataset.sep] = groups[li.dataset.sep] || []).push(li));
    if (!Object.keys(groups).length) return;
    const NS = "http://www.w3.org/2000/svg";
    const base = wrap.getBoundingClientRect();
    const svg = document.createElementNS(NS, "svg");
    svg.setAttribute("class", "ontleding__links"); svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("viewBox", `0 0 ${base.width} ${base.height}`);
    svg.setAttribute("width", base.width); svg.setAttribute("height", base.height);
    Object.values(groups).forEach(([a, b]) => {
      if (!b) return;
      const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect(), d = 7;
      const xa = ra.left + ra.width / 2 - base.left, xb = rb.left + rb.width / 2 - base.left;
      const ya = ra.bottom - base.top + 1, yb = rb.bottom - base.top + 1;
      const path = Math.abs(ra.top - rb.top) < 4
        ? `M${xa} ${ya} v${d} H${xb} v${-d}`
        : `M${xa} ${ya} v${d} H${base.width - 2} M2 ${yb + d} H${xb} v${-d}`;
      const pe = document.createElementNS(NS, "path"); pe.setAttribute("d", path); svg.append(pe);
    });
    wrap.append(svg);
  }
  let resizeT = 0;
  window.addEventListener("resize", () => { clearTimeout(resizeT); resizeT = setTimeout(() => root.querySelectorAll(".ontleding__wrap").forEach(drawLinks), 120); });

  /* ---------------- tabs: Spelen · Woorden · Over jou ---------------- */
  const TABS = ["spelen", "opnemen", "overig", "profiel"];
  const tabBtns = [...root.querySelectorAll(".spel-tab")];
  function showTab(name, { focus = false, scroll = true, remember = true } = {}) {
    if (!TABS.includes(name)) return;
    tabBtns.forEach((b) => {
      const on = b.dataset.tab === name;
      b.setAttribute("aria-selected", String(on)); b.tabIndex = on ? 0 : -1;
      if (on && focus) b.focus();
    });
    TABS.forEach((t) => (root.querySelector(`#panel-${t}`).hidden = t !== name));
    if (remember) { try { history.replaceState(null, "", `#${name}`); } catch {} }
    const bar = root.querySelector(".spel-tabs");
    if (scroll && bar.getBoundingClientRect().top < 0) bar.scrollIntoView({ block: "start" });
  }
  tabBtns.forEach((b, i) => {
    b.addEventListener("click", () => showTab(b.dataset.tab));
    b.addEventListener("keydown", (e) => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (step) { e.preventDefault(); showTab(tabBtns[(i + step + tabBtns.length) % tabBtns.length].dataset.tab, { focus: true }); }
    });
  });
  root.addEventListener("click", (e) => {
    const go = e.target.closest("[data-goto-tab]");
    if (go) showTab(go.dataset.gotoTab);
  });
  // Jump to a word that still has to be recorded (from the "Over jou" hint).
  function goToWord(word) {
    const id = slug(word);
    const li = root.querySelector(`.spel-word[data-id="${id}"], .spel-word[data-id="me-${id}"]`);
    if (!li) { showTab("opnemen"); return; }
    showTab(li.closest("#panel-profiel") ? "profiel" : "opnemen", { scroll: false });
    const group = li.closest("details"); if (group) group.open = true;
    li.scrollIntoView({ block: "center", behavior: "smooth" });
    li.classList.remove("is-flash"); void li.offsetWidth; li.classList.add("is-flash");
  }
  // Word groups: finished ones folded shut, the first unfinished one open.
  function foldGroups() {
    let opened = false;
    root.querySelectorAll(".spel-group").forEach((g) => {
      const all = g.querySelectorAll(".spel-word").length, done = g.querySelectorAll(".spel-word.is-recorded").length;
      g.open = !opened && done < all;
      if (g.open) opened = true;
    });
  }
  function initTabs() {
    foldGroups();
    const fromHash = location.hash.slice(1);
    if (TABS.includes(fromHash)) showTab(fromHash, { scroll: false });
    else showTab(els.play.hidden ? "opnemen" : "spelen", { scroll: false, remember: false });
  }
  window.addEventListener("hashchange", () => { const h = location.hash.slice(1); if (TABS.includes(h)) showTab(h, { scroll: false }); });

  /* ---------------- boot ---------------- */
  const boot = () => { applyUnlocks(); buildOther(); renderProfile(); initTabs(); };
  if (window.indexedDB) Promise.resolve(window.LeerNL && window.LeerNL.migrated).catch(() => {}).then(() => store.all()).then((all) => { recs = all; boot(); }).catch(boot);
  else boot();
})();
