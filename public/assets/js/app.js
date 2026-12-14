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
  // Small API for page scripts (pronunciation tools) so all audio follows the same rules.
  window.LeerNL = {
    rate,
    toast,
    stop() { player.pause(); stopActive(); },
  };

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
