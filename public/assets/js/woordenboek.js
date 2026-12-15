/* ==========================================================================
   Woordenboek · Dictionary search (Dutch ⇄ English).
   Sources, in this order: the site's own lesson words (data-own), the learner's
   imported words (LeerNLWords, device only), FreeDict (loaded on first search).
   Every word is shown — the dictionary is never locked.
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".wb");
  if (!root) return;
  const W = window.LeerNLWords;
  const OWN = JSON.parse(root.dataset.own || "[]");
  const $ = (s) => root.querySelector(s);
  const input = $(".wb-input"), out = $(".wb-results"), status = $(".wb-status");
  const ICON = (n) => `<svg class="icon" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${n}"/></svg>`;
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const fold = (s) => String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[’']/g, "'");
  let dir = "both";

  /* ---------- index ---------- */
  const entry = (nl, en, extra = {}) => {
    const hw = W ? W.headword(nl) : nl;
    return { nl, en: String(en || ""), hw: fold(hw), full: fold(nl), enTok: fold(en).split(/\s*[,;·/]\s*|\s+\(|\)\s*/).map((t) => t.replace(/^(the|to|a|an)\s+/, "").trim()).filter(Boolean), enAll: fold(en), ...extra };
  };
  const own = OWN.map((o) => entry(o.nl, o.en, { kind: "own", o }));
  const mine = () => (W ? W.imported() : []).map((w) => entry(w.nl, w.en ? W.cleanEn(w.en) : "", { kind: "mine", source: w.source }));
  let dict = null, dictLoading = null;
  function loadDict() {
    if (dict || dictLoading) return dictLoading;
    // our own extra list (data/woorden-extra.json) first, then FreeDict; forms show their base: "wist (weten)"
    const get = (u) => fetch(u).then((r) => r.json()).then((d) => d.entries).catch(() => []);
    dictLoading = Promise.all([get("/data/woorden-extra.json"), get("/data/freedict-nl-en.json")])
      .then(([x, f]) => { dict = [...x.map(([nl, en, base]) => entry(base ? `${nl} (${base})` : nl, en, { kind: "dict" })), ...f.map(([nl, en]) => entry(nl, en, { kind: "dict" }))]; });
    return dictLoading;
  }

  /* ---------- matching ---------- */
  function lev(a, b, max) {
    if (Math.abs(a.length - b.length) > max) return max + 1;
    let prev = Array.from({ length: b.length + 1 }, (_, i) => i);
    for (let i = 1; i <= a.length; i++) {
      const cur = [i]; let best = i;
      for (let j = 1; j <= b.length; j++) {
        cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        best = Math.min(best, cur[j]);
      }
      if (best > max) return max + 1;
      prev = cur;
    }
    return prev[b.length];
  }
  // lower = better; null = no match
  function score(e, q, fuzzy) {
    let s = null;
    const take = (v) => { if (v !== null && (s === null || v < s)) s = v; };
    if (dir !== "en") {
      if (e.hw === q || e.full === q) take(0);
      else if (e.hw.startsWith(q) || e.full.startsWith(q)) take(2 + (e.hw.length - q.length) / 100);
      else if (q.length >= 3 && e.full.includes(q)) take(5);
    }
    if (dir !== "nl") {
      if (e.enTok.includes(q)) take(1);
      else if (e.enTok.some((t) => t.startsWith(q))) take(3);
      else if (q.length >= 3 && e.enAll.includes(q)) take(6);
    }
    if (s === null && fuzzy && q.length >= 4) {
      const max = q.length >= 7 ? 2 : 1;
      if (dir !== "en") { const d = lev(q, e.hw, max); if (d <= max) take(8 + d); }
      if (dir !== "nl" && s === null) { const d = Math.min(...e.enTok.slice(0, 4).map((t) => lev(q, t, max))); if (d <= max) take(9 + d); }
    }
    return s;
  }
  // fuzzy = also try near-misses (only used when no list has a real match)
  function find(list, q, limit, fuzzy = false) {
    const hits = list.map((e) => [score(e, q, fuzzy), e]).filter(([s]) => s !== null)
      .sort((a, b) => a[0] - b[0] || a[1].hw.length - b[1].hw.length || a[1].hw.localeCompare(b[1].hw));
    return { hits: hits.slice(0, limit).map((h) => h[1]), total: hits.length, fuzzy };
  }

  /* ---------- rendering ---------- */
  function mark(text, q) {
    const f = fold(text), i = q ? f.indexOf(q) : -1;
    if (i < 0 || f.length !== text.length) return esc(text);
    return esc(text.slice(0, i)) + "<mark>" + esc(text.slice(i, i + q.length)) + "</mark>" + esc(text.slice(i + q.length));
  }
  function audioPair(path, nl) {
    const btn = (variant, icon, cls, label) => `<button type="button" class="icon-btn ${cls} icon-btn--sm audio-btn state-layer" data-audio="/audio/${esc(path)}${variant}" aria-label="${label}: ${esc(nl)}" title="${label}">${ICON(icon).replace('class="icon"', 'class="icon icon--speaker"')}${ICON("graphic_eq").replace('class="icon"', 'class="icon icon--eq"')}</button>`;
    return `<div class="audio-pair">${btn(".nl.mp3|/audio/" + path + ".mp3", "hearing", "icon-btn--tonal audio-btn--native", "Luister (Nederlands) · Listen (Dutch)")}${btn(".mp3", "record_voice_over", "audio-btn--accent", "Zeg na (met accent) · Repeat (English accent)")}</div>`;
  }
  function item(e, q) {
    const li = document.createElement("li");
    li.className = "wb-item" + (e.kind === "own" ? " wb-item--own" : "");
    let meta = "";
    if (e.kind === "own") {
      const o = e.o;
      meta = `<span class="wb-item__meta">${o.say ? `<span class="wb-item__say">Zeg · Say: <b>${esc(o.say)}</b></span>` : ""}`
        + `<a class="wb-tag wb-tag--lesson" href="/les.php?id=${encodeURIComponent(o.lesson)}">Les ${esc(o.num)}</a>`
        + `${o.note ? `<span>${esc(o.note)}</span>` : ""}</span>`;
    } else if (e.kind === "mine") {
      meta = `<span class="wb-item__meta"><span class="wb-tag">${e.source === "duolingo" ? "Duolingo" : "Jouw lijst · Your list"}</span></span>`;
    }
    li.innerHTML = `<div class="wb-item__main"><span class="wb-item__nl" lang="nl">${mark(e.nl, q)}</span>`
      + `<span class="wb-item__en">${e.en ? mark(e.en, q) : "<i>(no translation)</i>"}</span>${meta}</div>`
      + (e.kind === "own" && e.o.audio ? audioPair(e.o.audio, e.nl) : "");
    return li;
  }
  function group(title, icon, res, q, more) {
    const sec = document.createElement("section");
    sec.className = "wb-group";
    sec.innerHTML = `<h2 class="title-medium">${ICON(icon)} ${title}${res.fuzzy ? ' <span class="body-medium en">· did you mean…?</span>' : ""}</h2>`;
    const ul = document.createElement("ul"); ul.className = "wb-list";
    res.hits.forEach((e) => ul.append(item(e, q)));
    sec.append(ul);
    if (res.total > res.hits.length && more) {
      const b = document.createElement("button");
      b.type = "button"; b.className = "btn btn--text btn--sm state-layer wb-more";
      b.textContent = `Meer · ${res.total - res.hits.length} more`;
      b.addEventListener("click", more);
      sec.append(b);
    }
    return sec;
  }

  let limitDict = 25;
  async function search() {
    const q = fold(input.value.trim());
    out.replaceChildren();
    if (!q) { status.textContent = ""; return; }
    if (!dict) { status.textContent = "Woordenboek laden… · Loading the dictionary…"; await loadDict(); if (fold(input.value.trim()) !== q) return; }
    const mineList = mine();
    let o = find(own, q, 50), m = find(mineList, q, 30), d = find(dict, q, limitDict);
    if (!o.total && !m.total && !d.total) { o = find(own, q, 50, true); m = find(mineList, q, 30, true); d = find(dict, q, limitDict, true); }
    out.replaceChildren();
    if (o.total) out.append(group('<span lang="nl">Uit de lessen</span> · From the lessons', "school", o, q));
    if (m.total) out.append(group('<span lang="nl">Jouw woorden</span> · Your words', "star", m, q));
    // don't repeat words the lessons already show
    const ownNl = new Set(o.hits.map((e) => e.full));
    d.hits = d.hits.filter((e) => !ownNl.has(e.full));
    if (d.hits.length) out.append(group('<span lang="nl">Woordenboek</span> · Dictionary (FreeDict)', "menu_book", d, q, () => { limitDict += 50; search(); }));
    const n = o.total + m.total + d.total;
    status.textContent = n ? "" : "Niets gevonden · Nothing found. Check the spelling, or try the other language.";
  }

  let t = 0;
  input.addEventListener("input", () => { limitDict = 25; clearTimeout(t); t = setTimeout(search, 140); });
  $(".wb-search").addEventListener("submit", (e) => { e.preventDefault(); search(); input.blur(); });
  root.querySelectorAll("[data-dir]").forEach((b) => b.addEventListener("click", () => {
    dir = b.dataset.dir;
    root.querySelectorAll("[data-dir]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    search();
  }));
  // ?q=word opens with a search (links from elsewhere)
  const q0 = new URLSearchParams(location.search).get("q");
  if (q0) { input.value = q0; search(); }
  // warm up the big list when the browser is idle
  (window.requestIdleCallback || ((f) => setTimeout(f, 1500)))(() => loadDict());
  window.LeerNLWoordenboek = { search, find: (q) => find([...own, ...(dict || [])], fold(q), 10) };   // test hook
})();
