/* ==========================================================================
   Opnamestudio (/debug#studio) — record the site's audio in the browser, line by line.
   - Raw microphone: echo cancellation, noise suppression and auto gain OFF (checked with
     track.getSettings(); if the browser or the system still processes, show how to turn it off).
   - Every session starts with a 5 s silent take = the noise profile for noise reduction later.
   - A take stops by itself after ~0.8 s of silence (like the rest of the site) and plays back.
   - Raw PCM (no lossy MediaRecorder codec), trimmed to 100 ms before/after the voice.
   - Stored in this browser (IndexedDB "leernl-studio") until exported as a zip:
       manifest.json · stilte/<session>.wav · audio/<group>/<slug>.nl.wav (Dutch) | <slug>.wav (accent)
     tools/audio/import_studio.py turns the zip into the site's mp3 files.
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".studio");
  if (!root) return;
  const api = window.LeerNL || { toast: (m) => alert(m) };
  const F = window.LeerNLFormat;
  const GROUPS = JSON.parse(root.dataset.studio || "[]");
  const $ = (s) => root.querySelector(s);
  const PAD = 0.1;              // seconds kept before and after the voice
  const QUIET_STOP = 0.8;       // seconds of silence that end a take
  const MAX_TAKE = 15;          // seconds (longest lesson lines)
  const NO_VOICE = 6;           // seconds without speech → stop, "didn't hear anything"
  const SILENCE_LEN = 5;        // seconds for the noise profile

  if (!(window.isSecureContext && navigator.mediaDevices && navigator.mediaDevices.getUserMedia && F)) {
    $(".studio-unsupported").hidden = false;
    root.querySelectorAll("button").forEach((b) => (b.disabled = true));
    return;
  }

  /* ---------------- storage (IndexedDB) ---------------- */
  let dbp = null;
  const db = () => dbp || (dbp = new Promise((res, rej) => {
    const r = indexedDB.open("leernl-studio", 1);
    r.onupgradeneeded = () => { r.result.createObjectStore("takes"); r.result.createObjectStore("sessions"); };
    r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error);
  }));
  const tx = async (store, mode, fn) => {
    const d = await db();
    return new Promise((res, rej) => { const t = d.transaction(store, mode); const out = fn(t.objectStore(store)); t.oncomplete = () => res(out && out.result); t.onerror = () => rej(t.error); });
  };
  const put = (store, key, v) => tx(store, "readwrite", (s) => s.put(v, key));
  const del = (store, key) => tx(store, "readwrite", (s) => s.delete(key));
  const clearAll = async () => { await tx("takes", "readwrite", (s) => s.clear()); await tx("sessions", "readwrite", (s) => s.clear()); };
  async function all(store) {
    const d = await db();
    return new Promise((res) => {
      const out = {}; const c = d.transaction(store).objectStore(store).openCursor();
      c.onsuccess = () => { const cur = c.result; if (cur) { out[cur.key] = cur.value; cur.continue(); } else res(out); };
      c.onerror = () => res(out);
    });
  }

  /* ---------------- helpers ---------------- */
  const dB = (x) => (x > 0 ? 20 * Math.log10(x) : -120);
  const fmtDb = (x) => `${Math.round(dB(x))} dB`;
  const rmsFrames = (data, sr, ms = 10) => {
    const n = Math.max(1, Math.round(sr * ms / 1000)), out = [];
    for (let i = 0; i < data.length; i += n) { let s = 0; const e = Math.min(data.length, i + n); for (let j = i; j < e; j++) s += data[j] * data[j]; out.push(Math.sqrt(s / (e - i))); }
    return { frames: out, hop: n };
  };
  const median = (a) => { const b = [...a].sort((x, y) => x - y); return b[Math.floor(b.length / 2)] || 0; };
  const fileOf = (variant, group, slug) => `audio/${group}/${slug}${variant === "native" ? ".nl" : ""}.wav`;
  const keyOf = (variant, group, slug) => `${variant}/${group}/${slug}`;
  /* Is this take already on the site? Only when it was exported (sent to Claude) AND the site's file is newer than
     that export — a take that was never exported always stays in the zip, also when the site was updated in
     between (re-records, redo's). Takes from before this rule (no `exported` field) use their recording time. */
  const onSite = (t, mtime) => !!mtime && (t.exported === undefined ? mtime * 1000 > t.at : !!t.exported && mtime * 1000 > t.exported);
  // the site file's time for a take (0 = not on the site), from the studio's line list
  const siteTime = (t) => { for (const g of GROUPS) { if (g.id === "redo") continue; if (g.id !== t.group) continue; const l = g.lines.find((x) => x[0] === t.variant && x[1] === t.slug); return l ? l[3] || 0 : 0; } return 0; };
  const msg = (text, kind = "") => { const m = $(".studio-msg"); m.textContent = text; m.dataset.kind = kind; };

  /* ---------------- playback: <audio> + WAV (works on phones and with the silent switch) ---------------- */
  const player = new Audio();
  let lastUrl = null;
  function play(clip) {
    if (lastUrl) URL.revokeObjectURL(lastUrl);
    // only for listening: bring the peak up to -1 dB (the stored take stays raw)
    let peak = 0; for (const v of clip.data) peak = Math.max(peak, Math.abs(v));
    const g = peak > 0 ? Math.min(20, 0.89 / peak) : 1;
    const data = g === 1 ? clip.data : clip.data.map((v) => v * g);
    lastUrl = URL.createObjectURL(new Blob([F.toWav({ sampleRate: clip.sampleRate, data })], { type: "audio/wav" }));
    player.src = lastUrl;
    return player.play().catch(() => {});
  }
  const unlockAudio = () => { try { player.muted = true; player.src = "data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA="; player.play().catch(() => {}).finally(() => { player.muted = false; }); } catch {} };

  /* ---------------- microphone ---------------- */
  let stream = null, ctx = null, settings = null, deviceLabel = "";
  const RAW = { echoCancellation: false, noiseSuppression: false, autoGainControl: false, channelCount: 1 };
  async function micOn(deviceId) {
    if (stream) stream.getTracks().forEach((t) => t.stop());
    try {
      stream = await navigator.mediaDevices.getUserMedia({ audio: deviceId ? { ...RAW, deviceId: { exact: deviceId } } : RAW });
    } catch {
      api.toast("Geen microfoon · No microphone access — allow it in the address bar.");
      return false;
    }
    const track = stream.getAudioTracks()[0];
    settings = track.getSettings ? track.getSettings() : {};
    deviceLabel = track.label || "";
    ctx = ctx || new (window.AudioContext || window.webkitAudioContext)();
    await ctx.resume();
    await fillDevices(settings.deviceId);
    showChecks();
    $(".studio-silence-go").disabled = false;
    updateRecBtn();
    return true;
  }
  async function fillDevices(current) {
    const sel = $(".studio-device");
    const devs = (await navigator.mediaDevices.enumerateDevices()).filter((d) => d.kind === "audioinput");
    sel.replaceChildren(...devs.map((d, i) => { const o = document.createElement("option"); o.value = d.deviceId; o.textContent = d.label || `Microfoon ${i + 1}`; o.selected = d.deviceId === current; return o; }));
    sel.closest(".studio-field").hidden = devs.length < 2;
  }
  $(".studio-device").addEventListener("change", (e) => { session = null; silenceState(); micOn(e.target.value); });
  $(".studio-mic-on").addEventListener("click", () => { unlockAudio(); micOn(); });

  // Which browser / system? Only for showing the right instructions.
  const UA = navigator.userAgent;
  const BROWSER = /Edg\//.test(UA) ? "edge" : /Firefox\//.test(UA) ? "firefox" : /Chrome\//.test(UA) ? "chrome" : /Safari\//.test(UA) ? "safari" : "other";
  const OS = /iPhone|iPad|iPod/.test(UA) || (/Macintosh/.test(UA) && navigator.maxTouchPoints > 1) ? "ios" : /Android/.test(UA) ? "android" : /Mac OS X|Macintosh/.test(UA) ? "mac" : /Windows/.test(UA) ? "windows" : "linux";
  const CHECKS = [["noiseSuppression", "Ruisonderdrukking · Noise suppression"], ["echoCancellation", "Echo-onderdrukking · Echo cancellation"], ["autoGainControl", "Automatisch volume · Automatic volume"]];
  function showChecks() {
    const ul = $(".studio-checks"); ul.hidden = false; ul.replaceChildren();
    let problem = false, unknown = false;
    CHECKS.forEach(([k, label]) => {
      const v = settings[k], li = document.createElement("li");
      li.className = v === false ? "is-ok" : v === true ? "is-bad" : "is-unknown";
      li.textContent = `${label}: ${v === false ? "uit · off ✓" : v === true ? "AAN · still ON" : "onbekend · the browser doesn't say"}`;
      if (v === true) problem = true; if (v === undefined) unknown = true;
      ul.append(li);
    });
    const info = document.createElement("li"); info.className = "is-info";
    info.textContent = `${deviceLabel || "Microfoon"} · ${settings.sampleRate || ctx.sampleRate} Hz`;
    ul.append(info);
    help(problem, unknown);
  }
  // Browser- and system-specific help. The browser part only shows when the browser reports processing (or won't say).
  function help(problem, unknown) {
    const box = $(".studio-help");
    const b = {
      chrome: "Chrome normally turns processing off when the site asks. If it still shows ON: close other tabs or apps that use the microphone (they can share one processed stream), then turn the microphone off and on again here.",
      edge: "Edge normally turns processing off when the site asks. If it still shows ON: close other tabs or apps that use the microphone, then turn the microphone off and on again here.",
      firefox: "In Firefox, type about:config in the address bar, accept the warning, and set these to false: media.getusermedia.noise_enabled, media.getusermedia.aec_enabled and media.getusermedia.agc_enabled. Then reload this page.",
      safari: "Safari doesn't always let a site switch processing off. For recording sessions, Chrome or Firefox is more reliable.",
      other: "This browser may not let a site switch processing off. For recording sessions, use Chrome or Firefox.",
    };
    const os = {
      mac: "Mac: while the microphone is on, open Control Centre → Mic Mode and choose Standard (not Voice Isolation or Wide Spectrum).",
      windows: "Windows: Settings → System → Sound → your microphone → turn Audio enhancements off (and Voice clarity / Studio Effects if you see them). Some laptops also have their own app for this (Realtek, Dolby, MaxxAudio).",
      ios: "iPhone/iPad: Control Centre → Mic Mode → Standard while recording. Phones still process the microphone a bit — a computer gives cleaner recordings.",
      android: "Android phones often process the microphone no matter what the browser asks — a computer gives cleaner recordings.",
      linux: "Linux: check that no noise-cancelling filter (e.g. an EasyEffects or PipeWire noise suppression module) is set on the microphone.",
    };
    const parts = [];
    if (problem || unknown) parts.push(`<p class="body-medium"><b>${problem ? "De browser bewerkt het geluid nog · The browser still processes the sound." : "De browser zegt niet of hij het geluid bewerkt · The browser doesn't say whether it processes the sound."}</b> ${b[BROWSER]}</p>`);
    parts.push(`<details${problem ? " open" : ""}><summary class="label-large">Ook je systeem kan het geluid bewerken · Your system can process the sound too</summary><p class="body-medium">${os[OS]}</p></details>`);
    box.innerHTML = parts.join("");
    box.hidden = false;
  }

  /* ---------------- raw recorder (ScriptProcessor: plain PCM, no codec) ---------------- */
  let rec = null;   // { chunks, node, src, onFrame, done }
  function startRaw(onFrame) {
    const src = ctx.createMediaStreamSource(stream);
    const node = (ctx.createScriptProcessor || ctx.createJavaScriptNode).call(ctx, 1024, 1, 1);
    const chunks = [];
    const mute = ctx.createGain(); mute.gain.value = 0;     // keep the node running without hearing yourself
    node.onaudioprocess = (e) => { const d = new Float32Array(e.inputBuffer.getChannelData(0)); chunks.push(d); onFrame && onFrame(d); };
    src.connect(node); node.connect(mute); mute.connect(ctx.destination);
    rec = { chunks, node, src, mute };
    return rec;
  }
  function stopRaw() {
    if (!rec) return null;
    const { chunks, node, src, mute } = rec; rec = null;
    try { src.disconnect(); node.disconnect(); mute.disconnect(); } catch {}
    node.onaudioprocess = null;
    const n = chunks.reduce((a, c) => a + c.length, 0), data = new Float32Array(n);
    let o = 0; chunks.forEach((c) => { data.set(c, o); o += c.length; });
    return { sampleRate: ctx.sampleRate, data };
  }
  const frameRms = (d) => { let s = 0; for (const v of d) s += v * v; return Math.sqrt(s / d.length); };
  const meter = (rms) => { $(".studio-meter span").style.setProperty("--level", String(Math.max(0, Math.min(1, (dB(rms) + 60) / 60)))); };

  /* ---------------- 2 · silent take ---------------- */
  let session = null;   // { id, floor, sampleRate }
  function silenceState() {
    const el = $(".studio-silence-state");
    el.textContent = session ? `✓ Ruisprofiel · Noise profile: ${fmtDb(session.floor)} (${new Date(session.at).toLocaleTimeString()})` : "Nog niet · Not yet — needed once per session";
    el.dataset.kind = session ? "ok" : "";
    updateRecBtn();
  }
  $(".studio-silence-go").addEventListener("click", async () => {
    if (!stream || rec) return;
    unlockAudio();
    const btn = $(".studio-silence-go"); btn.disabled = true;
    const el = $(".studio-silence-state");
    startRaw((d) => meter(frameRms(d)));
    for (let s = SILENCE_LEN; s > 0; s--) { el.textContent = `Stil zijn… · Stay quiet… ${s}`; await new Promise((r) => setTimeout(r, 1000)); }
    const clip = stopRaw(); meter(0); btn.disabled = false;
    // drop the first 0.3 s (button click), then check that it really was quiet
    const cut = Math.round(clip.sampleRate * 0.3);
    const quiet = { sampleRate: clip.sampleRate, data: clip.data.slice(cut) };
    const { frames } = rmsFrames(quiet.data, quiet.sampleRate, 20);
    const floor = median(frames), loudest = Math.max(...frames);
    if (dB(loudest) - dB(floor) > 18) { el.textContent = "Er was geluid te horen · There was a sound (talking, a bump?) — try again."; el.dataset.kind = "bad"; return; }
    const id = new Date().toISOString().replace(/[:.]/g, "-");
    session = { id, floor, at: Date.now(), sampleRate: quiet.sampleRate, device: deviceLabel, settings: { ...settings } };
    await put("sessions", id, { ...session, clip: quiet });
    silenceState();
    if (dB(floor) > -45) msg(`Let op: de ruimte is vrij lawaaiig (${fmtDb(floor)}) · The room is fairly noisy — noise reduction will help, but quieter is better.`, "warn");
  });

  /* ---------------- 3 · recording lines ---------------- */
  let takes = {};          // key → take (from IndexedDB)
  let list = [], pos = 0;
  const groupSel = $(".studio-group"), variantSel = $(".studio-variant"), missingBox = $(".studio-missing");
  function fillOptions() {
    const keep = groupSel.value;
    groupSel.replaceChildren(...GROUPS.map((g) => {
      const o = document.createElement("option"); o.value = g.id;
      const todo = g.lines.filter((l) => !l[3]).length;
      o.textContent = `${g.title}${todo ? ` — ${todo} ontbreekt · missing` : " ✓"}`;
      return o;
    }));
    if (keep && GROUPS.some((g) => g.id === keep)) groupSel.value = keep;
  }
  /* "Opnieuw opnemen · Redo": lines marked for a retake on /debug › Controleren (review.js). Each line keeps its
     real set as 5th element, so the take is saved under the right file name. */
  function refreshRedo() {
    const R = window.LeerNLReview ? window.LeerNLReview.redo() : [];
    const i = GROUPS.findIndex((g) => g.id === "redo");
    if (i >= 0) GROUPS.splice(i, 1);
    if (R.length) {
      const lines = R.map((r) => {
        const src = (GROUPS.find((g) => g.id === r.group) || { lines: [] }).lines.find((l) => l[0] === r.variant && l[1] === r.slug);
        return [r.variant, r.slug, r.text, src ? src[3] : 1, r.group];
      });
      GROUPS.unshift({ id: "redo", title: "Opnieuw opnemen · Redo (marked on Controleren)", lines });
    }
    fillOptions();
  }
  fillOptions();
  const firstTodo = GROUPS.find((g) => g.lines.some((l) => !l[3])); if (firstTodo) groupSel.value = firstTodo.id;
  // the Redo set ignores "only missing": its lines are on the site, that's the point
  const linesOf = (g) => g.lines.filter((l) => l[0] === variantSel.value && (g.id === "redo" || !missingBox.checked || !l[3]));
  // recorded in this browser but not on the site yet: a take for a missing line, or a take newer than the site's file
  const pendingTake = (l, grp) => { const t = takes[keyOf(l[0], l[4] || grp, l[1])]; return !!t && !onSite(t, l[3]); };
  // start: undefined = first line without a take · "first" · "last"
  function buildList(start) {
    const g = GROUPS.find((x) => x.id === groupSel.value);
    list = g ? linesOf(g).map(([variant, slug, text, exists, real]) => ({ group: real || g.id, variant, slug, text, exists: !!exists, mtime: exists || 0 })) : [];
    if (start === "keep") pos = Math.min(pos, Math.max(0, list.length - 1));
    else if (start === "first") pos = 0;
    else if (start === "last") pos = Math.max(0, list.length - 1);
    else { pos = list.findIndex((l) => !takes[keyOf(l.variant, l.group, l.slug)]); if (pos < 0) pos = 0; }
    renderReel();
    syncBubbles();
    show();
  }
  // The set before/after the current one (in dropdown order) that has lines with the current voice/filter.
  function neighbourGroup(dir) {
    const i = GROUPS.findIndex((x) => x.id === groupSel.value);
    for (let j = i + dir; j >= 0 && j < GROUPS.length; j += dir) if (linesOf(GROUPS[j]).length) return GROUPS[j];
    return null;
  }
  function goNext() {
    if (take) return;
    if (pos < list.length - 1) { pos++; show(); return; }
    const g = neighbourGroup(1); if (!g) return;
    groupSel.value = g.id; buildList("first");
    msg(`Volgende set · Next set: ${g.title}`, "ok");
  }
  function goPrev() {
    if (take) return;
    if (pos > 0) { pos--; show(); return; }
    const g = neighbourGroup(-1); if (!g) return;
    groupSel.value = g.id; buildList("last");
    msg(`Vorige set · Previous set: ${g.title}`, "ok");
  }

  /* ---------------- bubbles: group picker, voice segments, "only missing" chip (they drive the hidden controls) ---------------- */
  const pill = $(".studio-pill--group"), menu = $(".studio-menu");
  // "Op tijd! · Schiphol: airport …" → "Schiphol" · "1.3 Maan – man" stays · "Uitspraak · Pronunciation page …" → "Uitspraak"
  const shortTitle = (t) => (t.startsWith("Op tijd! · ") ? t.slice(11) : t).split(" · ")[0].split(":")[0].replace(/ \(.*\)$/, "");
  const todoOf = (g) => g.id === "redo" ? g.lines.filter((l) => l[0] === variantSel.value).length : g.lines.filter((l) => l[0] === variantSel.value && !l[3]).length;
  const recOf = (g) => g.lines.filter((l) => l[0] === variantSel.value && (g.id === "redo" || !l[3]) && pendingTake(l, g.id)).length;
  const allPending = () => GROUPS.filter((g) => g.id !== "redo").reduce((n, g) => n + g.lines.filter((l) => pendingTake(l, g.id)).length, 0);
  function syncBubbles() {
    const g = GROUPS.find((x) => x.id === groupSel.value);
    if (pill && g) {
      pill.querySelector(".studio-pill__value").textContent = g.title;
      const n = todoOf(g), r = recOf(g), b = pill.querySelector(".studio-pill__badge");
      b.textContent = !n ? "✓ compleet · done" : r ? `${r} / ${n} opgenomen · recorded` : g.id === "redo" ? `${n} opnieuw · to redo` : `${n} ontbreekt · missing`;
      b.title = r ? "Opgenomen in deze browser, nog niet op de site · Recorded in this browser, not on the site yet" : "";
      b.classList.toggle("is-done", !n); b.classList.toggle("is-pending", !!r);
    }
    const sum = $(".studio-summary"), tot = allPending();
    if (sum) {
      sum.hidden = !tot;
      sum.textContent = `${tot} regel${tot === 1 ? "" : "s"} opgenomen in deze browser, nog niet op de site · ${tot} line${tot === 1 ? "" : "s"} recorded here, not on the site yet — exporteer de zip en stuur hem naar Claude · export the zip and send it to Claude.`;
    }
    root.querySelectorAll(".studio-seg__btn").forEach((b) => b.setAttribute("aria-checked", String(b.dataset.variant === variantSel.value)));
    const chip = $(".studio-missing-chip"); if (chip) chip.setAttribute("aria-pressed", String(missingBox.checked));
  }
  function openMenu(on) {
    if (!menu) return;
    menu.hidden = !on; pill.setAttribute("aria-expanded", String(on));
    if (!on) return;
    const section = (id) => id === "redo" ? "Opnieuw · Redo" : /^t(\d+)-/.test(id) ? `Thema ${id.match(/^t(\d+)-/)[1]}` : /^h\d/.test(id) ? "Herhaling · Review"
      : ["station", "schiphol", "metro", "tram", "bus"].includes(id) ? "Op tijd!" : "Algemeen · General";
    let last = null;
    menu.replaceChildren(...GROUPS.flatMap((g) => {
      const sec = section(g.id), out = [];
      if (sec !== last) { last = sec; out.push(Object.assign(document.createElement("p"), { className: "studio-menu__head label-large", textContent: sec })); }
      const b = document.createElement("button"), n = todoOf(g);
      b.type = "button"; b.className = "studio-bubble state-layer" + (g.id === groupSel.value ? " is-selected" : "") + (n ? "" : " is-done");
      b.dataset.group = g.id;
      const t = document.createElement("span"); t.className = "studio-bubble__title"; t.textContent = shortTitle(g.title);
      const r = recOf(g);
      const c = document.createElement("span"); c.className = "studio-bubble__count label-small" + (r ? " is-pending" : ""); c.textContent = !n ? "✓" : r ? `${r}/${n}` : String(n);
      b.title = g.title; b.append(t, c); out.push(b); return out;
    }));
    const sel = menu.querySelector(".is-selected"); if (sel) { sel.scrollIntoView({ block: "nearest" }); sel.focus(); }
  }
  if (pill) {
    pill.addEventListener("click", (e) => { e.stopPropagation(); openMenu(menu.hidden); });
    menu.addEventListener("click", (e) => {
      const b = e.target.closest(".studio-bubble"); if (!b) return;
      groupSel.value = b.dataset.group; openMenu(false); pill.focus(); buildList();
    });
    document.addEventListener("click", (e) => { if (!menu.hidden && !e.target.closest(".studio-picker")) openMenu(false); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !menu.hidden) { openMenu(false); pill.focus(); } }, true);
  }
  root.querySelectorAll(".studio-seg__btn").forEach((b) => b.addEventListener("click", () => {
    if (variantSel.value === b.dataset.variant) return;
    variantSel.value = b.dataset.variant; buildList();
  }));
  window.addEventListener("leernl-review", () => {
    if (typeof renderTakes === "function" && $(".studio-takes")) renderTakes(); const was = groupSel.value; refreshRedo(); if (list.length || was === "redo") buildList(was === "redo" ? undefined : "keep"); });
  document.addEventListener("click", (e) => {
    if (!e.target.closest("[data-to-studio]")) return;
    refreshRedo(); if (GROUPS.some((g) => g.id === "redo")) { groupSel.value = "redo"; buildList(); }
  });
  const missChip = $(".studio-missing-chip");
  if (missChip) missChip.addEventListener("click", () => { missingBox.checked = !missingBox.checked; buildList(); });
  /* Carousel: every line of the list in a column; the current one sits in the middle, big. Tap a line above or
     below to go there. It moves on by itself after a good take (see finishTake). */
  const track = $(".studio-reel__track");
  function renderReel() {
    track.replaceChildren(...(list.length ? list.map((l, i) => {
      const li = document.createElement("li"), b = document.createElement("button");
      b.type = "button"; b.className = "studio-reel__line"; b.dataset.i = i;
      const t = document.createElement("span"); t.className = "studio-reel__text"; t.lang = "nl"; t.textContent = l.text;
      const st = document.createElement("span"); st.className = "studio-reel__state label-small";
      b.append(t, st); li.append(b); return li;
    }) : [Object.assign(document.createElement("li"), { className: "studio-reel__empty body-large", textContent: "Niets te doen in deze groep · Nothing to record in this group." })]));
  }
  track.addEventListener("click", (e) => {
    const b = e.target.closest(".studio-reel__line"); if (!b || take) return;
    const i = Number(b.dataset.i); if (i !== pos) { pos = i; show(); }
  });
  function paintReel() {
    track.querySelectorAll(".studio-reel__line").forEach((b, i) => {
      const l = list[i], t = takes[keyOf(l.variant, l.group, l.slug)];
      b.classList.toggle("is-current", i === pos);
      b.classList.toggle("is-near", Math.abs(i - pos) === 1);
      b.classList.toggle("is-taken", !!t);
      b.classList.toggle("is-warn", !!(t && t.warnings.length));
      b.tabIndex = Math.abs(i - pos) <= 1 ? 0 : -1;
      b.setAttribute("aria-current", i === pos ? "true" : "false");
      const pend = t && !onSite(t, l.mtime);
      b.classList.toggle("is-pending", !!pend);
      b.querySelector(".studio-reel__state").textContent = t ? (t.warnings.length ? "⚠ opgenomen, controleer · recorded, check it" : pend ? "opgenomen, nog niet op de site · recorded, not on the site yet" : "opgenomen · recorded")
        : l.exists ? "staat al op de site · already on the site" : "";
    });
    centerReel();
  }
  function centerReel() {
    const cur = track.querySelector(".studio-reel__line.is-current"), view = track.parentElement;
    if (!cur) { track.style.setProperty("--y", "0px"); return; }
    const li = cur.parentElement;
    track.style.setProperty("--y", `${Math.round(view.clientHeight / 2 - (li.offsetTop + li.offsetHeight / 2))}px`);
  }
  new ResizeObserver(centerReel).observe(track.parentElement);   // also when the Studio tab is opened
  // Scroll (wheel / trackpad) or swipe on the list moves through it instead of scrolling the page.
  const reel = track.parentElement;
  let wheelAcc = 0, wheelAt = 0;
  reel.addEventListener("wheel", (e) => {
    e.preventDefault();
    const now = performance.now();
    if (now - wheelAt > 250) wheelAcc = 0;                     // a new gesture
    wheelAcc += e.deltaMode === 1 ? e.deltaY * 30 : e.deltaY;
    if (Math.abs(wheelAcc) < 60 || now - wheelAt < 140) return; // one line per notch, trackpads not too fast
    wheelAt = now; const d = Math.sign(wheelAcc); wheelAcc = 0;
    d > 0 ? goNext() : goPrev();
  }, { passive: false });
  let touchY = null;
  reel.addEventListener("touchstart", (e) => { touchY = e.touches[0].clientY; }, { passive: true });
  reel.addEventListener("touchmove", (e) => {
    if (touchY == null) return;
    e.preventDefault();
    const dy = e.touches[0].clientY - touchY;
    if (Math.abs(dy) > 44) { touchY = e.touches[0].clientY; dy < 0 ? goNext() : goPrev(); }
  }, { passive: false });
  reel.addEventListener("touchend", () => { touchY = null; });
  [groupSel, variantSel, missingBox].forEach((el) => el.addEventListener("change", () => buildList()));
  const cur = () => list[pos];
  function show() {
    const l = cur();
    $(".studio-pos").textContent = list.length ? `${pos + 1} / ${list.length}` : "";
    paintReel();
    $(".studio-file code").textContent = l ? fileOf(l.variant, l.group, l.slug) + (l.exists ? "  (staat al op de site · already on the site)" : "") : "";
    const t = l && takes[keyOf(l.variant, l.group, l.slug)];
    $(".studio-play").disabled = !t;
    msg(t ? `Opgenomen · Recorded ${(t.clip.data.length / t.clip.sampleRate).toFixed(1)} s${t.warnings.length ? " — " + t.warnings.join(" · ") : ""}` : "", t && t.warnings.length ? "warn" : t ? "ok" : "");
    // at either end the buttons go on to the next / previous set
    const atEnd = pos >= list.length - 1, atStart = pos <= 0;
    const nx = atEnd ? neighbourGroup(1) : null, pv = atStart ? neighbourGroup(-1) : null;
    $(".studio-prev").disabled = atStart && !pv;
    $(".studio-next").disabled = atEnd && !nx;
    const nl = $(".studio-next__label"), pl = $(".studio-prev__label");
    if (nl) nl.textContent = atEnd && nx ? `Volgende set · ${shortTitle(nx.title)}` : "Volgende · Next";
    if (pl) pl.textContent = atStart && pv ? `Vorige set · ${shortTitle(pv.title)}` : "Vorige · Back";
    updateRecBtn();
  }
  function updateRecBtn() {
    const b = $(".studio-rec-btn");
    b.disabled = !(stream && session && cur());
    b.title = !stream ? "Zet eerst de microfoon aan · Turn on the microphone first" : !session ? "Neem eerst 5 s stilte op · Record the silent take first" : "";
  }
  $(".studio-prev").addEventListener("click", goPrev);
  $(".studio-next").addEventListener("click", goNext);
  $(".studio-play").addEventListener("click", () => { const t = cur() && takes[keyOf(cur().variant, cur().group, cur().slug)]; if (t) play(t.clip); });

  // Take: starts on tap, stops after QUIET_STOP s of silence once you've spoken (or on a second tap).
  let take = null;
  async function record() {
    if (take) { finishTake(); return; }
    const l = cur(); if (!l || !stream || !session) return;
    unlockAudio();
    const btn = $(".studio-rec-btn"); btn.classList.add("is-recording");
    const loudAt = Math.max(session.floor * 5, 0.006);         // ~14 dB above the room = voice
    const t0 = ctx.currentTime;
    take = { line: l, spoke: false, quietSince: 0, timer: setTimeout(() => finishTake(), MAX_TAKE * 1000) };
    msg("Spreek maar · Go ahead…", "rec");
    startRaw((d) => {
      if (!take) return;
      const r = frameRms(d), now = ctx.currentTime - t0; meter(r);
      if (r > loudAt) { take.spoke = true; take.quietSince = 0; }
      else if (take.spoke) { take.quietSince = take.quietSince || now; if (now - take.quietSince > QUIET_STOP) finishTake(); }
      else if (now > NO_VOICE) finishTake();
    });
  }
  async function finishTake() {
    const t = take; if (!t) return; take = null;
    clearTimeout(t.timer);
    const raw = stopRaw(); meter(0);
    $(".studio-rec-btn").classList.remove("is-recording");
    if (!raw || !t.spoke) { msg("Ik hoorde niets · I didn't hear anything — try again, a bit closer to the microphone.", "bad"); return; }
    const res = trim(raw);
    if (!res) { msg("Ik hoorde niets · I didn't hear anything — try again.", "bad"); return; }
    const l = t.line, key = keyOf(l.variant, l.group, l.slug);
    const v = { group: l.group, variant: l.variant, slug: l.slug, text: l.text, session: session.id, at: Date.now(), exported: 0, clip: res.clip, warnings: res.warnings };
    takes[key] = v;
    await put("takes", key, v);
    show(); renderTakes();
    play(res.clip);            // hear yourself right away, like everywhere on the site
    // a good take: the carousel moves on to the next line (a take with a warning stays, so you can redo it)
    if (!res.warnings.length && cur() === l) setTimeout(() => { if (!take && cur() === l) goNext(); }, 450);   // after the last line: the next set
  }
  // Keep 100 ms before and after the voice. The edge uses a lower threshold than "voice" so soft endings (-t, -s, -f) stay in.
  function trim(clip) {
    const { frames, hop } = rmsFrames(clip.data, clip.sampleRate, 10);
    const edge = Math.max(session.floor * 2.5, 0.002);
    let a = frames.findIndex((r) => r > edge), b = frames.length - 1 - [...frames].reverse().findIndex((r) => r > edge);
    if (a < 0) return null;
    const warnings = [];
    if (a * hop < clip.sampleRate * 0.05) warnings.push("begin misschien afgekapt · start may be cut — wait a moment after tapping");
    const pad = Math.round(clip.sampleRate * PAD);
    const start = Math.max(0, a * hop - pad), end = Math.min(clip.data.length, (b + 1) * hop + pad);
    const data = clip.data.slice(start, end);
    let peak = 0; for (const x of data) peak = Math.max(peak, Math.abs(x));
    if (peak > 0.98) warnings.push("te hard · too loud (clipped) — a bit further from the microphone");
    else if (peak < 0.05) warnings.push(`zacht · quiet (${fmtDb(peak)}) — a bit closer to the microphone`);
    if (a * hop - pad < 0) warnings.push(`minder dan ${PAD * 1000} ms stilte vooraf · less than ${PAD * 1000} ms of silence before`);
    return { clip: { sampleRate: clip.sampleRate, data }, warnings };
  }
  $(".studio-rec-btn").addEventListener("click", record);
  document.addEventListener("keydown", (e) => {
    if (e.target.closest("input, select, textarea") || e.metaKey || e.ctrlKey || e.altKey) return;
    if ((e.code === "Space" || e.key === "Enter") && e.target.closest("button, a, summary")) return;   // the focused button handles it
    if (!root.querySelector("#studio-rec").getBoundingClientRect().height) return;
    if (e.code === "Space") { e.preventDefault(); if (!$(".studio-rec-btn").disabled || take) record(); }
    else if (e.key === "Enter" || e.key === "ArrowDown") { e.preventDefault(); $(".studio-next").click(); }
    else if (e.key === "Backspace" || e.key === "ArrowUp") { e.preventDefault(); $(".studio-prev").click(); }
    else if (e.key === "p" || e.key === "P") { $(".studio-play").click(); }
  });

  /* ---------------- 4 · export / list ---------------- */
  function renderTakes() {
    if (typeof syncBubbles === "function") syncBubbles();
    const keys = Object.keys(takes).sort();
    const done = keys.filter((k) => onSite(takes[k], siteTime(takes[k]))), todo = keys.length - done.length;
    $(".studio-count").textContent = !keys.length ? "Nog geen opnames · No takes yet."
      : `${todo} opname${todo === 1 ? "" : "s"} klaar om te exporteren · take${todo === 1 ? "" : "s"} ready to export` +
        (done.length ? ` — ${done.length} ${done.length === 1 ? "staat" : "staan"} al op de site en ${done.length === 1 ? "gaat" : "gaan"} niet mee · ${done.length} already on the site, left out of the zip.` : ".");
    const cl = $(".studio-cleanup");
    if (cl) { cl.hidden = !done.length; cl.querySelector("span").textContent = `Ruim op · Clean up (${done.length})`; }
    const rev = window.LeerNLReview && window.LeerNLReview.exportText();
    $(".studio-export-go").disabled = !todo && !rev;
    const rn = $(".studio-export-review");
    if (rn) { rn.hidden = !rev; rn.textContent = rev ? `+ ${rev.count} beoordeling${rev.count === 1 ? "" : "en"} van Controleren · + ${rev.count} mark${rev.count === 1 ? "" : "s"} from Check` : ""; }
    $(".studio-takes").replaceChildren(...keys.map((k) => {
      const t = takes[k], li = document.createElement("li");
      li.innerHTML = `<span><b lang="nl"></b> <code></code></span>`;
      li.querySelector("b").textContent = t.text;
      li.querySelector("code").textContent = fileOf(t.variant, t.group, t.slug);
      if (onSite(t, siteTime(t))) { li.classList.add("is-onsite"); li.append(Object.assign(document.createElement("span"), { className: "studio-onsite label-small", textContent: " ✓ op de site · on the site" })); }
      if (t.warnings.length) li.append(Object.assign(document.createElement("span"), { className: "studio-warn", textContent: " ⚠ " + t.warnings[0] }));
      const p = document.createElement("button"); p.type = "button"; p.className = "btn btn--text btn--sm state-layer"; p.textContent = "▶";
      p.setAttribute("aria-label", `Speel af · Play: ${t.text}`); p.addEventListener("click", () => play(t.clip));
      const x = document.createElement("button"); x.type = "button"; x.className = "btn btn--text btn--sm state-layer"; x.textContent = "✕";
      x.setAttribute("aria-label", `Wis · Delete: ${t.text}`);
      x.addEventListener("click", async () => { delete takes[k]; await del("takes", k); renderTakes(); show(); });
      li.append(p, x);
      return li;
    }));
  }
  $(".studio-export-go").addEventListener("click", async () => {
    const sessions = await all("sessions");
    // only takes that aren't on the site yet (and only the silent takes those need)
    const keys = Object.keys(takes).sort().filter((k) => !onSite(takes[k], siteTime(takes[k])));
    const rev = window.LeerNLReview && window.LeerNLReview.exportText();   // marks from /debug › Controleren
    if (!keys.length && !rev) return;
    const used = [...new Set(keys.map((k) => takes[k].session))];
    const enc = new TextEncoder(), files = [];
    const manifest = {
      format: "leernl-opnames", version: 1, created: new Date().toISOString(), site: location.origin,
      settings: { pad: PAD, quietStop: QUIET_STOP, noiseReduction: { reductionDb: 12, sensitivity: 6, smoothingBands: 0, mode: "reduce" } },
      sessions: used.filter((id) => sessions[id]).map((id) => ({ id, file: `stilte/${id}.wav`, sampleRate: sessions[id].sampleRate, floorDb: Math.round(dB(sessions[id].floor) * 10) / 10, device: sessions[id].device, settings: sessions[id].settings })),
      takes: keys.map((k) => { const t = takes[k]; return { group: t.group, variant: t.variant, slug: t.slug, text: t.text, file: fileOf(t.variant, t.group, t.slug), session: t.session, sampleRate: t.clip.sampleRate, seconds: Math.round(t.clip.data.length / t.clip.sampleRate * 100) / 100, warnings: t.warnings }; }),
    };
    if (rev) manifest.review = { file: "beoordeling.txt", marks: rev.count };
    files.push({ name: "manifest.json", data: enc.encode(JSON.stringify(manifest, null, 2)) });
    if (rev) files.push({ name: "beoordeling.txt", data: enc.encode(rev.txt) });
    used.forEach((id) => { if (sessions[id]) files.push({ name: `stilte/${id}.wav`, data: F.toWav(sessions[id].clip) }); });
    keys.forEach((k) => files.push({ name: fileOf(takes[k].variant, takes[k].group, takes[k].slug), data: F.toWav(takes[k].clip) }));
    const d = new Date(), z = (x) => String(x).padStart(2, "0");
    const name = `leernl-opnames-${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}-${z(d.getHours())}${z(d.getMinutes())}.zip`;
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([F.zip(files, d)], { type: "application/zip" }));
    a.download = name; document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 10000);
    api.toast(`${name} — stuur dit bestand in de chat · send this file in the chat.`);
    // remember the export: once the site has a newer file, these takes count as "on the site"
    const now = Date.now();
    for (const k of keys) { takes[k].exported = now; await put("takes", k, takes[k]); }
    renderTakes(); show();
  });
  // Clean up: delete takes that are on the site, and silent takes no remaining take needs.
  const cleanBtn = $(".studio-cleanup");
  if (cleanBtn) cleanBtn.addEventListener("click", async () => {
    const gone = Object.keys(takes).filter((k) => onSite(takes[k], siteTime(takes[k])));
    for (const k of gone) { delete takes[k]; await del("takes", k); }
    const need = new Set(Object.values(takes).map((t) => t.session)), sessions = await all("sessions");
    let n = 0;
    for (const id of Object.keys(sessions)) if (!need.has(id) && (!session || session.id !== id)) { await del("sessions", id); n++; }
    api.toast(`${gone.length} opname${gone.length === 1 ? "" : "s"} en ${n} stille opname${n === 1 ? "" : "s"} gewist · deleted (already on the site).`);
    renderTakes(); show();
  });
  let armed = 0;
  $(".studio-clear").addEventListener("click", async (e) => {
    if (Date.now() - armed > 4000) { armed = Date.now(); e.currentTarget.classList.add("is-armed"); api.toast("Tik nog een keer om alle opnames te wissen · Tap again to delete all takes (export first!)."); return; }
    armed = 0; e.currentTarget.classList.remove("is-armed");
    await clearAll(); takes = {}; session = null; silenceState(); renderTakes(); show();
  });

  /* ---------------- boot ---------------- */
  all("takes").then((t) => { takes = t; renderTakes(); buildList(); silenceState(); });
})();
