/* ==========================================================================
   Liedjes · Songs. YouTube video + lyrics from LRCLIB (loaded live, never stored),
   following along with the video. Tap a word for its meaning (own words → your words →
   FreeDict, with simple Dutch form guessing). Sync tools: nudge all lines, or tap along.
   URLs: ?s=<song id> (handpicked) · ?lrc=<LRCLIB id>&v=<YouTube id> (any song).
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".ld");
  if (!root) return;
  const api = window.LeerNL || { toast: () => {}, sfx: () => {} };
  const W = window.LeerNLWords;
  const SONGS = JSON.parse(root.dataset.songs || "[]");
  const OWN = JSON.parse(root.dataset.own || "[]");
  let HAS_YT_KEY = root.dataset.yt === "1";   // turns off for this visit if Google rejects the key
  const $ = (s) => root.querySelector(s);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const ICON = (n) => `<svg class="icon" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${n}"/></svg>`;
  const LRCLIB = "https://lrclib.net/api";
  const fmt = (t) => (t == null ? "" : `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, "0")}`);
  const ytId = (s) => { const m = String(s).match(/(?:youtu\.be\/|v=|\/embed\/|\/shorts\/|^)([A-Za-z0-9_-]{11})(?:[?&#]|$)/); return m ? m[1] : null; };

  /* ---------------- YouTube player ---------------- */
  let ytReady = null, player = null, cur = null;   // cur = { song, lines, offset, video, triedAlt }
  function loadYT() {
    if (ytReady) return ytReady;
    ytReady = new Promise((res, rej) => {
      if (window.YT && window.YT.Player) return res();
      window.onYouTubeIframeAPIReady = () => res();
      const s = document.createElement("script");
      s.src = "https://www.youtube.com/iframe_api";
      s.onerror = () => rej(new Error("yt"));
      document.head.append(s);
    });
    return ytReady;
  }
  function videoMsg(html) { const m = $(".ld-video__msg"); m.hidden = !html; m.innerHTML = html || ""; }
  async function playVideo(id) {
    videoMsg("");
    $(".ld-yt-link").href = `https://www.youtube.com/watch?v=${id}`;
    try { await loadYT(); } catch { videoMsg(`YouTube couldn't load here. <a href="https://www.youtube.com/watch?v=${id}" target="_blank" rel="noopener">Open op YouTube</a> — the lyrics below still work.`); return; }
    if (player) { player.loadVideoById(id); return; }
    player = new YT.Player("ld-yt", {
      host: "https://www.youtube-nocookie.com", videoId: id,
      playerVars: { rel: 0, modestbranding: 1, playsinline: 1, hl: "nl", cc_load_policy: 0 },
      events: { onError: onYtError },
    });
  }
  function onYtError(e) {
    // 101/150 = the owner doesn't allow embedding; 100 = removed; 2/5 = bad id / player error
    if (cur && cur.song && cur.song.youtubeAlt && !cur.triedAlt) { cur.triedAlt = true; cur.video = cur.song.youtubeAlt; playVideo(cur.video); return; }
    const id = cur && cur.video;
    videoMsg(`${[101, 150].includes(e.data) ? "This video can't be played on other sites." : "This video isn't available."}
      <a href="https://www.youtube.com/watch?v=${esc(id || "")}" target="_blank" rel="noopener">Open op YouTube</a>`);
  }
  const now = () => { try { return player && player.getCurrentTime ? player.getCurrentTime() : 0; } catch { return 0; } };

  /* ---------------- lyrics ---------------- */
  function parseLRC(text) {
    const out = [];
    String(text).split(/\r?\n/).forEach((line) => {
      const tags = [...line.matchAll(/\[(\d+):(\d+(?:\.\d+)?)\]/g)];
      const words = line.replace(/\[[^\]]*\]/g, "").trim();
      if (!tags.length) { if (words) out.push({ t: null, text: words }); return; }
      tags.forEach((m) => out.push({ t: Number(m[1]) * 60 + Number(m[2]), text: words }));
    });
    return out.sort((a, b) => (a.t ?? 0) - (b.t ?? 0));
  }
  async function fetchLyrics(id) {
    const r = await fetch(`${LRCLIB}/get/${encodeURIComponent(id)}`, { headers: { "Lrclib-Client": "LeerNL (self-hosted Dutch learning site)" } });
    if (!r.ok) throw new Error(String(r.status));
    return r.json();
  }
  function wordsHtml(text) {
    // keep spaces/punctuation, wrap words (letters, apostrophes inside words like 'k, m'n)
    return esc(text).replace(/([\p{L}'’]+(?:-[\p{L}]+)*)/gu, (w) => (/^\p{L}|^['’]\p{L}/u.test(w) ? `<span class="ld-w" tabindex="0" role="button">${w}</span>` : w));
  }
  function renderLines() {
    const ol = $(".ld-lines"); ol.replaceChildren();
    cur.lines.forEach((l, i) => {
      const li = document.createElement("li");
      li.className = "ld-line" + (l.text ? "" : " is-empty");
      li.dataset.i = i;
      li.innerHTML = (l.t != null && l.text ? `<button type="button" class="ld-line__time" data-seek="${i}" title="Spring hierheen · Jump here">${fmt(l.t)}</button>` : "")
        + `<span class="ld-line__nl">${wordsHtml(l.text)}</span><span class="ld-line__en" lang="en"></span>`;
      ol.append(li);
    });
    updateStatus();
    if (tr.on) glossAll();
  }
  const timed = () => cur && cur.lines.some((l) => l.t != null);
  function updateStatus() {
    $(".ld-status").textContent = !cur ? "" : timed() ? "Tekst loopt mee · Lyrics follow the song" : "Nog niet gesynchroniseerd · Not synced yet — try the sync tool";
    $(".ld-offset").textContent = `${cur && cur.offset >= 0 ? "+" : ""}${(cur ? cur.offset : 0).toFixed(1)} s`;
  }

  // scroll the lyrics box (not the page) so this line sits about a third from the top.
  // Measured on screen: offsetTop counts from the card, not from the box, and scrolled the line out of view.
  function scrollToLine(el) {
    const box = $(".ld-lines");
    const top = box.scrollTop + el.getBoundingClientRect().top - box.getBoundingClientRect().top - box.clientHeight * 0.3;
    box.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
  }
  // follow the video
  let lastIdx = -2, raf = 0;
  function tick() {
    raf = requestAnimationFrame(tick);
    if (!cur || !timed() || sync.on) return;
    const t = now() - cur.offset;
    let idx = -1;
    for (let i = 0; i < cur.lines.length; i++) { if (cur.lines[i].t != null && cur.lines[i].t <= t + 0.05) idx = i; }
    if (idx === lastIdx) return;
    lastIdx = idx;
    root.querySelectorAll(".ld-line").forEach((li, i) => { li.classList.toggle("is-now", i === idx); li.classList.toggle("is-past", i < idx); });
    const el = root.querySelector(`.ld-line[data-i="${idx}"]`);
    if (el) scrollToLine(el);
  }

  /* ---------------- open a song ---------------- */
  async function open({ song = null, lrclib, video, offset = 0, lines = null, title = "", artist = "" }, push = true) {
    cur = { song, lines: [], offset, video, triedAlt: false, lrclib };
    $(".ld-player").hidden = false; $(".ld-pick").hidden = true; $(".ld-find").hidden = true;
    $(".ld-player__title h2").textContent = song ? song.title : title;
    $(".ld-player__artist").textContent = song ? `${song.artist} · ${song.year}` : artist;
    $(".ld-about").hidden = !(song && song.about);
    if (song && song.about) { $(".ld-about__nl").textContent = song.about.nl; $(".ld-about__en").textContent = song.about.en; }
    const notes = (song && song.notes) || [];
    $(".ld-notes").hidden = !notes.length;
    $(".ld-notes__list").innerHTML = notes.map((n) => `<li class="body-medium"><b lang="nl">${esc(n.nl)}</b> — <span>${esc(n.en)}</span></li>`).join("");
    $(".ld-sync").hidden = true;
    $(".ld-lines").innerHTML = `<li class="ld-line">Tekst laden… · Loading lyrics…</li>`;
    if (push) history.pushState(null, "", song ? `?s=${encodeURIComponent(song.id)}` : `?lrc=${encodeURIComponent(lrclib)}&v=${encodeURIComponent(video || "")}`);
    root.scrollIntoView({ block: "start" });
    if (video) playVideo(video); else videoMsg("No video picked — the lyrics are below.");
    try {
      const d = await fetchLyrics(lrclib);
      if (d.instrumental) { $(".ld-lines").innerHTML = `<li class="ld-line">Instrumentaal · No words in this song.</li>`; return; }
      let ls = d.syncedLyrics ? parseLRC(d.syncedLyrics) : parseLRC(d.plainLyrics || "");
      // our own line timings (numbers only) win when they fit
      if (lines && lines.length) {
        const plain = parseLRC(d.plainLyrics || d.syncedLyrics || "").filter((l) => l.text);
        if (plain.length === lines.length) ls = plain.map((l, i) => ({ t: lines[i], text: l.text }));
      }
      cur.lines = ls.length ? ls : [{ t: null, text: "" }];
      if (!song) { $(".ld-player__title h2").textContent = d.trackName || title; $(".ld-player__artist").textContent = d.artistName || artist; }
      lastIdx = -2; renderLines();
    } catch {
      $(".ld-lines").innerHTML = `<li class="ld-line">De tekst kon niet geladen worden · Couldn't load the lyrics from LRCLIB. Try again later.</li>`;
    }
  }
  function close(push = true) {
    if (player && player.pauseVideo) try { player.pauseVideo(); } catch {}
    stopSync(false);
    cur = null; $(".ld-player").hidden = true; $(".ld-pick").hidden = false; $(".ld-find").hidden = false;
    if (push) history.pushState(null, "", location.pathname);
    hideWord();
  }
  function fromUrl() {
    const p = new URLSearchParams(location.search);
    const s = SONGS.find((x) => x.id === p.get("s"));
    if (s) return open({ song: s, lrclib: s.lrclib, video: s.youtube, offset: s.offset || 0, lines: s.lines || null }, false);
    if (p.get("lrc")) return open({ lrclib: p.get("lrc"), video: ytId(p.get("v") || "") }, false);
    if (cur) close(false);
  }
  window.addEventListener("popstate", fromUrl);
  root.querySelectorAll("[data-song]").forEach((b) => b.addEventListener("click", () => {
    const s = SONGS.find((x) => x.id === b.dataset.song);
    open({ song: s, lrclib: s.lrclib, video: s.youtube, offset: s.offset || 0, lines: s.lines || null });
  }));
  $(".ld-close").addEventListener("click", () => close());

  /* ---------------- nudge + jump ---------------- */
  const nudge = (d) => { if (!cur) return; cur.offset = Math.round((cur.offset + d) * 10) / 10; lastIdx = -2; updateStatus(); showCode(); };
  $(".ld-earlier").addEventListener("click", () => nudge(-0.5));
  $(".ld-later").addEventListener("click", () => nudge(0.5));
  $(".ld-lines").addEventListener("click", (e) => {
    const seek = e.target.closest("[data-seek]");
    if (seek && cur && player && player.seekTo) { const l = cur.lines[+seek.dataset.seek]; player.seekTo(Math.max(0, l.t + cur.offset - 0.3), true); player.playVideo(); return; }
    const w = e.target.closest(".ld-w"); if (w) { showWord(w); return; }
    // tapping an English word opens the sheet for the Dutch word it came from
    const g = e.target.closest(".ld-g[data-k]");
    if (g) { const src = g.closest(".ld-line").querySelectorAll(".ld-line__nl .ld-w")[+g.dataset.k]; if (src) showWord(src); }
  });
  $(".ld-lines").addEventListener("keydown", (e) => {
    if (e.target.classList.contains("ld-gap")) { if (e.key === "Enter") { e.preventDefault(); saveGap(e.target); } return; }
    if ((e.key === "Enter" || e.key === " ") && e.target.classList.contains("ld-w")) { e.preventDefault(); showWord(e.target); }
  });
  $(".ld-lines").addEventListener("focusout", (e) => { if (e.target.classList.contains("ld-gap") && e.target.value.trim()) saveGap(e.target); });

  /* ---------------- sync: tap along ---------------- */
  const sync = { on: false, idx: 0, times: [] };
  const textLines = () => cur.lines.map((l, i) => [l, i]).filter(([l]) => l.text);
  function markNext() {
    root.querySelectorAll(".ld-line").forEach((li) => li.classList.remove("is-next-sync", "is-now"));
    const tl = textLines()[sync.idx];
    if (!tl) return;
    const el = root.querySelector(`.ld-line[data-i="${tl[1]}"]`);
    el.classList.add("is-next-sync");
    scrollToLine(el);
  }
  function startSync() {
    if (!cur || !cur.lines.some((l) => l.text)) return;
    sync.on = true; sync.idx = 0; sync.times = [];
    $(".ld-sync").hidden = false; $(".ld-sync__out").hidden = true;
    markNext();
    if (player && player.seekTo) { player.seekTo(0, true); player.playVideo(); }
    $(".ld-sync-tap").focus();
  }
  function tap() {
    if (!sync.on) return;
    const tl = textLines(); if (sync.idx >= tl.length) return;
    sync.times[sync.idx] = Math.max(0, Math.round((now() - 0.15) * 100) / 100);   // reaction time ≈ 0.15 s
    sync.idx++;
    if (sync.idx >= tl.length) stopSync(true); else markNext();
  }
  function undo() { if (!sync.on || !sync.idx) return; sync.idx--; sync.times.length = sync.idx; markNext(); if (player && player.seekTo) player.seekTo(Math.max(0, (sync.times[sync.idx - 1] ?? 0)), true); }
  function stopSync(apply) {
    if (!sync.on) return;
    sync.on = false;
    root.querySelectorAll(".ld-line").forEach((li) => li.classList.remove("is-next-sync"));
    if (apply && sync.times.length) {
      const tl = textLines();
      tl.forEach(([l], k) => { l.t = sync.times[k] ?? null; });
      cur.lines = tl.map(([l]) => l);
      cur.offset = 0; cur.synced = true; lastIdx = -2; renderLines(); showCode();
      api.toast("Gesynchroniseerd · Synced — thank you!");
    }
  }
  function showCode() {
    if (!cur) return;
    const code = { song: cur.song ? cur.song.id : null, lrclib: Number(cur.lrclib) || cur.lrclib, video: cur.video };
    if (cur.synced) code.lines = cur.lines.filter((l) => l.text).map((l) => l.t);
    else if (cur.offset) code.offset = cur.offset;
    else return;
    $(".ld-sync").hidden = false; $(".ld-sync__out").hidden = false;
    $(".ld-sync__code").value = JSON.stringify(code);
  }
  $(".ld-sync-start").addEventListener("click", startSync);
  $(".ld-sync-tap").addEventListener("click", tap);
  $(".ld-sync-undo").addEventListener("click", undo);
  $(".ld-sync-stop").addEventListener("click", () => stopSync(true));
  $(".ld-sync-copy").addEventListener("click", async () => {
    const t = $(".ld-sync__code"); t.select();
    try { await navigator.clipboard.writeText(t.value); api.toast("Gekopieerd · Copied"); } catch { document.execCommand && document.execCommand("copy"); }
  });
  document.addEventListener("keydown", (e) => {
    if (!sync.on || e.target.closest("input, textarea")) return;
    if (e.code === "Space") { e.preventDefault(); tap(); }
    else if (e.key === "Backspace") { e.preventDefault(); undo(); }
  });

  /* ---------------- word meanings ---------------- */
  const norm = (s) => String(s).toLowerCase().replace(/[’]/g, "'").normalize("NFC");
  const CONTRACT = { "'k": "ik", "k": "ik", "'t": "het", "t": "het", "'n": "een", "m'n": "mijn", "z'n": "zijn", "d'r": "haar", "'r": "haar", "'s": "des", "ie": "hij", "da's": "dat is", "zo'n": "zo een" };
  const index = new Map();
  const addIdx = (key, entry) => { key = norm(key).trim(); if (key && !index.has(key)) index.set(key, entry); };
  const PRON = /^(ik|jij|je|u|hij|zij|ze|het|we|wij|jullie|de|een)\s+/i;
  OWN.forEach((o) => {
    const e = { nl: o.nl, en: o.en, src: `Les ${o.num}` };
    addIdx(o.nl, e);
    o.nl.split(" · ").forEach((part) => { addIdx(part, e); addIdx(part.replace(/^(de|het)\s+/i, ""), e); addIdx(part.replace(PRON, ""), e); });
  });
  let dict = null, extra = null;
  // our own extra word list (data/woorden-extra.json): words FreeDict lacks or guesses wrong; checked before FreeDict
  const loadExtra = () => extra || (extra = fetch("/data/woorden-extra.json").then((r) => r.json()).then((d) => new Map(d.entries.map(([nl, en, base]) => [norm(nl), { nl, en, base }]))).catch(() => new Map()));
  const loadDict = () => dict || (dict = fetch("/data/freedict-nl-en.json").then((r) => r.json()).then((d) => new Map(d.entries.map(([nl, en]) => [norm(nl), en]))).catch(() => new Map()));
  function guesses(w) {
    const out = [w];
    const add = (x, how) => { if (x && x.length > 1 && !out.includes(x)) { out.push(x); notes[x] = how; } };
    const notes = {};
    const L = w.length, v = "aeiou";
    const isV = (c) => v.includes(c);
    const inf = (stem, how) => {           // stem → infinitive variants: loop → lopen, zit → zitten, leef → leven, lees → lezen
      add(stem + "en", how);
      const last = stem.slice(-1), prev = stem.slice(-2, -1), pp = stem.slice(-3, -2);
      if (!isV(last) && isV(prev) && !isV(pp)) add(stem + last + "en", how);
      if (!isV(last) && isV(prev) && prev === pp) add(stem.slice(0, -2) + (last === "f" ? "v" : last === "s" ? "z" : last) + "en", how);   // loop → lopen, lees → lezen
      if (last === "f") add(stem.slice(0, -1) + "ven", how);
      if (last === "s") add(stem.slice(0, -1) + "zen", how);
    };
    if (w.endsWith("tje") || w.endsWith("tjes")) add(w.replace(/tjes?$/, ""), "verkleinwoord · small form");
    if (w.endsWith("je") || w.endsWith("jes")) add(w.replace(/jes?$/, ""), "verkleinwoord · small form");
    if (w.endsWith("en") && L > 3) {
      const b = w.slice(0, -2); add(b, "meervoud · plural");
      if (b.length > 2 && b.slice(-1) === b.slice(-2, -1)) add(b.slice(0, -1), "meervoud · plural");
      if (!isV(b.slice(-1)) && isV(b.slice(-2, -1)) && !isV(b.slice(-3, -2))) add(b.slice(0, -1) + b.slice(-2, -1) + b.slice(-1), "meervoud · plural");
      add(b.replace(/v$/, "f").replace(/z$/, "s"), "meervoud · plural");
    }
    if (w.endsWith("s") && L > 3) add(w.slice(0, -1), "meervoud · plural");
    if (w.endsWith("e") && L > 3) {
      const b = w.slice(0, -1); add(b, "bijvoeglijk · adjective");
      if (b.length > 2 && b.slice(-1) === b.slice(-2, -1)) add(b.slice(0, -1), "bijvoeglijk · adjective");
      if (!isV(b.slice(-1)) && isV(b.slice(-2, -1))) add(b.slice(0, -1) + b.slice(-2, -1) + b.slice(-1), "bijvoeglijk · adjective");
    }
    if (w.endsWith("t") && L > 3) inf(w.slice(0, -1), "werkwoord · verb");   // werkt → werken (not for zit, eet)
    if (/(de|te)n?$/.test(w) && L > 4) inf(w.replace(/(de|te)n?$/, ""), "verleden tijd · past");
    if (/^ge.+[dt]$/.test(w) && L > 5) inf(w.slice(2, -1), "voltooid deelwoord · past participle");
    if (!w.endsWith("en") && !w.endsWith("e")) inf(w, "werkwoord · verb");
    return { list: out, notes };
  }
  // the learner's own words, read once and re-read after they add one
  let mineCache = null;
  const mineMap = () => mineCache || (mineCache = W ? new Map(W.imported().map((x) => [norm(x.nl), x])) : new Map());
  async function lookup(raw) {
    let w0 = norm(raw);
    if (!CONTRACT[w0] && CONTRACT[w0.replace(/^'/, "")]) w0 = w0.replace(/^'/, "");   // 'ie → ie → hij
    if (CONTRACT[w0]) {                                    // 'k → ik, m'n → mijn …
      const full = CONTRACT[w0];
      const r = await lookup(full.split(" ")[0]);
      return { ...r, nl: full, how: "korte vorm · short form" };
    }
    const w = w0.replace(/^['’]+|['’]+$/g, "");
    const mine = mineMap();
    const [d, x] = await Promise.all([loadDict(), loadExtra()]);
    const { list, notes } = guesses(w);
    const how = (g) => (g === w ? "" : notes[g]);
    // our own lesson words first (most reliable), then the learner's words, then FreeDict
    for (const g of list) { const o = index.get(g); if (o) return { nl: o.nl, en: o.en, src: o.src, how: how(g) }; }
    for (const g of list) { const e = x.get(g); if (e) return { nl: e.base || e.nl, en: e.en, src: "Woordenlijst · Word list", how: e.base ? (g === w ? "vorm van · form of" : notes[g]) : how(g) }; }
    for (const g of list) { const m = mine.get(g); if (m && m.en) return { nl: m.nl, en: W.cleanEn(m.en), src: "Jouw woorden · Your words", how: how(g) }; }
    for (const g of list) { const f = d.get(g); if (f) return { nl: g, en: f.split("; ").slice(0, 3).join("; "), src: "FreeDict", how: how(g) }; }
    return { nl: w, en: null };
  }
  let wordEl = null, wordRes = null;
  async function showWord(el) {
    if (wordEl) wordEl.classList.remove("is-picked");
    wordEl = el; el.classList.add("is-picked");
    const box = $(".ld-word"); box.hidden = false;
    const raw = el.textContent;
    $(".ld-word__nl").textContent = raw; $(".ld-word__en").textContent = "…"; $(".ld-word__from").textContent = "";
    const r = await lookup(raw);
    if (wordEl !== el) return;
    wordRes = r;
    $(".ld-word__from").textContent = [r.how && r.nl && norm(r.nl) !== norm(raw) ? `${r.how} → ${r.nl}` : r.nl && norm(r.nl) !== norm(raw) ? `→ ${r.nl}` : "", r.src || ""].filter(Boolean).join(" · ");
    $(".ld-word__en").textContent = r.en || "Niet gevonden · Not found in the dictionary — try the Woordenboek.";
    $(".ld-word__dict").href = `/woordenboek.php?q=${encodeURIComponent(r.en ? (W ? W.headword(r.nl) : r.nl) : raw)}`;
    $(".ld-word__add").hidden = !(r.en && W);
  }
  function hideWord() { $(".ld-word").hidden = true; if (wordEl) wordEl.classList.remove("is-picked"); wordEl = null; }
  $(".ld-word__close").addEventListener("click", hideWord);
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") hideWord(); });
  $(".ld-word__add").addEventListener("click", () => {
    if (!wordRes || !W) return;
    const s = W.store.read();
    const nl = W.headword(wordRes.nl);
    if (W.knownSet(s).has(norm(nl))) { api.toast("Staat er al in · Already in your words"); return; }
    s.manual.push([nl, wordRes.en.split(/[;,]/)[0].trim()]);
    W.store.write(s);
    mineCache = null;
    api.sfx("correct"); api.toast(`"${nl}" toegevoegd · added to your words`);
  });

  /* ---------------- word-by-word translation (toggle) ----------------
     Each Dutch line gets an English line next to it, built word by word from the same lookup
     as the word sheet. Not a real translation: word order and idioms stay Dutch.
     Unknown words become a blank the learner can fill in → saved to Mijn woorden (leernl-woorden). */
  const tr = { on: false, view: "nl", gen: 0, memo: new Map() };
  const WORD_RE = /([\p{L}'’]+(?:-[\p{L}]+)*)/gu;
  const isWord = (w) => /^\p{L}|^['’]\p{L}/u.test(w);
  function shortEn(en) {
    if (!en) return null;
    let t = String(en).split(";")[0].split(/,(?![^(]*\))/)[0];
    t = t.replace(/\([^)]*\)/g, "").replace(/\s+/g, " ").trim().replace(/^to\s+/i, "");   // "to walk" → "walk": reads better word by word
    return t || null;
  }
  // small words where FreeDict lists a rare sense first (bij = bee, maar = exclusively …): the usual one in a song
  const GLOSS = {
    bij: "at", maar: "but", dan: "then", met: "with", als: "if", om: "around", aan: "on", uit: "out", nog: "still", al: "already",
    er: "there", zo: "so", toch: "still", wel: "really", nu: "now", hier: "here", daar: "there", door: "through", over: "about",
    tegen: "against", zonder: "without", tot: "until", want: "because", dus: "so", of: "or", en: "and", die: "that", dat: "that",
    wie: "who", waar: "where", hoe: "how", waarom: "why", mee: "along", weg: "away", te: "too", geen: "no", niks: "nothing", alles: "everything",
  };
  const EN_PRON = /^(I|you|he|she|it|we|they)\s+/i;
  function glossFor(part, r, next) {
    const w = norm(part).replace(/^['’]+|['’]+$/g, "");
    if (w === "het") return next && next.nl && /^het\s/i.test(next.nl) ? "the" : "it";   // het station → the; ik zie het → it
    if (w === "een") return "a";
    if (GLOSS[w]) return GLOSS[w];
    let g = shortEn(r && r.en);
    if (!g) return null;
    const nl = String(r.nl || "");
    if (/^(de|het|een)\s/i.test(nl)) g = g.replace(/^(the|a|an)\s+/i, "");              // de fiets "the bicycle" → bicycle (de already says "the")
    if (PRON.test(nl) && !PRON.test(w + " ")) g = g.replace(EN_PRON, "");                 // ik loop "I walk" → walk (ik is its own word)
    return g || null;
  }
  const memoLookup =(w) => { const k = norm(w); if (!tr.memo.has(k)) tr.memo.set(k, lookup(w)); return tr.memo.get(k); };
  async function glossAll() {
    if (!cur || !tr.on) return;
    const gen = ++tr.gen;
    const words = new Set();
    cur.lines.forEach((l) => (l.text.match(WORD_RE) || []).filter(isWord).forEach((w) => words.add(w)));
    const res = new Map();
    await Promise.all([...words].map(async (w) => res.set(w, await memoLookup(w))));
    if (gen !== tr.gen || !cur) return;                   // song changed or toggled meanwhile
    root.querySelectorAll(".ld-line").forEach((li) => {
      const l = cur.lines[+li.dataset.i], out = li.querySelector(".ld-line__en");
      if (!l || !out || !l.text) return;
      let k = 0;
      const parts = l.text.split(WORD_RE);
      out.innerHTML = parts.map((part, j) => {
        if (j % 2 === 0) return esc(part);              // spaces and punctuation between words
        if (!isWord(part)) return esc(part);
        const r = res.get(part), idx = k++;
        let g = glossFor(part, r, parts[j + 2] && res.get(parts[j + 2]));
        if (g) {
          if (idx === 0 && /^\p{Lu}/u.test(part)) g =g.charAt(0).toUpperCase() + g.slice(1);
          return `<span class="ld-g" data-k="${idx}" role="button" tabindex="-1">${esc(g)}</span>`;
        }
        const nl = (r && r.nl) || norm(part).replace(/^['’]+|['’]+$/g, "");
        return `<input class="ld-gap" data-k="${idx}" data-nl="${esc(nl)}" size="${Math.max(3, Math.min(7, part.length - 2))}" placeholder="…" autocomplete="off" spellcheck="false" enterkeyhint="done" aria-label="Betekenis van ${esc(part)} · Meaning of ${esc(part)}">`;
      }).join("");
    });
  }
  function saveGap(input) {
    const en = input.value.trim(), nl = input.dataset.nl;
    if (!en || !nl || input.dataset.saving) return;
    input.dataset.saving = "1";
    if (W) {
      const s = W.store.read();
      if (!W.knownSet(s).has(norm(nl))) { s.manual.push([nl, en]); W.store.write(s); }
      mineCache = null;
    }
    tr.memo.delete(norm(nl));
    // every spelling of this word in the song that pointed at it: forget and look up again
    [...tr.memo.keys()].forEach((k) => tr.memo.get(k).then((r) => { if (r && !r.en && norm(r.nl) === norm(nl)) tr.memo.delete(k); }));
    api.sfx("correct"); api.toast(`"${nl}" = ${en} · saved to Mijn woorden`);
    setTimeout(glossAll, 0);
  }
  function setTr(on) {
    tr.on = on;
    root.classList.toggle("ld--tr", on);
    $(".ld-tr-toggle").setAttribute("aria-pressed", String(on));
    $(".ld-tr-bar").hidden = !on;
    if (on) glossAll(); else tr.gen++;
  }
  function setView(v) {
    tr.view = v; root.dataset.view = v;
    root.querySelectorAll(".ld-tr-view__btn").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.view === v)));
    const el = root.querySelector(".ld-line.is-now"); if (el) scrollToLine(el);
  }
  $(".ld-tr-toggle").addEventListener("click", () => setTr(!tr.on));
  root.querySelectorAll(".ld-tr-view__btn").forEach((b) => b.addEventListener("click", () => setView(b.dataset.view)));
  setView("nl");

  /* ---------------- search any song ---------------- */
  $(".ld-find__form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const q = $(".ld-q").value.trim(); if (!q) return;
    const ul = $(".ld-results"); ul.innerHTML = `<li class="body-medium">Zoeken… · Searching…</li>`;
    $(".ld-video-pick").hidden = true;
    try {
      const r = await fetch(`${LRCLIB}/search?q=${encodeURIComponent(q)}`, { headers: { "Lrclib-Client": "LeerNL (self-hosted Dutch learning site)" } });
      const list = (await r.json()) || [];
      const seen = new Set(), rows = [];
      list.forEach((x) => {
        if (x.instrumental) return;
        const k = norm(`${x.artistName}|${x.trackName}`); if (seen.has(k)) return; seen.add(k);
        rows.push(x);
      });
      if (!rows.length) { ul.innerHTML = `<li class="body-medium">Niets gevonden · Nothing found. Try the title and artist, e.g. "De Bom Doe Maar".</li>`; return; }
      ul.innerHTML = rows.slice(0, 12).map((x) => `<li><button type="button" class="ld-result state-layer" data-lrc="${x.id}">
        <b lang="nl">${esc(x.trackName)}</b><span class="ld-badge${x.syncedLyrics ? " ld-badge--synced" : ""}">${x.syncedLyrics ? "Loopt mee · Synced" : "Alleen tekst · Text only"}</span>
        <span class="ld-result__meta">${esc(x.artistName)}${x.albumName ? " · " + esc(x.albumName) : ""} · ${fmt(x.duration)}</span></button></li>`).join("");
      ul.querySelectorAll("[data-lrc]").forEach((b) => b.addEventListener("click", () => pickVideo(rows.find((x) => String(x.id) === b.dataset.lrc))));
    } catch { ul.innerHTML = `<li class="body-medium">LRCLIB is niet bereikbaar · Couldn't reach LRCLIB. Try again later.</li>`; }
  });
  let picked = null;
  async function pickVideo(x) {
    picked = x;
    const box = $(".ld-video-pick"); box.hidden = false;
    $(".ld-video-pick__for").textContent = `Video voor · Video for: ${x.trackName} — ${x.artistName}`;
    const ul = $(".ld-ytresults"); ul.replaceChildren();
    box.scrollIntoView({ behavior: "smooth", block: "nearest" });
    if (!HAS_YT_KEY) { linkOnly(); return; }
    ul.innerHTML = `<li class="body-medium">YouTube zoeken… · Searching YouTube…</li>`;
    try {
      const r = await (await fetch(`/yt.php?q=${encodeURIComponent(`${x.artistName} ${x.trackName}`)}`)).json();
      if (!r.ok && r.error === "nokey") { HAS_YT_KEY = false; ul.replaceChildren(); linkOnly(); return; }
      if (!r.ok || !r.items.length) { ul.innerHTML = `<li class="body-medium">${r.error === "quota" ? "YouTube search is used up for today." : "No videos found."} Paste a link below.</li>`; return; }
      ul.innerHTML = r.items.map((v) => `<li><button type="button" class="ld-yt state-layer" data-v="${v.id}"><img src="https://i.ytimg.com/vi/${v.id}/mqdefault.jpg" alt="" loading="lazy"><span><b>${esc(v.title)}</b><span class="body-small en">${esc(v.channel)}</span></span></button></li>`).join("");
      ul.querySelectorAll("[data-v]").forEach((b) => b.addEventListener("click", () => open({ lrclib: x.id, video: b.dataset.v, title: x.trackName, artist: x.artistName })));
    } catch { ul.innerHTML = `<li class="body-medium">YouTube search didn't work — paste a link below.</li>`; }
  }
  function linkOnly() {
    // no (working) YouTube key: open YouTube's own search in a new tab, then paste the link here
    const q = picked ? `${picked.artistName} ${picked.trackName}` : "";
    $(".ld-ytresults").innerHTML = `<li class="body-medium">Find the song on YouTube, copy the link and paste it below.
      <a href="https://www.youtube.com/results?search_query=${encodeURIComponent(q)}" target="_blank" rel="noopener">Zoek op YouTube · Search YouTube</a></li>`;
    $(".ld-link").focus();
  }
  $(".ld-link-form").addEventListener("submit", (e) => {
    e.preventDefault();
    const id = ytId($(".ld-link").value.trim());
    if (!id) { api.toast("Dat is geen YouTube-link · That's not a YouTube link"); return; }
    if (picked) open({ lrclib: picked.id, video: id, title: picked.trackName, artist: picked.artistName });
  });

  tick();
  fromUrl();
  window.LeerNLLiedjes = { parseLRC, lookup, guesses, open, get cur() { return cur; } };   // test hook
})();
