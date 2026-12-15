#!/usr/bin/env node
/* Zinnenmixer sentence check: every template (spel.json + spel-duo.json) against the word categories.
   node tools/test/zinnen.mjs            → checks, exits 1 on an error
   node tools/test/zinnen.mjs --sample   → also prints 40 random sentences to read through (--duo: only spel-duo.json ones)

   Rules (Dutch side, per slot whose category has a `kind` in spel-duo.json):
   - count noun  → needs a determiner before it (een, geen, mijn, de …): "Ik zie een hond", never "Ik zie hond"
   - plural noun → needs a number or determiner before it: "Ik zie drie honden"
   - een/geen    → only before a count noun; a number → only before a plural
   - adjective   → only after "is"/"zijn" at the end (predicate: no -e ending needed)
   - verb (act)  → only after a form of gaan ("Ik ga zwemmen")
   English side: "a {X}" only for count nouns; "{X} is" never with a word that looks plural;
   and every generated sentence: a/an right (real aAn from spel.js), capital first, ends with . or ?.
   Plain words in templates must be game words or words in spel-duo.json (so they can be recorded). */
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const read = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), "utf8"));
const game = read("public/data/spel.json"), duo = read("public/data/spel-duo.json");
const src = fs.readFileSync(path.join(ROOT, "public/assets/js/spel.js"), "utf8");
const aAnSrc = src.match(/const aAn = (\(x\) => [^\n]+);/);
if (!aAnSrc) { console.error("✗ aAn() not found in spel.js"); process.exit(1); }
const aAn = eval(aAnSrc[1]);

const errors = [], warn = [];
const err = (m) => errors.push(m);
const low = (s) => s.toLowerCase();

// words per category: game words (+ extra categories from spel-duo for the same word) and spel-duo words
const duoBy = new Map(duo.words.map((w) => [low(w.nl), w]));
const seen = new Set();
duo.words.forEach((w) => { if (seen.has(low(w.nl))) err(`spel-duo: "${w.nl}" twice`); seen.add(low(w.nl)); });
const all = new Map();
game.words.forEach((w) => all.set(low(w.nl), { ...w, cats: [...new Set([...(w.cats || []), ...((duoBy.get(low(w.nl)) || {}).cats || [])])] }));
duo.words.forEach((w) => { if (!all.has(low(w.nl))) all.set(low(w.nl), { ...w, cats: w.cats || [] }); });
const byCat = {};
all.forEach((w) => w.cats.forEach((c) => (byCat[c] = byCat[c] || []).push(w)));
const kindOf = (c) => (duo.kinds[c] || {}).kind || null;
for (const c of Object.keys(duo.kinds)) if (!byCat[c]) warn.push(`category "${c}" has no words`);

// profile templates fill me_* slots from the learner's profile; only check the shared ones here
const templates = [...game.templates.map((t) => ({ ...t, from: "spel.json" })), ...duo.templates.map((t) => ({ ...t, from: "spel-duo.json" }))];
const DET = new Set(["een", "geen", "mijn", "jouw", "je", "zijn", "haar", "onze", "ons", "jullie", "hun", "de", "het", "uw"]);
const GAAN = new Set(["ga", "gaat", "gaan", "ging", "gingen"]);
const SLOT = /^\{([a-z_]+?)(\d*)\}([.,!?]*)$/;
let combos = 0;
const samples = [];

