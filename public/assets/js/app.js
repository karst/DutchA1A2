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
  const ICONS = "/assets/icons/icons.svg";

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
    player.playbackRate = rate();
    player.preservesPitch = true;
    // data-audio may list fallbacks: "a.nl.mp3|a.mp3" — the first file that exists plays.
    const sources = src.split("|");
    for (let i = 0; i < sources.length; i++) {
      try {
        player.src = sources[i];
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
      player.playbackRate = rate();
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

  window.LeerNL = {
    migrated,
    rate,
    toast,
    sfx,
    progress,
    stop() { player.pause(); stopActive(); },
  };

  // Theme page: show which lessons are done, open or still locked.
  const lessonRows = document.querySelectorAll("[data-lesson-row]");
  function paintRows() {
    let n = 0;
    lessonRows.forEach((row) => {
      const done = progress.done(row.dataset.lessonRow);
      const open = progress.open(row.dataset.requires);
      if (done) n++;
      row.classList.toggle("is-done", done);
      row.classList.toggle("is-closed", !done && !open);
      const use = row.querySelector(".lesson-row__status use");
      if (use) use.setAttribute("href", `${ICONS}#${done ? "check_circle" : open ? "chevron_right" : "lock"}`);
      const st = row.querySelector(".lesson-row__state");
      if (st) st.textContent = done ? "gedaan · done" : open ? "" : "op slot · locked";
    });
    const count = document.querySelector(".progress-count");
    if (count) count.textContent = n;
  }
  if (lessonRows.length) paintRows();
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
