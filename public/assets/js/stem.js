/* ==========================================================================
   Stem · Your voice — shared by the Zinnenmixer (spel.js) and the lessons (lesson.js).
   Recordings of Zinnenmixer words live in IndexedDB "leernl-zinnenmixer" (store "words",
   key = word id, value { sampleRate, data: Float32Array }) — the same store the .leernl
   progress file carries as opnames/. Nothing is uploaded.

   Playback uses a normal <audio> element with a generated WAV file (not Web Audio output):
   iPhones mute Web Audio when the silent switch is on, and phones only allow sound that
   starts from a tap (unlock() inside the first tap).
   ========================================================================== */
window.LeerNLStem = (() => {
  "use strict";
  const api = () => window.LeerNL || { rate: () => 1, toast: () => {}, stop: () => {} };

  /* ---------------- storage (IndexedDB) ---------------- */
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
    get: async (id) => {
      const d = await db();
      return new Promise((res) => {
        const g = d.transaction("words").objectStore("words").get(id);
        g.onsuccess = () => res(g.result || null); g.onerror = () => res(null);
      });
    },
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

  /* ---------------- audio: decode/trim with Web Audio, PLAY with <audio> + WAV ---------------- */
  let ctx = null;
  const audioCtx = () => (ctx = ctx || new (window.AudioContext || window.webkitAudioContext)());
  const player = new Audio();
  player.preload = "auto";
  let lastUrl = null;
  let playId = 0;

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
  // Plays a URL on the shared element. Resolves true when it ended, false when it was
  // stopped/replaced or couldn't play (missing file → rejects with "missing" when asked).
  function playUrl(url, { rejectMissing = false } = {}) {
    api().stop();
    player.pause();
    const me = ++playId;
    return new Promise((resolve, reject) => {
      player.onended = () => resolve(me === playId);
      player.onerror = () => (rejectMissing ? reject(new Error("missing")) : resolve(false));
      player.src = url;
      player.defaultPlaybackRate = player.playbackRate = api().rate();
      player.preservesPitch = true;
      player.play().catch((e) => {
        if (me !== playId) return resolve(false);
        if (rejectMissing && player.error) return reject(new Error("missing"));
        if (e && e.name === "AbortError") return resolve(false);
        api().toast("Afspelen lukt niet · Couldn't play — tap the button again.");
        resolve(false);
      });
    });
  }
  function playSamples(samples, sr) {
    if (lastUrl) URL.revokeObjectURL(lastUrl);
    lastUrl = URL.createObjectURL(wav(samples, sr));
    return playUrl(lastUrl);
  }
  function stop() { playId++; player.pause(); }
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

  /* ---------------- recording ----------------
     record(key, ui): one recording at a time. Tapping the same key again stops it (with a short
     tail so word endings aren't cut off); it also stops by itself after ~0.7 s of quiet once
     speech was heard, or after 5 s. ui = { start(), finishing(), end(), done(clip) } —
     end() always runs (reset the button), done() only with a usable clip. */
  const canRecord = !!(window.isSecureContext && navigator.mediaDevices && window.MediaRecorder && window.indexedDB);
  let active = null;

  async function record(key, ui = {}) {
    unlock(); // inside the tap, before anything async
    if (!canRecord) { api().toast("Opnemen werkt alleen via https · Recording needs https."); return; }
    if (active && active.key === key) { finish(); return; }
    if (active) finish(true);
    let stream;
    try { stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } }); }
    catch { api().toast("Geen microfoon · No microphone access."); return; }
    const chunks = [];
    const rec = new MediaRecorder(stream);
    const a = { key, rec, ui, stopping: false, timer: 0 };
    rec.ondataavailable = (e) => e.data && e.data.size && chunks.push(e.data);
    rec.onstop = async () => {
      stream.getTracks().forEach((t) => t.stop());
      clearTimeout(a.timer);
      if (active === a) active = null;
      ui.end && ui.end();
      try {
        const raw = await new Blob(chunks, { type: rec.mimeType || "" }).arrayBuffer();
        const clip = trim(await decode(raw));
        if (!clip) { api().toast("Ik hoorde niets · I didn't hear anything — try again, a bit closer to the mic."); return; }
        ui.done && await ui.done(clip);
      } catch { api().toast("Opname mislukt · Recording failed — try again."); }
    };
    rec.start();
    ui.start && ui.start();
    active = a;
    a.timer = setTimeout(() => finish(true), 5000);
    watchSilence(stream, a);
  }

  // Stop recording. A tap keeps recording a little longer so word endings aren't cut off;
  // the automatic stop already has silence at the end, so it stops right away.
  const TAIL_MS = 600;
  function finish(now = false) {
    const a = active;
    if (!a || a.stopping) return;
    a.stopping = true;
    a.ui.finishing && a.ui.finishing();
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

  return { store, canRecord, unlock, playUrl, playSamples, playClips, stop, record, finish,
    isRecording: (key) => !!(active && active.key === key) };
})();
