/* ==========================================================================
   Dutch A1–A2 — shared front-end behaviour
   - M3 Expressive shapes (generated SVG paths + shape morphing)
   - Audio playback for [data-audio] buttons
   - Light/dark toggle (this visit only — nothing is stored)
   - Entrance animations + top app bar scroll state
   ========================================================================== */
(() => {
  "use strict";

  document.documentElement.classList.remove("no-js");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const ICONS = window.LEERNL_ICONS || "/assets/icons/icons.svg";

  /* ---------------- Shapes ----------------
     Each shape is a radial wave: r(θ) = 1 + amp · cos(lobes · θ).
     All shapes use the same sample count so any two can be morphed. */
  const SAMPLES = 180;
  const SHAPES = {
    circle:    { lobes: 0,  amp: 0 },
    cookie9:   { lobes: 9,  amp: 0.07 },
    sunny:     { lobes: 8,  amp: 0.045 },
    clover4:   { lobes: 4,  amp: 0.16 },
    flower:    { lobes: 6,  amp: 0.13 },
    softBurst: { lobes: 12, amp: 0.05 },
  };

  function radii(name) {
    const { lobes, amp } = SHAPES[name] || SHAPES.circle;
    const out = new Float32Array(SAMPLES);
    for (let i = 0; i < SAMPLES; i++) {
      const t = (i / SAMPLES) * Math.PI * 2;
      out[i] = (1 + amp * Math.cos(lobes * t)) / (1 + amp); // max radius = 1
    }
    return out;
  }

  function toPath(r) {
    let d = "";
    for (let i = 0; i < SAMPLES; i++) {
      const t = (i / SAMPLES) * Math.PI * 2 - Math.PI / 2;
      const x = 50 + 50 * r[i] * Math.cos(t);
      const y = 50 + 50 * r[i] * Math.sin(t);
      d += (i ? "L" : "M") + x.toFixed(2) + " " + y.toFixed(2);
    }
    return d + "Z";
  }

  document.querySelectorAll("path[data-shape]").forEach((p) => {
    const r = radii(p.dataset.shape);
    p._radii = r;
    p.setAttribute("d", toPath(r));
  });

  // Spring-like easing (slight overshoot, like M3 Expressive spatial springs)
  const springEase = (x) => {
    const c1 = 1.4, c3 = c1 + 1;
    return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
  };

  function morph(pathEl, toName, duration = 650) {
    if (!pathEl) return;
    const from = pathEl._radii || radii(pathEl.dataset.shape);
    const to = radii(toName);
    pathEl.dataset.shape = toName;
    if (reduceMotion) { pathEl._radii = to; pathEl.setAttribute("d", toPath(to)); return; }
    cancelAnimationFrame(pathEl._raf);
    const start = performance.now();
    const cur = new Float32Array(SAMPLES);
    const step = (now) => {
      const k = Math.min(1, (now - start) / duration);
      const e = springEase(k);
      for (let i = 0; i < SAMPLES; i++) cur[i] = from[i] + (to[i] - from[i]) * e;
      pathEl._radii = cur.slice();
      pathEl.setAttribute("d", toPath(cur));
      if (k < 1) pathEl._raf = requestAnimationFrame(step);
    };
    pathEl._raf = requestAnimationFrame(step);
  }

  // Gentle idle morph loop on the hero shape
  const hero = document.getElementById("hero-shape");
  if (hero && !reduceMotion) {
    const cycle = ["cookie9", "softBurst", "clover4", "sunny"];
    let i = 0;
    setInterval(() => {
      if (hero._busy) return;
      i = (i + 1) % cycle.length;
      morph(hero, cycle[i], 1200);
    }, 4000);
  }

  /* ---------------- Snackbar ---------------- */
  const snackbar = document.getElementById("snackbar");
  let snackTimer;
  function toast(msg) {
    if (!snackbar) return;
    snackbar.textContent = msg;
    snackbar.classList.add("is-open");
    clearTimeout(snackTimer);
    snackTimer = setTimeout(() => snackbar.classList.remove("is-open"), 3500);
  }

  /* ---------------- Audio ---------------- */
  const player = new Audio();
  player.preload = "none";
  let activeBtn = null;

  function stopActive() {
    if (!activeBtn) return;
    activeBtn.classList.remove("is-playing");
    activeBtn.setAttribute("aria-pressed", "false");
    const m = activeBtn.dataset.morph && document.querySelector(activeBtn.dataset.morph);
    if (m) { m._busy = false; }
    activeBtn = null;
  }

  player.addEventListener("ended", stopActive);

  function labelOf(btn) {
    return (btn.getAttribute("aria-label") || "").replace(/^[^:]*:\s*/, "");
  }

  async function play(btn) {
    const src = btn.dataset.audio;
    if (activeBtn === btn && !player.paused) { player.pause(); stopActive(); return; }
    player.pause();
    stopActive();
    activeBtn = btn;
    btn.classList.add("is-playing");
    btn.setAttribute("aria-pressed", "true");
    const m = btn.dataset.morph && document.querySelector(btn.dataset.morph);
    if (m) { m._busy = true; morph(m, "flower", 500); }
    // data-audio may list fallbacks: "a.nl.mp3|a.mp3" — the first file that exists plays.
    const sources = src.split("|");
    for (let i = 0; i < sources.length; i++) {
      try {
        player.src = sources[i];
        // a new src resets playbackRate to defaultPlaybackRate — so set both, after the src
        player.defaultPlaybackRate = player.playbackRate = rate();
        player.preservesPitch = true;
        await player.play();
        return;
      } catch (err) {
        if (err && err.name === "NotAllowedError") { stopActive(); return; } // autoplay rules; user can tap again
        if (activeBtn !== btn) return; // user tapped something else meanwhile
      }
    }
    stopActive();
    toast(`Audio voor “${labelOf(btn)}” komt nog — not recorded yet.`);
  }

  document.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-audio]");
    if (btn) play(btn);
  });

  /* ---------------- Slow mode (this visit only — nothing is saved) ---------------- */
  const SLOW = 0.75;
  const rate = () => (document.documentElement.dataset.slow === "on" ? SLOW : 1);
  document.querySelectorAll(".slow-toggle").forEach((b) => {
    b.addEventListener("click", () => {
      const on = document.documentElement.dataset.slow !== "on";
      document.documentElement.dataset.slow = on ? "on" : "off";
      document.querySelectorAll(".slow-toggle").forEach((x) => x.setAttribute("aria-pressed", String(on)));
      player.defaultPlaybackRate = player.playbackRate = rate();
      toast(on ? "Langzaam aan · Slow playback on (75%)" : "Normale snelheid · Normal speed");
    });
  });
  /* ---------------- Feedback sounds (synthesised, no files) ----------------
     correct: soft rising two-note chime · wrong: low, gentle descending tone */
  let actx = null;
  function tone(ctx, { freq, to, start, dur, type = "sine", vol = 0.05 }) {
    const o = ctx.createOscillator();
    const g = ctx.createGain();
    o.type = type;
    o.frequency.setValueAtTime(freq, start);
    if (to) o.frequency.exponentialRampToValueAtTime(to, start + dur);
    g.gain.setValueAtTime(0.0001, start);
    g.gain.exponentialRampToValueAtTime(vol, start + 0.015);
    g.gain.exponentialRampToValueAtTime(0.0001, start + dur);
    o.connect(g).connect(ctx.destination);
    o.start(start);
    o.stop(start + dur + 0.02);
  }
  function sfx(kind) {
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      if (actx.state === "suspended") actx.resume();
      const t = actx.currentTime + 0.01;
      if (kind === "correct") {
        tone(actx, { freq: 659.25, start: t, dur: 0.16, vol: 0.045 });          // E5
        tone(actx, { freq: 987.77, start: t + 0.09, dur: 0.28, vol: 0.04 });    // B5
        tone(actx, { freq: 1975.5, start: t + 0.09, dur: 0.18, vol: 0.008 });   // soft shimmer
      } else {
        tone(actx, { freq: 196, to: 155, start: t, dur: 0.32, type: "triangle", vol: 0.06 }); // G3 → ~D#3
        tone(actx, { freq: 98, to: 78, start: t, dur: 0.3, vol: 0.03 });                     // soft body
      }
    } catch { /* no audio available: silently skip */ }
  }

  // Small API for page scripts (lessons, pronunciation tools) so all audio follows the same rules.
  /* ---------------- Lesson progress (only in this browser) ---------------- */
  const PROGRESS_KEY = "leernl-voortgang";
  const progress = {
    all() { try { return JSON.parse(localStorage.getItem(PROGRESS_KEY)) || {}; } catch { return {}; } },
    done(id) { return !!this.all()[id]; },
    set(ids, on = true) {
      const p = this.all();
      [].concat(ids).forEach((id) => { if (on) p[id] = p[id] || Date.now(); else delete p[id]; });
      try { localStorage.setItem(PROGRESS_KEY, JSON.stringify(p)); } catch {}
    },
    clear() { try { localStorage.removeItem(PROGRESS_KEY); } catch {} },
    open(requires) { return !requires || this.done(requires); },
  };

  /* ---------------- Renamed ids (data/aliases.json via <meta name="leernl-aliases">) ----------------
     Moves data stored under an old lesson/word/profile name to the new name, once, on every device.
     Idempotent: only touches keys that still use an old name. spel.js waits for `migrated`. */
  const migrated = (async () => {
    let A = null;
    try { A = JSON.parse(document.querySelector('meta[name="leernl-aliases"]').content); } catch { return; }
    if (!A) return;
    const resolve = (map, id) => { const seen = new Set(); while (map && Object.prototype.hasOwnProperty.call(map, id) && !seen.has(id)) { seen.add(id); id = map[id]; } return id; };
    const moveLocal = (key, map, merge) => {
      if (!map || !Object.keys(map).length) return;
      try {
        const o = JSON.parse(localStorage.getItem(key)); if (!o) return;
        let changed = false; const out = {};
        Object.entries(o).forEach(([k, v]) => { const nk = resolve(map, k); if (nk !== k) changed = true; out[nk] = nk in out ? merge(out[nk], v) : v; });
        if (changed) localStorage.setItem(key, JSON.stringify(out));
      } catch {}
    };
    moveLocal(PROGRESS_KEY, A.lessons, (a, b) => Math.min(a, b));
    moveLocal("leernl-profiel", A.profile, (a, b) => a || b);
    if (!A.words || !Object.keys(A.words).length || !window.indexedDB) return;
    await new Promise((res) => {
      const r = indexedDB.open("leernl-zinnenmixer", 1);
      r.onupgradeneeded = () => r.result.createObjectStore("words");
      r.onerror = () => res();
      r.onsuccess = () => {
        const d = r.result, t = d.transaction("words", "readwrite"), s = t.objectStore("words");
        const c = s.openCursor();
        const moves = [];
        c.onsuccess = () => {
          const cur = c.result;
          if (cur) { const nk = resolve(A.words, cur.key); if (nk !== cur.key) moves.push([cur.key, nk, cur.value]); cur.continue(); return; }
          moves.forEach(([ok, nk, v]) => { const g = s.get(nk); g.onsuccess = () => { if (!g.result) s.put(v, nk); s.delete(ok); }; });
        };
        t.oncomplete = () => { d.close(); res(); }; t.onerror = () => { d.close(); res(); };
      };
    });
  })();

  /* ---------------- Points & milestones (data/milestones.json via <meta name="leernl-punten">) ----------------
     Stored in localStorage "leernl-punten" (also in the .leernl file):
       { since, legacy: [lessons done before points existed], awarded: { lessonId: { exerciseNo: bestRight } },
         debug: ±points from /debug, forced: { milestoneId: true }, seen: [celebrated ids], palette }
     Total = debug + 10 × Σ best right answers + bonus per finished lesson; a lesson finished before points
     existed counts as fully correct. Everything is derived, so merging/importing can't double-count. */
  const POINTS_KEY = "leernl-punten";
  const PDATA = (() => { try { return JSON.parse(document.querySelector('meta[name="leernl-punten"]').content); } catch { return null; } })();
  /* ---------------- Grades (SO / toets / examen) ----------------
     Dutch 1,0–10,0: linear from 1 to 5,5 below the pass mark, from 5,5 to 10 above it; a fail never shows 5,5.
     The grade of a test = its best number right (points slot 0 of the test id), so redoing can only raise it. */
  const grades = {
    grade(right, n, pass) {
      const p = n ? right / n : 0;
      let g = p < pass ? 1 + 4.5 * (p / pass) : 5.5 + 4.5 * ((p - pass) / (1 - pass));
      g = Math.round(g * 10) / 10;
      return p < pass ? Math.min(g, 5.4) : g;
    },
    fmt: (g) => g.toFixed(1).replace(".", ","),
    // ≤4,0 dark red · 4,1–5,4 red · 5,5–5,9 orange · 6,0–7,9 yellow · 8,0–9,9 green · 10 dark green
    cls(g) { return g <= 4 ? "grade--darkred" : g < 5.5 ? "grade--red" : g < 6 ? "grade--orange" : g < 8 ? "grade--yellow" : g < 10 ? "grade--green" : "grade--darkgreen"; },
    best(id) {   // null = never tried (reads the points storage directly: also used while `points` itself starts up)
      let st = {}; try { st = JSON.parse(localStorage.getItem(POINTS_KEY)) || {}; } catch {}
      const a = (st.awarded || {})[id]; return a && 0 in a ? Number(a[0]) || 0 : null;
    },
    // best right answers per part of an exam with parts (Examen A2: slots 1, 2, 3 = Lezen, Luisteren, KNM)
    partBest(id, slot) {
      let st = {}; try { st = JSON.parse(localStorage.getItem(POINTS_KEY)) || {}; } catch {}
      const a = (st.awarded || {})[id]; return a && slot in a ? Number(a[slot]) || 0 : null;
    },
    // The grade of a test, or null when not (fully) taken. An exam with parts: the average of its graded parts that can be
    // taken now (PDATA.tests[].parts), only when every one of them has a result. Others: best right → grade(n, pass).
    of(id, n, pass) {
      const t = ((PDATA && PDATA.tests) || []).find((x) => x.id === id);
      if (t && t.parts && t.parts.length) {
        const gs = t.parts.map((p) => { const b = grades.partBest(id, p.slot); return b === null ? null : grades.grade(b, p.n, p.pass); });
        return gs.includes(null) ? null : Math.round((gs.reduce((a, b) => a + b, 0) / gs.length) * 10) / 10;
      }
      const b = grades.best(id);
      return b === null ? null : grades.grade(b, n ?? (t && t.n), pass ?? (t && t.pass));
    },
    // weighted average of one level (SO 1×, toets 3×, examen 5×) → { avg, count } (avg null without grades)
    average(level) {
      let sum = 0, w = 0, count = 0;
      ((PDATA && PDATA.tests) || []).filter((t) => t.level === level).forEach((t) => {
        const g = grades.of(t.id, t.n, t.pass);
        if (g === null) return;
        sum += g * t.w; w += t.w; count++;
      });
      return { avg: w ? Math.round((sum / w) * 10) / 10 : null, count };
    },
    // A class is passed when its examen has a grade and the level average is 5,5 or higher (opens the next class)
    classPassed(level) {
      const exam = ((PDATA && PDATA.tests) || []).find((t) => t.level === level && t.kind === "examen");
      const a = grades.average(level);
      return !!exam && grades.of(exam.id, exam.n, exam.pass) !== null && a.avg !== null && a.avg >= 5.5;
    },
  };
  const points = (() => {
    const read = () => { try { return JSON.parse(localStorage.getItem(POINTS_KEY)) || {}; } catch { return {}; } };
    const write = (s) => { try { localStorage.setItem(POINTS_KEY, JSON.stringify(s)); } catch {} };
    const MS = (PDATA && PDATA.milestones) || [];
    function state() {
      const s = read();
      s.awarded = s.awarded || {}; s.forced = s.forced || {}; s.legacy = s.legacy || []; s.debug = Number(s.debug) || 0;
      s.palette = s.palette || "standaard";
      return s;
    }
    const slots = (id) => { const l = PDATA && PDATA.lessons[id]; return l ? (typeof l === "object" ? l.n : l) : 0; };
    const themeOf = (id) => { const l = PDATA && PDATA.lessons[id]; return l && typeof l === "object" ? l.t : null; };
    // points of all lessons (track = null) or only the lessons of one theme/track (e.g. "h")
    function sum(s, track) {
      const done = progress.all(), legacy = new Set(s.legacy);
      let t = 0;
      new Set([...Object.keys(done), ...Object.keys(s.awarded)]).forEach((id) => {
        if (track && themeOf(id) !== track) return;
        const right = Object.values(s.awarded[id] || {}).reduce((a, b) => a + (Number(b) || 0), 0);
        if (done[id] && legacy.has(id)) t += PDATA.bonus + Math.max(right, slots(id)) * PDATA.per;
        else t += right * PDATA.per + (done[id] ? PDATA.bonus : 0);
      });
      return t;
    }
    function total(s = state()) { return PDATA ? Math.max(0, Math.round(s.debug + sum(s, null))) : 0; }
    const byId = (id) => MS.find((m) => m.id === id);
    const have = (m, s, t) => (m.track ? sum(s, m.track) : t);
    // reached by points right now (without forcing / having been reached before)
    // test badges: passed · class milestones (e.g. A2): the previous class passed · others: points
    const reached = (m, s = state(), t = total(s)) => (m.test ? progress.done(m.test) : m.class ? grades.classPassed(m.class) : have(m, s, t) >= m.points);
    // open = forced, reached before (stays open when thresholds move), or reached now
    const unlocked = (id, s = state(), t = total(s)) => {
      const m = byId(id);
      return !m || !!s.forced[id] || (s.seen || []).includes(id) || reached(m, s, t);
    };
    const need = (id, t = total(), s = state()) => { const m = byId(id); return m ? Math.max(0, m.points - have(m, s, t)) : 0; };
    // first run: lessons already finished count as fully correct; don't celebrate what's already open
    (function init() {
      if (!PDATA) return;
      const s = state();
      if (s.since) return;
      s.since = Date.now();
      s.legacy = Object.keys(progress.all());
      const t = total(s);
      s.seen = MS.filter((m) => reached(m, s, t)).map((m) => m.id);
      write(s);
    })();
    function award(lessonId, exNo, right) {
      const s = state();
      const a = (s.awarded[lessonId] = s.awarded[lessonId] || {});
      if (right <= (a[exNo] || 0)) return false;
      a[exNo] = right; write(s); refresh(); return true;
    }
    return { state, write, total, unlocked, reached, need, award, byId, sum, milestones: MS, data: PDATA };
  })();
  progress.set = ((orig) => function (...args) { orig.apply(this, args); refresh(); })(progress.set);
  progress.clear = ((orig) => function () { orig.call(this); refresh(); })(progress.clear);

  const KIND_ICON = { game: "casino", mode: "lock_open", review: "replay", palette: "palette", badge: "emoji_events" };
  const PALETTES = { "palet-delft": "delft", "palet-tulp": "tulp", "palet-polder": "polder", "palet-heide": "heide", "palet-zee": "zee" };
  // "Thema 2 · halverwege" style label for where in the book a milestone opens
  const whereNl = (m) => m.track ? `Thema ${m.track}` : m.theme ? `Thema ${m.theme}` : "";
  const iconSvg = (n, cls = "icon") => `<svg class="${cls}" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${n}"/></svg>`;
  let lastTotal = null;
  const paintBars = (root) => root.querySelectorAll(".ms-bar > span[data-p]").forEach((b) => b.style.setProperty("--p", `${b.dataset.p}%`));

  function refresh() {
    if (!PDATA) return;
    const s = points.state(), t = points.total(s);
    // chip(s) in the top bar
    document.querySelectorAll("[data-points-chip]").forEach((c) => {
      c.querySelector(".points-chip__n").textContent = t.toLocaleString("nl-NL");
      if (lastTotal !== null && t > lastTotal) { c.classList.remove("is-bump"); void c.offsetWidth; c.classList.add("is-bump"); }
    });
    // newly reached milestones → celebrate once
    const seen = new Set(s.seen || []);
    const fresh = points.milestones.filter((m) => !seen.has(m.id) && (points.reached(m, s, t) || s.forced[m.id]));
    if (fresh.length) {
      s.seen = [...seen, ...fresh.map((m) => m.id)]; points.write(s);
      setTimeout(() => { sfx("correct"); toast(`Ontgrendeld · Unlocked: ${fresh.map((m) => m.nl).join(", ")}!`); }, lastTotal === null ? 400 : 1600);
    }
    // a colour theme that is no longer unlocked (debug reset) falls back to the standard colours
    const pal = Object.entries(PALETTES).find(([, v]) => v === s.palette);
    if (pal && !points.unlocked(pal[0], s, t)) { s.palette = "standaard"; points.write(s); }
    if (s.palette && s.palette !== "standaard") document.documentElement.dataset.palette = s.palette;
    else delete document.documentElement.dataset.palette;
    applyGates(s, t);
    renderMilestones(s, t);
    lastTotal = t;
  }

  // Elements with data-unlock="<milestone id>": cards, links and buttons that open with points.
  function applyGates(s, t) {
    document.querySelectorAll("[data-unlock]").forEach((el) => {
      const id = el.dataset.unlock, open = points.unlocked(id, s, t), m = points.byId(id);
      el.classList.toggle("is-locked", !open);
      let badge = el.querySelector(":scope > .lock-badge");
      if (!open) {
        const n = points.need(id, t);
        const isClass = !!(m && m.class), gate = m && m.gate;   // gate: a milestone opened by a test grade (e.g. "Examen A1 ≥ 5,5")
        if (el.tagName === "A" && el.hasAttribute("href")) { el.dataset.href = el.getAttribute("href"); el.removeAttribute("href"); }
        if (el.tagName === "BUTTON") el.disabled = true;
        el.setAttribute("aria-disabled", "true");
        el.title = gate ? `Op slot — ${gate} · Locked — ${gate}` : isClass ? `Op slot — rond ${m.class} af met gemiddeld 5,5 · Locked — finish ${m.class} with an average of 5.5` : `Op slot — nog ${n} punten · Locked — ${n} more points`;
        if (!badge) { badge = document.createElement("span"); badge.className = "lock-badge label-medium"; el.append(badge); }
        badge.innerHTML = gate ? `${iconSvg("lock")}<span>${gate}</span>` : isClass ? `${iconSvg("lock")}<span>${m.class} ≥ 5,5</span>` : `${iconSvg("lock")}<span>${n.toLocaleString("nl-NL")}</span>`;
        if (!el.dataset.lockBound) {
          el.dataset.lockBound = "1";
          el.addEventListener("click", (e) => {
            if (!el.classList.contains("is-locked")) return;
            e.preventDefault(); e.stopImmediatePropagation();
            if (gate) toast(`${m.nl} opent als je ${gate} haalt · Opens when you get ${gate.replace(",", ".")}.`);
            else if (m && m.class) toast(`${m.nl} opent als je ${m.class} afrondt met gemiddeld 5,5 of hoger · Opens when you finish ${m.class} with an average of 5.5+.`);
            else toast(`${m ? m.nl : "Dit"} opent bij ${m ? m.points : "?"} punten — nog ${points.need(id)} te gaan · Opens at ${m ? m.points : "?"} points.`);
          }, true);
        }
      } else {
        if (el.dataset.href) { el.setAttribute("href", el.dataset.href); delete el.dataset.href; }
        if (el.tagName === "BUTTON") el.disabled = false;
        el.removeAttribute("aria-disabled");
        if (badge) { badge.remove(); el.removeAttribute("title"); }
      }
    });
  }

  // A page that needs a milestone (body[data-unlock-page]) shows a lock card instead of its content.
  // Runs before the page's own (deferred) script, which then finds nothing to start.
  (function lockPage() {
    const id = document.body.dataset.unlockPage;
    if (!id || !PDATA || points.unlocked(id)) return;
    const m = points.byId(id), t = points.total(), n = points.need(id, t);
    if (m && m.gate) {    // opened by a test grade: the extra themes 9–10 open with a 5,5 for the Examen A1
      const main = document.createElement("main");
      main.id = "main"; main.className = "locked-page";
      main.innerHTML = `<div class="container"><div class="card lock-card locked-page__card">
        <div class="lock-card__icon" aria-hidden="true">${iconSvg("lock")}</div>
        <h1 class="headline-small"><span lang="nl">${m.nl} is nog op slot</span> <span class="en title-medium">· ${m.en} is still locked</span></h1>
        <p class="body-large" lang="nl">Haal eerst een 5,5 of hoger voor het Examen A1.</p>
        <p class="body-medium en">Get a 5.5 or higher on the A1 final exam first. You can redo the exam as often as you like.</p>
        <div class="lock-card__actions">
          <a class="btn btn--filled state-layer" href="/les/examen-a1">${iconSvg("school")} Naar het Examen A1 · To the exam</a>
          <a class="btn btn--text state-layer" href="/cijfers">${iconSvg("grading")} Cijferlijst · Grades</a>
        </div></div></div>`;
      document.getElementById("main").replaceWith(main);
      return;
    }
    if (m && m.class) {   // a class (A2) opens when the previous class is passed: examen taken + average ≥ 5,5
      const a = grades.average(m.class);
      const main = document.createElement("main");
      main.id = "main"; main.className = "locked-page";
      main.innerHTML = `<div class="container"><div class="card lock-card locked-page__card">
        <div class="lock-card__icon" aria-hidden="true">${iconSvg("lock")}</div>
        <h1 class="headline-small"><span lang="nl">${m.nl} is nog op slot</span> <span class="en title-medium">· ${m.en} is still locked</span></h1>
        <p class="body-large" lang="nl">Rond eerst ${m.class} af: maak het examen ${m.class} en haal gemiddeld een 5,5 of hoger.${a.avg !== null ? ` Je gemiddelde nu: <b>${grades.fmt(a.avg)}</b>.` : ""}</p>
        <p class="body-medium en">Finish ${m.class} first: take the ${m.class} exam and get an average of 5.5 or higher in your cijferlijst. Redo any SO or toets to raise it.</p>
        <div class="lock-card__actions">
          <a class="btn btn--filled state-layer" href="/cijfers">${iconSvg("grading")} Cijferlijst · Grades</a>
          <a class="btn btn--text state-layer" href="/a1">${iconSvg("school")} Naar ${m.class} · To ${m.class}</a>
        </div></div></div>`;
      document.getElementById("main").replaceWith(main);
      return;
    }
    const pct = m ? Math.min(100, Math.round((t / m.points) * 100)) : 0;
    const main = document.createElement("main");
    main.id = "main"; main.className = "locked-page";
    main.innerHTML = `<div class="container"><div class="card lock-card locked-page__card">
      <div class="lock-card__icon" aria-hidden="true">${iconSvg("lock")}</div>
      <h1 class="headline-small"><span lang="nl">${m.nl} is nog op slot</span> <span class="en title-medium">· ${m.en} is still locked</span></h1>
      <p class="body-large" lang="nl">Nog <b>${n.toLocaleString("nl-NL")}</b> punten${m.track ? ` in Thema ${m.track}` : ""}. Je hebt er nu ${(m.track ? points.sum(points.state(), m.track) : t).toLocaleString("nl-NL")} van de ${m.points.toLocaleString("nl-NL")}.</p>
      <p class="body-medium en">${n} more points to go. Earn 10 points for every correct answer in the lessons and a bonus for every lesson you finish.</p>
      <div class="ms-bar" role="progressbar" aria-valuemin="0" aria-valuemax="${m.points}" aria-valuenow="${t}"><span data-p="${pct}"></span></div>
      <div class="lock-card__actions">
        <a class="btn btn--filled state-layer" href="/a1">${iconSvg("school")} Naar de lessen · To the lessons</a>
        <a class="btn btn--text state-layer" href="/#mijlpalen">${iconSvg("emoji_events")} Mijlpalen · Milestones</a>
      </div></div></div>`;
    document.getElementById("main").replaceWith(main);
    paintBars(main);
  })();

  // Home page: total, next goal, all milestones, colour picker.
  function renderMilestones(s, t) {
    const box = document.querySelector("[data-milestones]");
    if (!box) return;
    const ms = points.milestones;
    const main = ms.filter((m) => !m.track && !m.test && !m.class);
    const next = main.find((m) => !points.unlocked(m.id, s, t));
    const prevPts = next ? Math.max(0, ...main.filter((m) => m.points < next.points).map((m) => m.points)) : 0;
    const pct = next ? Math.round(((t - prevPts) / Math.max(1, next.points - prevPts)) * 100) : 100;
    const fmt = (n) => n.toLocaleString("nl-NL");
    const head = `<div class="card ms-head">
      <div class="ms-total">${iconSvg("star", "icon ms-total__star")}<span class="display-small ms-total__n">${fmt(t)}</span><span class="title-medium">punten · points</span></div>
      ${next ? `<p class="body-large"><span lang="nl">Nog <b>${fmt(next.points - t)}</b> tot <b>${next.nl}</b></span> <span class="en body-medium">· ${fmt(next.points - t)} more for ${next.en}</span></p>
      <div class="ms-bar" role="progressbar" aria-valuemin="${prevPts}" aria-valuemax="${next.points}" aria-valuenow="${t}"><span data-p="${Math.max(0, Math.min(100, pct))}"></span></div>`
      : `<p class="body-large"><b lang="nl">Alles ontgrendeld!</b> <span class="en body-medium">· Everything unlocked!</span></p>`}
    </div>`;
    const items = ms.map((m) => {
      const open = points.unlocked(m.id, s, t);
      const go = open && m.href ? `<a class="btn btn--tonal btn--sm state-layer" href="${m.href}">Open ${iconSvg("arrow_forward")}</a>` : "";
      return `<li class="ms-item ms-item--${m.kind}${open ? " is-open" : ""}">
        <span class="ms-item__icon">${iconSvg(open ? KIND_ICON[m.kind] || "star" : "lock")}</span>
        <span class="ms-item__text"><b class="title-small" lang="nl">${m.nl}</b><span class="body-small en">${m.en} — ${m.desc || ""}</span></span>
        <span class="ms-item__pts label-large">${open ? iconSvg("check") : m.test ? `${iconSvg("school")}<small>${whereNl(m)}</small>` : m.class ? `${iconSvg("grading")}<small>${m.class} ≥ 5,5</small>` : `${m.estimated ? "≈ " : ""}${fmt(m.points)}${m.track ? `<small>${whereNl(m)}</small>` : m.theme ? `<small>${whereNl(m)}</small>` : ""}`}</span>${go}</li>`;
    }).join("");
    const pals = [["standaard", "Standaard", "Standard"], ...Object.entries(PALETTES).filter(([id]) => points.unlocked(id, s, t)).map(([id, v]) => [v, points.byId(id).nl.replace("Kleur: ", ""), points.byId(id).en.replace("Colour theme: ", "")])];
    const picker = `<div class="card ms-palette"><p class="label-large">${iconSvg("palette")} Kleuren · Colours</p>
      <div class="ms-palette__row">${pals.map(([v, nl, en]) => `<button type="button" class="ms-swatch state-layer" data-palette-pick="${v}" aria-pressed="${s.palette === v}"><span class="ms-swatch__dot ms-swatch__dot--${v}"></span><span>${nl}<span class="en"> · ${en}</span></span></button>`).join("")}</div>
      ${pals.length === 1 ? `<p class="body-small en">More colours open with points.</p>` : ""}</div>`;
    box.innerHTML = head + `<ul class="ms-list">${items}</ul>` + picker;
    paintBars(box);
    box.querySelectorAll("[data-palette-pick]").forEach((b) => b.addEventListener("click", () => {
      const st = points.state(); st.palette = b.dataset.palettePick; points.write(st); refresh();
    }));
  }

  // Home page: tiny average under each class card ([data-level-avg="A1"])
  function paintLevelAverages() {
    document.querySelectorAll("[data-level-avg]").forEach((el) => {
      const { avg, count } = grades.average(el.dataset.levelAvg);
      el.hidden = avg === null;
      if (avg === null) return;
      const chip = el.querySelector(".grade-chip");
      chip.className = `grade-chip label-medium ${grades.cls(avg)}`;
      chip.textContent = grades.fmt(avg);
      el.querySelector("[data-level-avg-n]").textContent = `${count} ${count === 1 ? "cijfer · grade" : "cijfers · grades"}`;
    });
  }

  // The Dutch "krul" (goedkeuringskrul, flourish of approval): what Dutch teachers draw instead of a check mark —
  // up into a loop, down into a hook, then a long swoosh to the right (shape after Wikipedia's Krul.svg). It draws
  // itself in red pen (CSS, pathLength 1), with a slightly different tilt each time so it looks hand-made. krulSvg() = markup for pages that build HTML strings.
  const KRUL_PATH = "M168 408 C 200 378, 260 322, 288 284 C 302 265, 285 248, 262 256 C 232 268, 200 310, 214 332 C 226 352, 268 360, 268 380 C 268 400, 242 440, 233 458 C 225 476, 245 482, 262 470 C 320 432, 380 370, 415 336";
  const krulSvg = () => `<svg class="krul" viewBox="160 245 265 240" aria-hidden="true" focusable="false"><path pathLength="1" d="${KRUL_PATH}"/></svg>`;
  function krul() {
    const t = document.createElement("template");
    t.innerHTML = krulSvg();
    const svg = t.content.firstElementChild;
    svg.style.setProperty("--krul-tilt", `${(Math.random() * 12 - 7).toFixed(1)}deg`);
    return svg;
  }

  window.LeerNL = {
    krul,
    krulSvg,
    grades,
    migrated,
    rate,
    toast,
    sfx,
    progress,
    points,
    refreshPoints: () => refresh(),
    stop() { player.pause(); stopActive(); },
  };

  refresh();
  paintLevelAverages();
  window.addEventListener("storage", (e) => { if (e.key === POINTS_KEY || e.key === PROGRESS_KEY) { refresh(); paintLevelAverages(); } });

  // Theme page: show which lessons are done, open or still locked.
  const lessonRows = document.querySelectorAll("[data-lesson-row]");
  function paintRows() {
    let n = 0;
    lessonRows.forEach((row) => {
      const done = progress.done(row.dataset.lessonRow);
      const open = progress.open(row.dataset.requires);
      if (done && !row.closest("[data-extra]") && !row.hasAttribute("data-test")) n++;   // A1 page: the extra themes aren't part of the A1 count; SO/toets aren't lessons
      row.classList.toggle("is-done", done);
      row.classList.toggle("is-closed", !done && !open);
      const use = row.querySelector(".lesson-row__status use");
      if (use) use.setAttribute("href", `${ICONS}#${done ? "check_circle" : open ? "chevron_right" : "lock"}`);
      const st = row.querySelector(".lesson-row__state");
      if (st) st.textContent = done ? "gedaan · done" : open ? "" : "op slot · locked";
      // SO / toets rows: the grade instead of done
      if (row.hasAttribute("data-test")) {
        const g = grades.of(row.dataset.lessonRow, Number(row.dataset.n), Number(row.dataset.pass));
        row.querySelector(".grade-chip")?.remove();
        if (g !== null) {
          if (st) st.textContent = "";
          const chip = document.createElement("span");
          chip.className = `grade-chip label-large ${grades.cls(g)}`; chip.textContent = grades.fmt(g); chip.title = "Je beste cijfer · Your best grade";
          row.querySelector(".lesson-row__status")?.before(chip);
        }
      }
    });
    const count = document.querySelector(".progress-count");
    if (count) count.textContent = n;
    paintDrawers(false);
  }
  // A1 page: one drawer per theme with its own count and bar. On load a drawer is open when the
  // theme is unlocked (its first lesson is open; the review track: its milestone is reached).
  function paintDrawers(initial) {
    document.querySelectorAll("[data-a1-theme]").forEach((d) => {
      const rows = d.querySelectorAll("[data-lesson-row]:not([data-test])");
      let n = 0;
      rows.forEach((r) => { if (progress.done(r.dataset.lessonRow)) n++; });
      const c = d.querySelector("[data-theme-count]");
      if (c) c.textContent = n;
      const bar = d.querySelector(".a1-theme__bar > span");
      if (bar) bar.style.setProperty("--p", `${rows.length ? Math.round((n / rows.length) * 100) : 0}%`);
      const locked = d.hasAttribute("data-extra") ? !!d.querySelector("summary.is-locked") : !progress.open(d.dataset.requires);
      d.classList.toggle("is-closed", locked);
      d.classList.toggle("is-complete", rows.length > 0 && n === rows.length);
      if (initial) d.open = !locked;
    });
  }
  if (lessonRows.length) { paintRows(); paintDrawers(true); }
  const resetBtn = document.querySelector(".progress-reset");
  let resetArmed = 0;
  if (resetBtn) resetBtn.addEventListener("click", () => {
    if (Date.now() - resetArmed > 4000) {
      resetArmed = Date.now(); resetBtn.classList.add("is-armed");
      toast("Tik nog een keer om je voortgang te wissen · Tap again to reset your progress.");
      setTimeout(() => resetBtn.classList.remove("is-armed"), 4000);
      return;
    }
    resetArmed = 0; resetBtn.classList.remove("is-armed");
    progress.clear(); paintRows();
    toast("Voortgang gewist · Progress reset.");
  });

  /* ---------------- Theme toggle (session only) ---------------- */
  const root = document.documentElement;
  const toggle = document.getElementById("theme-toggle");
  const mq = window.matchMedia("(prefers-color-scheme: dark)");
  const isDark = () => (root.dataset.theme ? root.dataset.theme === "dark" : mq.matches);

  function syncToggle() {
    if (!toggle) return;
    const dark = isDark();
    toggle.setAttribute("aria-label", dark ? "Switch to light theme" : "Switch to dark theme");
    toggle.querySelector("use").setAttribute("href", `${ICONS}#${dark ? "light_mode" : "dark_mode"}`);
    const nl = toggle.querySelector(".theme-nl"), en = toggle.querySelector(".theme-en");
    if (nl) nl.textContent = dark ? "Licht" : "Donker";
    if (en) en.textContent = dark ? "Light mode" : "Dark mode";
    document.querySelectorAll('meta[name="theme-color"]').forEach((m) => {
      m.setAttribute("content", dark ? "#1a120e" : "#fff8f5");
    });
  }
  if (toggle) {
    toggle.addEventListener("click", () => {
      root.dataset.theme = isDark() ? "light" : "dark";
      syncToggle();
    });
    mq.addEventListener("change", syncToggle);
    syncToggle();
  }

  /* ---------------- Navigation: drawer on small screens, rail on desktop ---------------- */
  (function navigation() {
    const nav = document.getElementById("app-nav"), btn = document.querySelector(".nav-toggle"), scrim = document.querySelector(".nav-scrim");
    if (!nav || !btn) return;
    const wide = window.matchMedia("(min-width: 1024px)");
    const isOpen = () => root.classList.contains("nav-open");
    const sync = () => { if (wide.matches || isOpen()) nav.removeAttribute("inert"); else nav.setAttribute("inert", ""); };
    function set(open, focus = true) {
      root.classList.toggle("nav-open", open);
      btn.setAttribute("aria-expanded", String(open));
      if (scrim) scrim.hidden = !open;
      sync();
      if (open && focus) (nav.querySelector('[aria-current="page"]') || nav.querySelector("a")).focus();
      else if (!open && focus && nav.contains(document.activeElement)) btn.focus();
    }
    btn.addEventListener("click", () => set(!isOpen()));
    nav.querySelector(".nav-close")?.addEventListener("click", () => set(false));
    scrim?.addEventListener("click", () => set(false));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && isOpen()) set(false); });
    nav.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => { if (isOpen()) set(false, false); }));
    wide.addEventListener("change", () => { if (isOpen()) set(false, false); sync(); });
    sync();
  })();

  /* ---------------- Top app bar ---------------- */
  const bar = document.getElementById("topbar");
  const onScroll = () => bar && bar.classList.toggle("is-scrolled", window.scrollY > 8);
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------------- Entrance motion ---------------- */
  const items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          en.target.classList.add("is-visible");
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.12 });
    items.forEach((el, i) => {
      el.style.transitionDelay = `${(i % 3) * 70}ms`;
      io.observe(el);
    });
  } else {
    items.forEach((el) => el.classList.add("is-visible"));
  }
})();
