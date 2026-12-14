/* ==========================================================================
   Kruiswoordpuzzel · Crossword.
   Words = site words of FINISHED lessons + the learner's imported words (woorden.js).
   A fresh grid is generated each time (greedy placement, best of several tries).
   Clues are English: a written description (data/kruiswoord.json) or the translation.
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".kw");
  if (!root) return;
  const api = window.LeerNL || { toast: () => {}, sfx: () => {}, progress: { done: () => true } };
  const WL = window.LeerNLWords;
  const SITE = JSON.parse(root.dataset.words || "[]");
  const CLUES = JSON.parse(root.dataset.clues || "{}");
  const $ = (s) => root.querySelector(s);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const fold = (s) => String(s).normalize("NFD").replace(/[̀-ͯ]/g, "").toUpperCase();
  const shuffle = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  /* ---------- the words this learner may get ---------- */
  function pool() {
    const out = new Map();
    const done = (id) => api.progress.done(id);
    SITE.forEach((w) => { if (done(w.lesson)) out.set(fold(w.a), { ...w, key: fold(w.a) }); });
    if (WL) {
      WL.imported().forEach((w) => {
        const hw = WL.headword(w.nl);
        if (!/^\p{L}{3,12}$/u.test(hw)) return;
        const key = fold(hw);
        if (out.has(key)) return;
        const site = SITE.find((s) => fold(s.a) === key);            // a site word the learner imported: use our clue
        if (site) { out.set(key, { ...site, key }); return; }
        const en = WL.cleanEn(w.en || "", 2);
        if (!en && !CLUES[hw.toLowerCase()]) return;                  // nothing to give as a clue
        out.set(key, { a: hw, en, art: WL.article(w.nl), clue: CLUES[hw.toLowerCase()] || null, key, mine: true });
      });
    }
    return [...out.values()];
  }

  /* ---------- generator ---------- */
  function place(words, target, maxSide) {
    const grid = new Map(); const placed = [];
    const B = { r0: 0, r1: 0, c0: 0, c1: 0 };
    const at = (r, c) => grid.get(r + "," + c);
    function fits(word, r, c, dr, dc) {
      let cross = 0;
      const r1 = r + dr * (word.length - 1), c1 = c + dc * (word.length - 1);
      if (Math.max(B.r1, r1) - Math.min(B.r0, r) + 1 > maxSide || Math.max(B.c1, c1) - Math.min(B.c0, c) + 1 > maxSide) return -1;
      if (at(r - dr, c - dc) || at(r + dr * word.length, c + dc * word.length)) return -1;   // must not touch ends
      for (let i = 0; i < word.length; i++) {
        const rr = r + dr * i, cc = c + dc * i, cur = at(rr, cc);
        if (cur) { if (cur.ch !== word[i] || cur[dr ? "down" : "across"]) return -1; cross++; continue; }
        // no side neighbours (would form two-letter junk words)
        if (at(rr + dc, cc + dr) || at(rr - dc, cc - dr)) return -1;
      }
      return cross;
    }
    function put(w, r, c, dr, dc) {
      const word = w.key;
      for (let i = 0; i < word.length; i++) {
        const k = (r + dr * i) + "," + (c + dc * i);
        const cell = grid.get(k) || { ch: word[i] };
        cell[dr ? "down" : "across"] = true;
        grid.set(k, cell);
      }
      placed.push({ ...w, r, c, dir: dr ? "down" : "across" });
      B.r0 = Math.min(B.r0, r); B.c0 = Math.min(B.c0, c);
      B.r1 = Math.max(B.r1, r + dr * (word.length - 1)); B.c1 = Math.max(B.c1, c + dc * (word.length - 1));
    }
    const first = words[0];
    put(first, 0, 0, 0, 1);
    for (const w of words.slice(1)) {
      if (placed.length >= target) break;
      if (placed.some((p) => p.key === w.key)) continue;
      const opts = [];
      for (const p of placed) {
        const pdr = p.dir === "down" ? 1 : 0, pdc = 1 - pdr;
        for (let i = 0; i < p.key.length; i++) for (let j = 0; j < w.key.length; j++) {
          if (p.key[i] !== w.key[j]) continue;
          const dr = pdc, dc = pdr;                                 // cross at right angles
          const r = p.r + pdr * i - dr * j, c = p.c + pdc * i - dc * j;
          const x = fits(w.key, r, c, dr, dc);
          if (x > 0) opts.push([x, r, c, dr, dc]);
        }
      }
      if (!opts.length) continue;
      const best = Math.max(...opts.map((o) => o[0]));
      const pick = shuffle(opts.filter((o) => o[0] === best))[0];
      put(w, pick[1], pick[2], pick[3], pick[4]);
    }
    const rs = [...grid.keys()].map((k) => +k.split(",")[0]), cs = [...grid.keys()].map((k) => +k.split(",")[1]);
    const r0 = Math.min(...rs), c0 = Math.min(...cs);
    return { placed: placed.map((p) => ({ ...p, r: p.r - r0, c: p.c - c0 })), rows: Math.max(...rs) - r0 + 1, cols: Math.max(...cs) - c0 + 1 };
  }
  const SIDE = { 6: 9, 10: 12, 15: 14 };          // biggest grid per puzzle size (fits a phone)
  function generate(words, target) {
    const maxSide = SIDE[target] || 14;
    words = words.filter((w) => w.key.length <= maxSide);
    let best = null;
    for (let t = 0; t < 80; t++) {
      // a mix of lengths; longer words first gives more crossings
      const pickN = shuffle(words).slice(0, Math.min(words.length, target * 3));
      const order = pickN.map((w) => [w, w.key.length + Math.random() * 4]).sort((a, b) => b[1] - a[1]).map((x) => x[0]);
      const g = place(order, target, maxSide);
      const s = g.placed.length * 100 - (g.rows * g.cols) / 4;
      if (!best || s > best.s) best = { ...g, s };
      if (g.placed.length >= target && t >= 10) break;
    }
    return best;
  }

  /* ---------- state + rendering ---------- */
  let P = null, cells = new Map(), active = null, dir = "across", target = 10;
  const keyOf = (r, c) => r + "," + c;
  function number(pz) {
    const starts = new Map();
    pz.placed.forEach((p) => { const k = keyOf(p.r, p.c); if (!starts.has(k)) starts.set(k, null); });
    const sorted = [...starts.keys()].sort((a, b) => { const [ar, ac] = a.split(",").map(Number), [br, bc] = b.split(",").map(Number); return ar - br || ac - bc; });
    sorted.forEach((k, i) => starts.set(k, i + 1));
    pz.placed.forEach((p) => (p.n = starts.get(keyOf(p.r, p.c))));
    pz.placed.sort((a, b) => a.n - b.n);
  }
  const clueText = (w) => w.clue || w.en || "?";
  function cellsOf(w) { const out = []; for (let i = 0; i < w.key.length; i++) out.push(keyOf(w.r + (w.dir === "down" ? i : 0), w.c + (w.dir === "across" ? i : 0))); return out; }
  function wordAt(k, d) { return P.placed.find((w) => w.dir === d && cellsOf(w).includes(k)); }

  function render() {
    const gridEl = $(".kw-grid");
    gridEl.replaceChildren(); cells = new Map();
    gridEl.style.setProperty("--cols", P.cols); gridEl.style.setProperty("--rows", P.rows);
    const letters = new Map(), nums = new Map();
    P.placed.forEach((w) => { cellsOf(w).forEach((k, i) => letters.set(k, w.key[i])); nums.set(keyOf(w.r, w.c), w.n); });
    for (let r = 0; r < P.rows; r++) for (let c = 0; c < P.cols; c++) {
      const k = keyOf(r, c);
      const div = document.createElement("div");
      if (!letters.has(k)) { div.className = "kw-cell kw-cell--block"; div.setAttribute("aria-hidden", "true"); gridEl.append(div); continue; }
      div.className = "kw-cell"; div.setAttribute("role", "gridcell");
      if (nums.has(k)) { const n = document.createElement("span"); n.className = "kw-cell__n"; n.textContent = nums.get(k); div.append(n); }
      const inp = document.createElement("input");
      inp.className = "kw-cell__in"; inp.maxLength = 2; inp.autocomplete = "off"; inp.setAttribute("autocapitalize", "characters"); inp.spellcheck = false;
      inp.setAttribute("aria-label", `Rij · Row ${r + 1}, kolom · column ${c + 1}`);
      inp.dataset.k = k;
      div.append(inp); gridEl.append(div);
      cells.set(k, { inp, div, ch: letters.get(k) });
      // tap a square that's already selected → switch between across and down
      let wasActive = false;
      inp.addEventListener("pointerdown", () => { wasActive = active === k && document.activeElement === inp; });
      inp.addEventListener("focus", () => select(k, null));
      inp.addEventListener("click", () => {
        const other = dir === "across" ? "down" : "across";
        if (wasActive && wordAt(k, other)) select(k, other);
        wasActive = false;
      });
      inp.addEventListener("input", () => onType(k));
      inp.addEventListener("keydown", (e) => onKey(e, k));
    }
    const list = (d) => P.placed.filter((w) => w.dir === d).map((w) => `<li data-w="${w.n}-${w.dir}" value="${w.n}"><button type="button" class="kw-clue state-layer"><b>${w.n}.</b> <span>${esc(clueText(w))}</span> <span class="kw-len">(${w.key.length})</span></button></li>`).join("");
    $(".kw-across").innerHTML = list("across"); $(".kw-down").innerHTML = list("down");
    root.querySelectorAll(".kw-clue").forEach((b) => b.addEventListener("click", () => {
      const [n, d] = b.parentElement.dataset.w.split("-"); const w = P.placed.find((x) => x.n === +n && x.dir === d);
      const first = cellsOf(w).find((k) => !cells.get(k).inp.value) || cellsOf(w)[0];
      dir = d; cells.get(first).inp.focus(); select(first, d);
    }));
    $(".kw-feedback").textContent = "";
    $(".kw-current__num").textContent = ""; $(".kw-current__clue").textContent = "Tap a square or a clue to start.";
  }
  function current() { return active && (wordAt(active, dir) || wordAt(active, dir === "across" ? "down" : "across")); }
  function select(k, d) {
    active = k;
    if (d) dir = d; else if (!wordAt(k, dir)) dir = dir === "across" ? "down" : "across";
    const w = current();
    cells.forEach((c) => c.div.classList.remove("is-word", "is-active"));
    root.querySelectorAll(".kw-cluelist li").forEach((li) => li.classList.remove("is-active"));
    if (!w) return;
    cellsOf(w).forEach((x) => cells.get(x).div.classList.add("is-word"));
    cells.get(k).div.classList.add("is-active");
    const li = root.querySelector(`[data-w="${w.n}-${w.dir}"]`); if (li) li.classList.add("is-active");
    $(".kw-current__num").textContent = `${w.n} ${w.dir === "across" ? "→ horizontaal" : "↓ verticaal"}`;
    $(".kw-current__clue").textContent = `${clueText(w)} (${w.key.length})${w.hintArt ? ` — ${w.art} …` : ""}`;
  }
  function step(k, delta) {
    const w = current(); if (!w) return null;
    const list = cellsOf(w), i = list.indexOf(k) + delta;
    return list[i] || null;
  }
  function onType(k) {
    const c = cells.get(k);
    let v = fold(c.inp.value).replace(/[^A-Z]/g, "");
    v = v.slice(-1);
    c.inp.value = v;
    c.div.classList.remove("is-wrong", "is-right");
    if (v) { const n = step(k, 1); if (n) cells.get(n).inp.focus(); }
    if (filled()) check(true);
  }
  function onKey(e, k) {
    const [r, c] = k.split(",").map(Number);
    const go = (rr, cc, d) => { const n = cells.get(keyOf(rr, cc)); if (n) { e.preventDefault(); if (d) dir = d; n.inp.focus(); select(keyOf(rr, cc), d); } };
    if (e.key === "Backspace" && !cells.get(k).inp.value) { const p = step(k, -1); if (p) { e.preventDefault(); cells.get(p).inp.value = ""; cells.get(p).inp.focus(); } }
    else if (e.key === "ArrowRight") go(r, c + 1, "across");
    else if (e.key === "ArrowLeft") go(r, c - 1, "across");
    else if (e.key === "ArrowDown") go(r + 1, c, "down");
    else if (e.key === "ArrowUp") go(r - 1, c, "down");
    else if (e.key === "Enter") { e.preventDefault(); check(false); }
  }
  const filled = () => [...cells.values()].every((c) => c.inp.value);
  function check(auto) {
    let wrong = 0, empty = 0;
    cells.forEach((c) => {
      c.div.classList.remove("is-wrong", "is-right");
      if (!c.inp.value) { empty++; return; }
      const ok = c.inp.value === c.ch;
      if (!ok) wrong++;
      if (!auto) c.div.classList.add(ok ? "is-right" : "is-wrong");
    });
    const fb = $(".kw-feedback");
    if (!wrong && !empty) {
      cells.forEach((c) => c.div.classList.add("is-right"));
      fb.textContent = "Helemaal goed! · All correct — well done!";
      api.sfx("correct"); api.toast("Puzzel opgelost! · Puzzle solved!");
      return;
    }
    if (auto) { fb.textContent = wrong ? "Bijna! Something isn't right yet — tap Controleer · Check." : ""; return; }
    api.sfx(wrong ? "wrong" : "correct");
    fb.textContent = wrong ? `${wrong} ${wrong === 1 ? "letter klopt" : "letters kloppen"} niet · ${wrong} wrong (red)` + (empty ? `, ${empty} still empty` : "") : `Tot nu toe goed · So far so good — ${empty} to go`;
  }
  function hintLetter() {
    const w = current(); if (!w) return api.toast("Kies eerst een woord · Pick a word first");
    const k = cellsOf(w).find((x) => cells.get(x).inp.value !== cells.get(x).ch);
    if (!k) return;
    const c = cells.get(k); c.inp.value = c.ch; c.div.classList.add("is-hint"); c.div.classList.remove("is-wrong");
    if (filled()) check(true);
  }
  function hintArt() {
    const w = current(); if (!w) return api.toast("Kies eerst een woord · Pick a word first");
    if (!w.art) return api.toast("Geen de/het-woord · Not a noun with de/het");
    w.hintArt = true; select(active, dir);
  }
  function reveal() {
    const w = current(); if (!w) return api.toast("Kies eerst een woord · Pick a word first");
    cellsOf(w).forEach((k) => { const c = cells.get(k); if (c.inp.value !== c.ch) { c.inp.value = c.ch; c.div.classList.add("is-hint"); c.div.classList.remove("is-wrong"); } });
    $(".kw-feedback").textContent = `${w.a}${w.art ? ` (${w.art} ${w.a})` : ""} = ${w.en}`;
    if (filled()) check(true);
  }

  function newPuzzle() {
    const words = pool();
    const empty = $(".kw-empty"), game = $(".kw-game");
    if (words.length < 6) {
      empty.hidden = false; game.hidden = true;
      empty.innerHTML = `You need a few more words first: finish some lessons, or <a href="/voortgang.php#woorden">import your Duolingo words</a>. (${words.length} word${words.length === 1 ? "" : "s"} so far.)`;
      return;
    }
    empty.hidden = true; game.hidden = false;
    P = generate(words, Math.min(target, words.length));
    number(P); render();
  }
  root.querySelectorAll("[data-size]").forEach((b) => b.addEventListener("click", () => {
    target = +b.dataset.size;
    root.querySelectorAll("[data-size]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    newPuzzle();
  }));
  $(".kw-new").addEventListener("click", newPuzzle);
  $(".kw-check").addEventListener("click", () => check(false));
  $(".kw-letter").addEventListener("click", hintLetter);
  $(".kw-art").addEventListener("click", hintArt);
  $(".kw-reveal").addEventListener("click", reveal);
  // buttons shouldn't steal the active cell
  root.querySelectorAll(".kw-actions .btn").forEach((b) => b.addEventListener("mousedown", (e) => e.preventDefault()));

  newPuzzle();
  window.LeerNLKruiswoord = { pool, generate, get puzzle() { return P; } };   // test hook
})();
