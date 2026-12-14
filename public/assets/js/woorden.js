/* ==========================================================================
   Woordenschat · the learner's own vocabulary, shared by the dictionary,
   the crossword, the Zinnenmixer and the progress page. Also loaded by the
   Node test (tools/test/progress-file.mjs) — no DOM needed for the parsers.

   - Imported words (Duolingo via duome.eu, or a pasted list) live ONLY in this
     browser: localStorage "leernl-woorden" = { duome: {user, at, words: [[nl, en, skill]]} | null,
     manual: [[nl, en]] }. They travel in the .leernl file as woorden.json (format v3).
   - Unlocked word = it belongs to a finished lesson, or it was imported.
   ========================================================================== */
(function (root) {
  "use strict";
  const KEY = "leernl-woorden";

  /* ---------- text helpers ---------- */
  const ENT = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " ", "#039": "'", "#39": "'" };
  const decode = (s) => String(s).replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (m, e) => {
    if (e[0] === "#") { const n = e[1] === "x" || e[1] === "X" ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10); return Number.isFinite(n) ? String.fromCodePoint(n) : m; }
    return ENT[e.toLowerCase()] ?? m;
  });
  const norm = (s) => String(s).toLowerCase().normalize("NFC").replace(/[.,!?¿¡…]+$/u, "").replace(/\s+/g, " ").trim();
  /** "de school" → "school"; "gaan · hij gaat" → "gaan"; "Wil je wat drinken?" stays a phrase. */
  function headword(nl) {
    return String(nl).split(" · ")[0].trim().replace(/^(de|het)\s+(?=\S+$)/i, "").replace(/[.,!?]+$/, "");
  }
  function article(nl) { const m = String(nl).trim().match(/^(de|het)\s+\S+$/i); return m ? m[1].toLowerCase() : null; }
  const isPhrase = (w) => /\s/.test(headword(w));

  /* ---------- English translations from duome / Duolingo are noisy ----------
     "ze - she, they, uruguay, it, them, vitamins, they're" → keep the first few sensible ones. */
  const FRAGMENT = new Set(["ve", "ll", "d", "ly", "s", "t", "o", "re", "m", "th", "da"]);
  function cleanEn(str, max = 3) {
    const out = [], seen = new Set();
    for (let t of decode(str).split(/,(?![^(]*\))/)) {
      t = t.replace(/[―—].*$/, "").trim();
      if (!t || FRAGMENT.has(t.toLowerCase())) continue;
      if (/['’]s$|s['’]$|^['’]/.test(t)) continue;                       // possessives: man's, boys'
      if (/n['’]t$|['’](ve|ll|d|re|m)$/i.test(t)) continue;              // contractions: didn't, you're
      if (/\(name\)/i.test(t)) continue;
      const k = t.toLowerCase();
      if (seen.has(k)) continue;
      seen.add(k); out.push(t);
      if (out.length >= max) break;
    }
    return out.join(", ");
  }

  /* ---------- duome.eu pages ---------- */
  function parseProfile(html) {
    const g = (re) => { const m = String(html).match(re); return m ? m : null; };
    const id = g(/<small class="uin">(\d+)<\/small>/) || g(/<!--\s*[^/]+\/\s*(\d+)\s*\//);
    const user = g(/<h1 class="username">([^<]+)<\/h1>/);
    const words = g(/aria-label="(\d+) words"/);
    const skills = g(/<b>Skills:<\/b>\s*(\d+)\/(\d+)/);
    const course = g(/Learning\s+([A-Za-z ]+?)\s*<span class="cCCC">from\s+([A-Za-z ]+?)<\/span>/);
    return {
      id: id ? id[1] : null, user: user ? decode(user[1]).trim() : null,
      words: words ? Number(words[1]) : null, skills: skills ? [Number(skills[1]), Number(skills[2])] : null,
      course: course ? { learning: course[1], from: course[2] } : null,
    };
  }
  /** The word list (by skill) → [{nl, en, skill, learned}]. Learned words have no "cCCC" (grey) class. */
  function parseWords(html) {
    html = String(html);
    const marks = [...html.matchAll(/<a name="s(\d+)"><\/a>/g)].map((m) => [m.index, Number(m[1])]);
    const skillAt = (i) => { let s = null; for (const [at, n] of marks) { if (at > i) break; s = n; } return s; };
    const out = [];
    for (const m of html.matchAll(/<li class="([^"]*)">([\s\S]*?)<\/li>/g)) {
      const a = m[2].match(/<span class="([^"]*\bwA\b[^"]*)">([^<]*)<\/span>/);
      if (!a) continue;
      const t = m[2].match(/<span class="[^"]*\bwT\b[^"]*">\s*-?\s*([^<]*)<\/span>/);
      const nl = decode(a[2]).trim();
      if (!nl) continue;
      out.push({ nl, en: t ? decode(t[1]).trim() : "", skill: skillAt(m.index), learned: !/\bcCCC\b/.test(m[1]) && !/\bcCCC\b/.test(a[1]) });
    }
    return out;
  }

  /* ---------- a pasted list ----------
     One word per line: "appel - apple", "appel = apple", "appel: apple", "appel<TAB>apple" or just "appel".
     Also copes with text copied from duome (skill headings, translations wrapped onto the next line). */
  function parseList(text) {
    const out = [];
    for (let line of String(text).replace(/\r/g, "").split("\n")) {
      line = line.trim();
      if (!line) continue;
      if (/^\d+\s+\S/.test(line) || /duome\.eu|^\d+ of \d+/i.test(line)) continue;     // skill headings, page footers
      const prev = out[out.length - 1];
      const sep = line.match(/^(.+?)\s*(?:\t| [-–—=] |: )\s*(.*)$/);
      if (!sep && prev && /,\s*$/.test(prev[1])) { prev[1] += " " + line; continue; }   // wrapped translation
      const nl = (sep ? sep[1] : line).trim(), en = sep ? sep[2].trim() : "";
      if (nl.length > 60 || /[<>{}]/.test(nl)) continue;
      out.push([nl, en]);
    }
    return out;
  }

  /* ---------- this browser's store ---------- */
  const clean = (o) => {
    const rows = (a, n) => (Array.isArray(a) ? a : []).filter((r) => Array.isArray(r) && typeof r[0] === "string" && r[0].trim())
      .map((r) => n === 3 ? [r[0].trim(), String(r[1] || ""), Number(r[2]) || null] : [r[0].trim(), String(r[1] || "")]);
    if (!o || typeof o !== "object") return { duome: null, manual: [] };
    const d = o.duome && typeof o.duome === "object" ? { user: String(o.duome.user || ""), at: Number(o.duome.at) || 0, words: rows(o.duome.words, 3) } : null;
    return { duome: d && d.words.length ? d : null, manual: rows(o.manual, 2) };
  };
  const store = {
    read() { try { return clean(JSON.parse(localStorage.getItem(KEY))); } catch { return clean(null); } },
    write(o) { try { const c = clean(o); if (!c.duome && !c.manual.length) localStorage.removeItem(KEY); else localStorage.setItem(KEY, JSON.stringify(c)); } catch {} },
    clear() { try { localStorage.removeItem(KEY); } catch {} },
  };
  /** Merge two stores (import "Samenvoegen"): newest duome import wins, manual lists are combined. */
  function merge(a, b) {
    a = clean(a); b = clean(b);
    const duome = !a.duome ? b.duome : !b.duome ? a.duome : (b.duome.at > a.duome.at ? b.duome : a.duome);
    const seen = new Set(), manual = [];
    [...a.manual, ...b.manual].forEach((r) => { const k = norm(r[0]); if (!seen.has(k)) { seen.add(k); manual.push(r); } });
    return { duome, manual };
  }
  /** All imported words as [{nl, en, source, skill}] (duplicates removed). */
  function imported(o = store.read()) {
    const seen = new Set(), out = [];
    const add = (nl, en, source, skill) => { const k = norm(nl); if (seen.has(k)) return; seen.add(k); out.push({ nl, en, source, skill }); };
    (o.duome ? o.duome.words : []).forEach(([nl, en, sk]) => add(nl, en, "duolingo", sk));
    o.manual.forEach(([nl, en]) => add(nl, en, "lijst"));
    return out;
  }
  /** Set of normalised Dutch words the learner imported (with and without de/het). */
  function knownSet(o = store.read()) {
    const s = new Set();
    imported(o).forEach((w) => { s.add(norm(w.nl)); s.add(norm(headword(w.nl))); });
    return s;
  }
  /** Is this site word unlocked? (finished lesson, or imported) */
  function unlocked(word, { done = () => false, known = knownSet() } = {}) {
    if (!word) return false;
    if (word.lesson === "profiel" || word.always) return true;
    if (word.lesson && done(word.lesson)) return true;
    return known.has(norm(word.nl)) || known.has(norm(headword(word.nl)));
  }

  const api = { KEY, decode, norm, headword, article, isPhrase, cleanEn, parseProfile, parseWords, parseList, clean, store, merge, imported, knownSet, unlocked };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.LeerNLWords = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
