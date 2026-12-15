/* ==========================================================================
   Op tijd! — station game at a simplified Utrecht Centraal.
   Announcements are built from separately recorded pieces (audio/station/<slug>.nl.mp3),
   like real station announcements, after an original two-tone chime. Missing pieces:
   the text is shown instead. Playback = one generated WAV through an <audio> element
   (works with the iPhone silent switch; unlocked inside the Start tap). Nothing is saved.
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".station");
  if (!root) return;
  const api = window.LeerNL || { toast: () => {}, sfx: () => {}, stop: () => {}, rate: () => 1 };
  const DATA = JSON.parse(root.dataset.station);
  const HAVE = new Set(JSON.parse(root.dataset.have));
  const P = DATA.pieces;
  const $ = (sel) => root.querySelector(sel);
  const ICON = (n, cls = "icon") => `<svg class="${cls}" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${n}"/></svg>`;
  const NS = "http://www.w3.org/2000/svg";
  const slug = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
  const pick = (a) => a[Math.floor(Math.random() * a.length)];
  const shuffle = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const make = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const svgEl = (tag, attrs = {}, parent) => { const e = document.createElementNS(NS, tag); for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v); if (parent) parent.append(e); return e; };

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
  const hhmm = (sec) => { const m = Math.floor(sec / 60); return `${String(Math.floor(m / 60) % 24).padStart(2, "0")}:${String(m % 60).padStart(2, "0")}`; };

  /* ---------------- announcement pieces ---------------- */
  // Each piece: { nl (spoken text = audio name), show (text in the subtitle), en (meaning), comma (pause after) }
  const piece = (key, comma = false) => ({ nl: P[key].nl, show: P[key].nl, en: P[key].en, comma });
  const word = (nl, en, comma = false, show = nl) => ({ nl, show, en, comma });
  const num = (n, comma = false) => word(dutchNumber(n), String(n), comma, String(n));
  const timeP = (sec, comma = true) => { const m = Math.floor(sec / 60); const h = Math.floor(m / 60) % 24, mm = m % 60;
    return [{ ...num(h), show: `${h}.${String(mm).padStart(2, "0")}`, en: String(h) }, { ...num(mm, comma), show: "", en: `:${String(mm).padStart(2, "0")}` }]; };
  const dest = (d, comma = false) => word(d.nl, d.en, comma);
  const track = (t, sec, comma = false) => [num(Number(t)), { nl: P[sec].nl, show: sec, en: P[sec].en, comma, tight: true }];
  // "De intercity naar Zwolle, van 14.12,"
  const head = (tr) => [piece(DATA.types[tr.type].piece), dest(tr.dest, true), piece("van"), ...timeP(tr.planTime ?? tr.time)];   // always the planned time

  const A = {
    plan: (tr) => [...head(tr), piece("vertrektVanSpoor"), ...track(tr.track, tr.sec)],
    change: (tr, from) => [piece("letOp"), ...head(tr), piece("vertrektVanSpoor"), ...track(tr.track, tr.sec, true), piece("inPlaatsVanSpoor"), num(Number(from.track)), { nl: P[from.sec].nl, show: from.sec + ".", en: P[from.sec].en, tight: true }],
    delay: (tr, min) => [...head(tr), piece("heeftOngeveer"), num(min), piece("minutenVertraging")],
    ready: (tr) => [...head(tr), piece("staatKlaarOpSpoor"), ...track(tr.track, tr.sec)],
    soon: (tr) => [...head(tr), piece("vertrektOverTweeMinuten")],
    cancel: (tr, alt) => [piece("letOp"), ...head(tr), piece("rijdtVandaagNiet"), piece("reizigersNaar"), dest(tr.dest, true),
      piece(DATA.types[alt.type].piece2), ...timeP(alt.planTime), piece("vanafSpoor"), ...track(alt.track, alt.sec)],
    transfer: (tr, alt) => [piece("letOp"), ...head(tr), piece("rijdtVandaagNiet"), piece("reizigersNaar"), dest(tr.dest, true),
      piece("reizenVia"), dest(alt.dest, true), piece(DATA.types[alt.type].piece3), ...timeP(alt.planTime), piece("vanafSpoor"), ...track(alt.track, alt.sec, true), piece("enStappenOver")],
  };
  // Subtitle text: pieces without visible text (the minutes of a time) pass their comma to the piece before.
  const annText = (ps) => {
    let out = "";
    ps.forEach((p, i) => {
      if (p.show === "") { if (p.comma) out += ","; return; }
      out += (i && !p.tight ? " " : "") + p.show + (p.comma ? "," : "");
    });
    return out.trim().replace(/,+/g, ",").replace(/([^.!])$/, "$1.");
  };
  const annEn = (ps) => ps.filter((p) => p.en).map((p) => p.en).join(" ").replace(/(\d+) :(\d\d)/g, "$1:$2");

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
  // Original two-tone chime (soft bell): our own, not a copy of any real station sound.
  let CHIME = null;
  function chime() {
    if (CHIME) return CHIME;
    const notes = [[659.25, 0], [880, 0.42]], len = Math.round(SR * 1.35), out = new Float32Array(len);
    for (const [f, start] of notes) {
      const s0 = Math.round(start * SR);
      for (let i = 0; s0 + i < len; i++) {
        const t = i / SR, env = Math.min(1, t / 0.01) * Math.exp(-t * 3.2);
        out[s0 + i] += env * (0.32 * Math.sin(2 * Math.PI * f * t) + 0.1 * Math.sin(2 * Math.PI * f * 2 * t) + 0.04 * Math.sin(2 * Math.PI * f * 3 * t));
      }
    }
    return (CHIME = out);
  }
  const clips = new Map();
  const decode = (ab) => new Promise((res, rej) => { const p = actx().decodeAudioData(ab, res, rej); if (p && p.then) p.then(res, rej); });
  function resample(data, from, to) {
    if (from === to) return data;
    const n = Math.round(data.length * to / from), out = new Float32Array(n);
    for (let i = 0; i < n; i++) { const x = i * from / to, j = Math.floor(x), f = x - j; out[i] = (data[j] || 0) * (1 - f) + (data[j + 1] || 0) * f; }
    return out;
  }
  async function loadClip(text) {
    const s = slug(text);
    if (!s || !HAVE.has(s)) return null;
    if (clips.has(s)) return clips.get(s);
    const pr = fetch(`/audio/station/${s}.nl.mp3`).then((r) => (r.ok ? r.arrayBuffer() : Promise.reject()))
      .then(decode).then((b) => resample(b.getChannelData(0), b.sampleRate, SR)).catch(() => null);
    clips.set(s, pr);
    return pr;
  }
  // Build one WAV: chime + every piece with short gaps. Resolves { complete } (false when pieces are missing).
  async function render(ps) {
    const parts = await Promise.all(ps.map((p) => (p.nl ? loadClip(p.nl) : Promise.resolve("skip"))));
    const complete = parts.every((x) => x !== null);
    if (!complete) return { complete, url: null };
    const chunks = [chime(), new Float32Array(Math.round(SR * 0.35))];
    ps.forEach((p, i) => {
      if (parts[i] === "skip") return;
      chunks.push(parts[i], new Float32Array(Math.round(SR * (p.comma ? 0.28 : p.tight ? 0.02 : 0.06))));
    });
    const total = chunks.reduce((n, c) => n + c.length, 0), out = new Float32Array(total);
    let o = 0; for (const c of chunks) { out.set(c, o); o += c.length; }
    return { complete, url: URL.createObjectURL(wav(out, SR)) };
  }
  function playChimeOnly() {
    if (lastUrl) URL.revokeObjectURL(lastUrl);
    lastUrl = URL.createObjectURL(wav(chime(), SR)); player.src = lastUrl; player.play().catch(() => {});
  }

  /* ---------------- station layout ---------------- */
  const map = $(".st-map");
  const HALL_Y = 60, TOP = 132, MID = 376, BOT = 620;
  const islands = DATA.islands.map((isl, i) => ({ ...isl, cx: 105 + i * 158 }));
  const SPOTS = {};    // "7b" → { x, y, island, side }
  islands.forEach((isl, i) => isl.tracks.forEach((t, k) => {
    const side = k === 0 ? -1 : 1;
    ["a", "b"].forEach((sec) => { SPOTS[t + sec] = { track: t, sec, island: i, side, x: isl.cx + side * 17, y: sec === "a" ? (TOP + MID) / 2 : (MID + BOT) / 2, tx: isl.cx + side * 54 }; });
  }));
  const ALL_TRACKS = islands.flatMap((i) => i.tracks);
  let gTrains, gPlayer, gLabels;
  function drawStation() {
    map.replaceChildren();
    svgEl("rect", { x: 8, y: 18, width: 984, height: 86, rx: 28, class: "st-hall" }, map);
    const ht = svgEl("text", { x: 500, y: 50, class: "st-hall__label", "text-anchor": "middle" }, map); ht.textContent = "Stationshal · Utrecht Centraal";
    islands.forEach((isl, i) => {
      // tracks (rails) on both sides
      isl.tracks.forEach((t, k) => {
        const x = isl.cx + (k === 0 ? -54 : 54);
        svgEl("rect", { x: x - 16, y: TOP - 4, width: 32, height: BOT - TOP + 8, rx: 6, class: "st-bed" }, map);
        [-7, 7].forEach((d) => svgEl("line", { x1: x + d, y1: TOP, x2: x + d, y2: BOT, class: "st-rail" }, map));
      });
      svgEl("rect", { x: isl.cx - 34, y: TOP, width: 68, height: BOT - TOP, rx: 18, class: "st-island" }, map);
      svgEl("line", { x1: isl.cx - 30, y1: MID, x2: isl.cx + 30, y2: MID, class: "st-split" }, map);
      svgEl("rect", { x: isl.cx - 14, y: 96, width: 28, height: 44, rx: 6, class: "st-stair" }, map);
      const lab = svgEl("text", { x: isl.cx, y: 88, "text-anchor": "middle", class: "st-island__label" }, map);
      lab.textContent = isl.tracks.join(" | ");
      isl.tracks.forEach((t, k) => ["a", "b"].forEach((sec) => {
        const s = SPOTS[t + sec];
        const tl = svgEl("text", { x: isl.cx + (k === 0 ? -20 : 20), y: s.y - 118 * (sec === "a" ? 0.8 : 0.8) + 6, "text-anchor": "middle", class: "st-spot__label" }, map);
        tl.textContent = t + sec;
      }));
    });
    gTrains = svgEl("g", { class: "st-trains" }, map);
    // tap targets: one per track part
    Object.entries(SPOTS).forEach(([key, s]) => {
      const r = svgEl("rect", { x: s.side < 0 ? s.tx - 22 : islands[s.island].cx, y: s.sec === "a" ? TOP : MID, width: Math.abs(s.tx - islands[s.island].cx) + 22,
        height: (BOT - TOP) / 2, class: "st-hit", tabindex: "-1", "data-spot": key }, map);
      r.addEventListener("click", () => walkTo(key));
    });
    gLabels = svgEl("g", { class: "st-target-mark" }, map);
    gPlayer = svgEl("g", { class: "st-player" }, map);
    svgEl("circle", { r: 15, class: "st-player__body" }, gPlayer);
    svgEl("circle", { r: 4, cy: -3, cx: -5, class: "st-player__eye" }, gPlayer);
    svgEl("circle", { r: 4, cy: -3, cx: 5, class: "st-player__eye" }, gPlayer);
  }
  function drawGoButtons() {
    const box = $(".st-go__buttons"); box.replaceChildren();
    ALL_TRACKS.forEach((t) => ["a", "b"].forEach((sec) => {
      const b = make("button", "tile-word st-go__btn state-layer", t + sec);
      b.type = "button"; b.dataset.spot = t + sec; b.setAttribute("aria-label", `Spoor ${t}${sec}`);
      b.addEventListener("click", () => walkTo(t + sec));
      box.append(b);
    }));
  }

  /* ---------------- game state ---------------- */
  const LEVELS = DATA.levels;
  let level = LEVELS[0], roundNo = 0, round = null, raf = 0, lastTs = 0, subsOn = false;
  const WALK = 11;   // map units per game second
  const TEST_SPEED = Number(new URLSearchParams(location.search).get("speed")) || 0;   // for automated tests only
  window.LeerNLStation = { get round() { return round; } };                             // read-only peek for tests

  function placePlayer() { gPlayer.setAttribute("transform", `translate(${round.player.x} ${round.player.y})`); }
  // Path from where you are to a platform spot: up the stairs, along the hall, down again.
  function pathTo(key) {
    const p = round.player, s = SPOTS[key], pts = [];
    const cur = p.at ? SPOTS[p.at] : null;
    let isl = cur ? cur.island : null;
    if (isl === null && p.y > TOP - 10) isl = islands.reduce((best, x, i) => (Math.abs(x.cx - p.x) < Math.abs(islands[best].cx - p.x) ? i : best), 0);
    if (isl === s.island) { pts.push([s.x, s.y]); return pts; }
    if (isl !== null) { const cx = islands[isl].cx; pts.push([cx, Math.max(p.y, TOP + 8)], [cx, HALL_Y]); }
    else if (p.y > HALL_Y + 5) pts.push([p.x, HALL_Y]);
    const tx = islands[s.island].cx;
    pts.push([tx, HALL_Y], [tx, TOP + 8], [s.x, s.y]);
    return pts;
  }
  function walkTo(key) {
    if (!round || !round.running) return;
    unlock();
    round.player.path = pathTo(key); round.player.at = null; round.player.goal = key;
    root.querySelectorAll(".st-go__btn").forEach((b) => b.classList.toggle("is-goal", b.dataset.spot === key));
  }
  function stepPlayer(dg) {
    const p = round.player;
    let budget = WALK * dg;
    while (p.path && p.path.length && budget > 0) {
      const [tx, ty] = p.path[0], dx = tx - p.x, dy = ty - p.y, d = Math.hypot(dx, dy);
      if (d <= budget) { p.x = tx; p.y = ty; budget -= d; p.path.shift(); }
      else { p.x += dx / d * budget; p.y += dy / d * budget; budget = 0; }
    }
    if (p.path && !p.path.length) { p.path = null; p.at = p.goal; }
    const t = round.target;
    if (p.at === t.track + t.sec) { if (!round.arrivedAt) round.arrivedAt = round.time; } else round.arrivedAt = null;
    placePlayer();
  }

  /* ---------------- trains ---------------- */
  function freeTrack(used) { return pick(ALL_TRACKS.filter((t) => !used.has(t))); }
  function makeTrain(t0, used, opts = {}) {
    const d = opts.dest || pick(DATA.destinations.filter((x) => !opts.not || !opts.not.includes(x.nl)));
    const type = opts.type || pick(d.types);
    const t = opts.track || freeTrack(used); used.add(t);
    const time = opts.time || t0 + 60 * rnd(4, 14);
    return { dest: d, type, track: t, sec: opts.sec || pick(["a", "b"]), time, planTime: time, plan: null };
  }
  // Departure time with minutes ≥ 10 (so times are said as two clear numbers).
  function niceTime(sec) { let m = Math.floor(sec / 60); while (m % 60 < 10) m++; return m * 60; }

  /* ---------------- rounds ---------------- */
  function newRound() {
    stop();
    roundNo++;
    const used = new Set();
    const speed = level.speed;
    const dep = niceTime(60 * rnd(7 * 60, 20 * 60));
    const lead = 60 * (level.id === 1 ? 9 : level.id === 2 ? 8 : 7);
    const t0 = dep - lead;
    const kind = pick(level.events);
    // the train on your ticket
    let tdest = pick(DATA.destinations);
    if (kind === "transfer") tdest = pick(DATA.destinations.filter((d) => DATA.destinations.some((v) => (v.via || []).includes(d.nl))));
    const ticket = makeTrain(t0, used, { dest: tdest, time: dep });
    ticket.plan = { track: ticket.track, sec: ticket.sec };
    let target = ticket;           // the train you actually have to catch
    const events = [];             // { at (game s), ann: pieces, apply }
    const trains = [ticket];
    const say = (at, ann, apply) => events.push({ at, ann, apply });
    const first = t0 + 25;
    const knowsPlatform = level.board !== "blank";

    if (!knowsPlatform) say(first, A.plan(ticket));
    if (kind.includes("change")) {
      const from = { track: ticket.track, sec: ticket.sec };
      const to = { track: freeTrack(used), sec: pick(["a", "b"]) }; used.add(to.track);
      const at = t0 + Math.round(lead * (level.id === 1 ? 0.25 : 0.45));
      say(at, null, () => { ticket.track = to.track; ticket.sec = to.sec; ticket.changed = true; });
      events[events.length - 1].ann = () => A.change(ticket, from);
    }
    if (kind.includes("delay")) {
      const min = pick([5, 10, 15]);
      const at = t0 + Math.round(lead * 0.6);
      say(at, () => A.delay(ticket, min), () => { ticket.delay = min; ticket.time = dep + min * 60; });
    }
    if (kind.includes("ready")) {
      say(t0 + Math.round(lead * 0.8), () => A.ready(ticket));
    }
    if (kind === "cancel") {
      const altType = pick(ticket.dest.types);
      const alt = makeTrain(t0, used, { dest: ticket.dest, type: altType, time: niceTime(dep + 60 * rnd(3, 6)) });
      trains.push(alt);
      say(t0 + Math.round(lead * 0.4), () => A.cancel(ticket, alt), () => { ticket.cancelled = true; target = alt; round.target = alt; });
    }
    if (kind === "transfer") {
      const via = pick(DATA.destinations.filter((v) => (v.via || []).includes(ticket.dest.nl)));
      const alt = makeTrain(t0, used, { dest: via, time: niceTime(dep + 60 * rnd(2, 5)) });
      trains.push(alt);
      say(t0 + Math.round(lead * 0.4), () => A.transfer(ticket, alt), () => { ticket.cancelled = true; target = alt; round.target = alt; });
    }
    // "vertrekt over twee minuten" for your train (helpful in the first levels)
    if (level.id <= 2) say(null, () => A.soon(ticket));   // at = null: two minutes before your train leaves
    // other trains: board rows + distractor announcements
    for (let i = 0; i < 4; i++) trains.push(makeTrain(t0, used, { not: [ticket.dest.nl], time: niceTime(t0 + 60 * rnd(3, 16)) }));
    shuffle(trains.slice(1)).slice(0, level.distractors).forEach((tr, i) => {
      const at = t0 + Math.round(lead * (0.12 + 0.22 * (i + 1)));
      if (Math.random() < 0.5 && level.id >= 2) {
        const from = { track: tr.track, sec: tr.sec }, to = { track: freeTrack(used), sec: pick(["a", "b"]) }; used.add(to.track);
        say(at, () => A.change(tr, from), () => { tr.track = to.track; tr.sec = to.sec; tr.changed = true; });
      } else say(at, () => A.plan(tr));
    });
    trains.forEach((tr) => { if (!tr.plan) tr.plan = { track: tr.track, sec: tr.sec }; });
    events.sort((a, b) => (a.at ?? 1e9) - (b.at ?? 1e9));

    round = { t0, time: t0, speed: TEST_SPEED || speed, ticket, target, trains, events, kind, log: [], queue: [], playing: false, running: false, done: false,
      player: { x: 500, y: HALL_Y, at: null, path: null }, lastAnn: null };
    $(".st-result").hidden = true;
    renderTicket(); renderBoard(); renderTrains(); placePlayer(); showClock();
    $(".st-start span").textContent = "Start";
    $(".st-start").hidden = false; $(".st-replay").disabled = true;
    hideSub();
    root.querySelectorAll(".st-go__btn").forEach((b) => b.classList.remove("is-goal"));
    // preload this round's pieces
    events.forEach((e) => { const ps = typeof e.ann === "function" ? e.ann() : e.ann; (ps || []).forEach((p) => p.nl && loadClip(p.nl)); });
  }

  function start() {
    unlock();
    if (!round || round.done) newRound();
    round.running = true;
    $(".st-start").hidden = true;
    lastTs = 0;
    cancelAnimationFrame(raf); raf = requestAnimationFrame(tick);
  }
  function stop() { cancelAnimationFrame(raf); if (round) round.running = false; player.pause(); }

  function tick(ts) {
    if (!round || !round.running) return;
    const dt = lastTs ? Math.min(0.1, (ts - lastTs) / 1000) : 0; lastTs = ts;
    const dg = dt * round.speed;
    round.time += dg;
    stepPlayer(dg);
    // events
    for (const e of round.events) {
      if (e.fired) continue;
      const due = e.at != null ? round.time >= e.at : round.time >= round.ticket.time - 120 && !round.ticket.cancelled;
      if (!due) continue;
      e.fired = true;
      if (e.apply) e.apply();
      if (e.ann) announce(typeof e.ann === "function" ? e.ann() : e.ann);
      renderBoard();
    }
    renderTrains();
    showClock();
    // departure of the train you need
    if (round.time >= round.target.time) return finish();
    raf = requestAnimationFrame(tick);
  }

  /* ---------------- announcements ---------------- */
  function announce(ps) { round.queue.push(ps); round.log.push(ps); if (!round.playing) nextAnn(); }
  async function nextAnn() {
    const ps = round.queue.shift();
    if (!ps) { round.playing = false; return; }
    round.playing = true; round.lastAnn = ps; $(".st-replay").disabled = false;
    showSub(ps, false);
    const r = await render(ps);
    if (!r.complete) {
      showSub(ps, true);
      playChimeOnly();
      setTimeout(nextAnn, Math.min(9000, 1200 + annText(ps).length * 55));
      return;
    }
    if (lastUrl) URL.revokeObjectURL(lastUrl);
    lastUrl = r.url; player.src = r.url; player.playbackRate = 1;
    player.onended = () => setTimeout(nextAnn, 400);
    player.play().catch(() => setTimeout(nextAnn, 400));
  }
  async function replay() {
    if (!round || !round.lastAnn) return;
    unlock();
    const ps = round.lastAnn; showSub(ps, false);
    const r = await render(ps);
    if (!r.complete) { showSub(ps, true); return; }
    if (lastUrl) URL.revokeObjectURL(lastUrl);
    lastUrl = r.url; player.src = r.url; player.onended = null; player.play().catch(() => {});
  }
  function showSub(ps, missing) {
    const box = $(".st-sub");
    const show = subsOn || level.subtitles || missing;
    box.hidden = !show;
    $(".st-sub__nl").textContent = annText(ps);
    $(".st-sub__en").textContent = annEn(ps);
    $(".st-sub__en").hidden = !(level.subtitles || subsOn);
    $(".st-sub__missing").hidden = !missing;
  }
  function hideSub() { $(".st-sub").hidden = true; $(".st-sub__nl").textContent = ""; $(".st-sub__en").textContent = ""; }

  /* ---------------- rendering ---------------- */
  function trainLabel(tr) { return `${tr.type === "intercity" ? "Intercity" : "Sprinter"} naar ${tr.dest.nl}`; }
  function renderTicket() {
    const t = round.ticket;
    $(".st-ticket__train").textContent = `${trainLabel(t)} · ${hhmm(t.time)}`;
    $(".st-ticket__en").textContent = `${DATA.types[t.type].en} to ${t.dest.en}, leaves at ${hhmm(t.time)}` +
      (level.board === "blank" ? " — listen for the platform!" : ` — planned: platform ${t.plan.track}${t.plan.sec}`);
  }
  function renderBoard() {
    const tb = $(".st-board__table tbody"); tb.replaceChildren();
    const rows = round.trains.slice().sort((a, b) => a.planTime - b.planTime);
    rows.forEach((tr) => {
      const r = make("tr", tr === round.ticket ? "is-mine" : "");
      const live = level.board === "live";
      const time = hhmm(tr.planTime);
      const plat = level.board === "blank" ? "—" : live ? `${tr.track}${tr.sec}` : `${tr.plan.track}${tr.plan.sec}`;
      let note = "";
      if (live) note = tr.cancelled ? "Rijdt niet" : [tr.changed ? "Spoorwijziging" : "", tr.delay ? `+${tr.delay} min` : ""].filter(Boolean).join(" · ");
      [time, tr.dest.nl, plat, note].forEach((txt, i) => {
        const td = make("td", i === 2 && live && tr.changed ? "is-changed" : i === 3 && note ? "is-note" : "", txt);
        if (i === 1 || i === 3) td.lang = "nl";
        r.append(td);
      });
      tb.append(r);
    });
    $(".st-board__note").textContent = { live: "This board updates when something changes.", planned: "This board only shows the plan — changes are announced, not shown.",
      blank: "No platforms on this board. Listen!" }[level.board];
  }
  function renderTrains() {
    gTrains.replaceChildren();
    for (const tr of round.trains) {
      if (tr.cancelled) continue;
      const arrive = tr.time - (level.id >= 3 ? 70 : 150), gone = tr.time + 20;
      if (round.time < arrive || round.time > gone) continue;
      const s = SPOTS[tr.track + tr.sec];
      const leaving = round.time > tr.time ? (round.time - tr.time) / 20 : 0;
      const y0 = (tr.sec === "a" ? TOP + 8 : MID + 8) + leaving * 300;
      const g = svgEl("g", { class: `st-train st-train--${tr.type}${tr === round.target ? " is-target" : ""}` }, gTrains);
      svgEl("rect", { x: s.tx - 13, y: y0, width: 26, height: (MID - TOP) - 16, rx: 12 }, g);
      if (level.id <= 2) {
        const tx = svgEl("text", { x: s.tx, y: y0 + (MID - TOP) / 2, "text-anchor": "middle", class: "st-train__label",
          transform: `rotate(-90 ${s.tx} ${y0 + (MID - TOP) / 2})` }, g);
        tx.textContent = tr.dest.nl.replace(" Centraal", " C.");
      }
    }
  }
  function showClock() { $(".st-clock__time").textContent = hhmm(round.time); }

  /* ---------------- end of round ---------------- */
  function finish() {
    round.running = false; round.done = true; cancelAnimationFrame(raf);
    const tgt = round.target, p = round.player;
    const ok = !p.path && p.at === tgt.track + tgt.sec;
    const nearly = !ok && p.at && SPOTS[p.at].track === tgt.track;
    api.sfx(ok ? "correct" : "wrong");
    const box = $(".st-result"); box.hidden = false; box.replaceChildren();
    const arrivedEarly = ok ? (round.arrivedAt ? tgt.time - round.arrivedAt : 0) : 0;
    box.className = `st-result ${ok ? "is-ok" : "is-miss"}`;
    const head = make("div", "st-result__head");
    head.innerHTML = `${ICON(ok ? "check_circle" : "cancel", "icon st-result__icon")}`;
    const ht = make("div");
    ht.append(make("b", "headline-small", ok ? "Gehaald! · You made it!" : "Trein gemist · Missed it"));
    ht.append(make("span", "body-medium", ok
      ? `Je zit in de ${trainLabel(tgt).toLowerCase()} · You're on the train to ${tgt.dest.en}.`
      : `Je trein vertrok van spoor ${tgt.track}${tgt.sec} · Your train left from platform ${tgt.track}${tgt.sec}.` + (nearly ? " (Right track, wrong part — a or b!)" : "")));
    head.append(ht); box.append(head);
    // transcript: every announcement, piece by piece
    const tr = make("div", "st-transcript");
    tr.append(make("p", "label-large", "Wat werd er omgeroepen? · What was announced?"));
    round.log.forEach((ps) => {
      const row = make("div", "st-ann");
      const line = make("p", "body-large st-ann__nl", annText(ps)); line.lang = "nl";
      const chips = make("ol", "st-ann__chips");
      ps.filter((x) => x.show !== "" || x.nl).forEach((x) => {
        if (!x.nl) return;
        const li = make("li", "ontleding__w");
        const b = make("b", "", x.nl); b.lang = "nl";
        li.append(b, make("span", "", x.en)); chips.append(li);
      });
      row.append(line, chips); tr.append(row);
    });
    if (!round.log.length) tr.append(make("p", "body-medium", "—"));
    box.append(tr);
    const actions = make("div", "st-result__actions");
    const next = make("button", "btn btn--filled state-layer"); next.type = "button";
    const lastOfLevel = roundNo % level.rounds === 0;
    const nextLevel = LEVELS.find((l) => l.id === level.id + 1);
    next.innerHTML = `${ICON("arrow_forward")} ${ok && lastOfLevel && nextLevel ? `Niveau ${nextLevel.id} · Next level` : "Volgende rit · Next trip"}`;
    const nextOpen = nextLevel && (!window.LeerNL || !window.LeerNL.points || window.LeerNL.points.unlocked(`station-${nextLevel.id}`));
    if (ok && lastOfLevel && nextLevel && !nextOpen) next.innerHTML = `${ICON("arrow_forward")} Volgende rit · Next trip`;
    next.addEventListener("click", () => { if (ok && lastOfLevel && nextLevel && nextOpen) setLevel(nextLevel); else { newRound(); start(); } });
    actions.append(next); box.append(actions);
    box.scrollIntoView({ block: "nearest", behavior: "smooth" });
    $(".st-start").hidden = false; $(".st-start span").textContent = "Nieuwe rit · New trip";
  }

  /* ---------------- levels + controls ---------------- */
  function setLevel(l) {
    level = l; roundNo = 0;
    root.querySelectorAll(".st-level").forEach((b) => b.setAttribute("aria-pressed", String(Number(b.dataset.level) === l.id)));
    $(".st-level-info").textContent = `${l.info}`;
    newRound();
  }
  const lv = $(".st-levels");
  LEVELS.forEach((l) => {
    const b = make("button", "st-level state-layer"); b.type = "button"; b.dataset.level = l.id;
    b.innerHTML = `<span class="st-level__num">${l.id}</span><span><b lang="nl"></b><span class="st-level__en"></span></span>`;
    if (l.id >= 3) b.dataset.unlock = `station-${l.id}`;     // levels 3 and 4 open with points (app.js locks them)
    b.querySelector("b").textContent = l.nl; b.querySelector(".st-level__en").textContent = l.en;
    b.addEventListener("click", () => setLevel(l));
    lv.append(b);
  });
  $(".st-start").addEventListener("click", start);
  $(".st-replay").addEventListener("click", replay);
  $(".st-subs").addEventListener("click", () => {
    subsOn = !subsOn; $(".st-subs").setAttribute("aria-pressed", String(subsOn));
    if (round && round.lastAnn) showSub(round.lastAnn, false);
  });

  drawStation(); drawGoButtons(); setLevel(LEVELS[0]);
  if (window.LeerNL && window.LeerNL.refreshPoints) window.LeerNL.refreshPoints();   // lock the level buttons just made
})();