for (const t of templates) {
  const where = `[${t.from}] "${t.nl}"`;
  const toks = t.nl.split(" ");
  const en = t.en.split(" ");
  if (t.gloss) Object.keys(t.gloss).forEach((i) => { if (+i >= toks.length) err(`${where}: gloss index ${i} past the end`); });
  // slots must be the same on both sides
  const slotsNl = (t.nl.match(/\{[a-z_]+\d*\}/g) || []).sort().join(), slotsEn = (t.en.match(/\{[a-z_]+\d*\}/g) || []).sort().join();
  if (slotsNl !== slotsEn) err(`${where}: slots differ between Dutch and English`);
  toks.forEach((tok, i) => {
    const m = tok.match(SLOT);
    if (!m) {
      const word = low(tok.replace(/[.,!?]+$/, ""));
      if (!all.has(word)) err(`${where}: "${word}" is not a game word or a spel-duo word (it can't be recorded)`);
      return;
    }
    const cat = m[1], kind = kindOf(cat);
    if (!byCat[cat]) { err(`${where}: no words in category {${cat}}`); return; }
    const prev = i ? low(toks[i - 1]) : "";
    const prevSlot = i ? toks[i - 1].match(SLOT) : null;
    const prevNum = prev === "twee" || (prevSlot && kindOf(prevSlot[1]) === "num");
    const atEnd = i === toks.length - 1 || /[.?!]$/.test(tok);
    if (["een", "geen"].includes(prev) && kind && kind !== "count") err(`${where}: "${prev}" before {${cat}} (${kind}) — only count nouns`);
    if (prevNum && kind && kind !== "plural") err(`${where}: number before {${cat}} (${kind}) — only plurals`);
    if (kind === "count" && !DET.has(prev)) err(`${where}: {${cat}} is a count noun — needs een/geen/mijn/de … before it`);
    if (kind === "plural" && !prevNum && !DET.has(prev)) err(`${where}: {${cat}} is plural — needs a number or determiner`);
    if (kind === "adj" && !(["is", "zijn", "ben", "bent"].includes(prev) && atEnd)) err(`${where}: {${cat}} is an adjective — only "is …" at the end (no -e then)`);
    if (kind === "verb" && !GAAN.has(prev) && !GAAN.has(low(toks[i - 2] || "")) && !GAAN.has(low(toks[i - 3] || ""))) err(`${where}: {${cat}} is an infinitive — only after gaan`);
  });
  // English: "a {X}" only for count nouns; "{X} is" not with plural-looking English
  en.forEach((tok, i) => {
    const m = tok.match(SLOT); if (!m) return;
    const kind = kindOf(m[1]);
    if (low(en[i - 1] || "") === "a" && kind && kind !== "count") err(`${where}: English "a {${m[1]}}" but ${m[1]} is ${kind}`);
    if (low(en[i + 1] || "") === "is" && ["count", "mass"].includes(kind)) (byCat[m[1]] || []).forEach((w) => {
      if (/[^s]s$/.test(w.en) && !/(ss|us|is|os)$/.test(w.en)) err(`${where}: "${w.en} is" — ${w.nl} looks plural in English`);
    });
  });
  // every combination (names/places: first two only, to keep it small)
  const slots = [...new Set(t.nl.match(/\{[a-z_]+\d*\}/g) || [])].map((s) => s.slice(1, -1));
  const options = slots.map((s) => { const c = s.replace(/\d+$/, ""); const ws = byCat[c] || []; return ["name", "place", "day", "greeting"].includes(c) ? ws.slice(0, 2) : ws; });
  const walk = (k, fill) => {
    if (k === slots.length) {
      combos++;
      const sub = (x) => x.replace(/\{([a-z_]+\d*)\}/g, (_, s) => fill[s] || `{${s}}`);
      let nl = sub(t.nl.replace(/\{([a-z_]+\d*)\}/g, (_, s) => `{${s}}`)).replace(/\{([a-z_]+\d*)\}/g, "");
      nl = slots.reduce((x, s) => x, nl);
      const nlS = t.nl.replace(/\{([a-z_]+\d*)\}/g, (_, s) => fill[s].nl);
      const enS = aAn(t.en.replace(/\{([a-z_]+\d*)\}/g, (_, s) => fill[s].en));
      const cap = (x) => x.charAt(0).toUpperCase() + x.slice(1);
      const N = cap(nlS), E = cap(enS);
      if (/\b[Aa] [aeiou]/.test(E.replace(/\b[Aa] (uni|use|eu|one)/g, ""))) err(`${where}: "${E}" — should be "an"`);
      if (/\b[Aa]n [^aeiouh\s]/.test(E)) err(`${where}: "${E}" — should be "a"`);
      if (/\s{2}|\s[.,!?]/.test(N + E)) err(`${where}: spacing in "${N}" / "${E}"`);
      if (!/[.?!]$/.test(N) || !/[.?!]$/.test(E)) err(`${where}: no full stop in "${N}"`);
      samples.push({ from: t.from, s: `${N}  →  ${E}` });
      return;
    }
    (options[k].length ? options[k] : [{ nl: "?", en: "?" }]).forEach((w) => {
      const used = Object.values(fill).includes(w);
      if (used && options[k].length > 1) return;   // {sibling} and {sibling2} differ
      walk(k + 1, { ...fill, [slots[k]]: w });
    });
  };
  walk(0, {});
}

console.log(`Zinnenmixer: ${templates.length} templates, ${all.size} words, ${combos} sentences checked.`);
warn.forEach((w) => console.log("  ! " + w));
if (process.argv.includes("--sample")) {
  const only = process.argv.includes("--duo") ? samples.filter((x) => x.from === "spel-duo.json") : samples;
  const pick = [...only].sort(() => Math.random() - 0.5).slice(0, 40).map((x) => x.s);
  console.log("\nSample:\n" + pick.map((s) => "  " + s).join("\n"));
}
if (errors.length) { console.error(`\n✗ ${errors.length} problem(s):\n` + errors.slice(0, 60).map((e) => "  " + e).join("\n")); process.exit(1); }
console.log("All sentence checks passed.");
