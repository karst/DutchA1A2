#!/usr/bin/env node
/* Guards the .leernl progress file so a future update can't break saved files.
   Run:  node tools/test/progress-file.mjs            (CI runs this before building the image)
         node tools/test/progress-file.mjs --update   (after adding lessons/words: records the new ids)
   Checks:
   1. every fixture in tests/fixtures still reads, with the expected contents;
   2. write → read gives back exactly the same data (current version);
   3. there's an upgrade step for every old version and a fixture for every version;
   4. newer files: read best-effort when minReader allows it, refused when it doesn't;
   5. renamed ids: data/aliases.json renames keys (also chains), and NO lesson/word id that was ever
      shipped (tests/known-ids.json) has disappeared without an alias; milestone ids are never removed;
   6. the duome.eu word-list reader (tests/fixtures/duome-sample.html, anonymised) and the pasted-list reader. */
import { readFileSync, readdirSync, writeFileSync, existsSync } from "node:fs";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "../..");
const req = createRequire(import.meta.url);
const F = req(join(ROOT, "public/assets/js/voortgang-format.js"));
const W = req(join(ROOT, "public/assets/js/woorden.js"));
const json = (p) => JSON.parse(readFileSync(join(ROOT, p), "utf8"));
let failed = 0;
const ok = (cond, msg) => { console.log(`${cond ? "  ok  " : "  FAIL"} ${msg}`); if (!cond) failed++; };
const sameKeys = (a, b) => JSON.stringify(Object.keys(a).sort()) === JSON.stringify(Object.keys(b).sort());

/* ---- 1. fixtures ---- */
console.log("1. Saved files from earlier versions");
const FIX = join(ROOT, "tests/fixtures");
const fixtures = readdirSync(FIX).filter((f) => f.endsWith(F.EXT));
for (const f of fixtures) {
  const r = await F.read(new Uint8Array(readFileSync(join(FIX, f))));
  if (f.startsWith("v1-sample")) {
    ok(sameKeys(r.progress, { "t1-01": 1, "t1-02": 1, "h1-01": 1 }), `${f}: lessons`);
    ok(r.profile && r.profile.naam === "Sam", `${f}: profile`);
    ok(sameKeys(r.recs, { ik: 1, ben: 1, hallo: 1, "me-sam": 1 }) && Object.values(r.recs).every((c) => c.sampleRate === 48000 && c.data.length === 4800), `${f}: recordings`);
    ok(r.bad === 0 && !r.newer, `${f}: nothing unreadable`);
    if (f.startsWith("v1-")) ok(r.words === null, `${f}: upgraded — no imported words yet`);
    if (f.startsWith("v1-")) ok(r.points && JSON.stringify(r.points.legacy.sort()) === JSON.stringify(["h1-01", "t1-01", "t1-02"]) && !Object.keys(r.points.awarded).length,
      `${f}: upgraded to v${F.VERSION} — lessons from before points count as fully correct`);
  } else if (f.startsWith("v2-sample")) {
    ok(sameKeys(r.progress, { "t1-01": 1, "t1-02": 1, "h1-01": 1 }) && r.profile && r.profile.naam === "Sam" && Object.keys(r.recs).length === 4, `${f}: lessons, profile, recordings`);
    const p = r.points || {};
    ok(p.awarded && p.awarded["t1-01"] && p.awarded["t1-01"]["1"] === 5 && p.awarded["t1-01"]["2"] === 3, `${f}: earned answers`);
    ok(JSON.stringify(p.legacy) === '["t1-02"]' && p.debug === 100 && p.forced && p.forced["palet-tulp"] === true && p.palette === "tulp", `${f}: legacy lessons, debug points, forced unlock, colour`);
    ok(r.words === null, `${f}: upgraded — no imported words yet`);
  } else if (f.startsWith("v3-sample")) {
    ok(sameKeys(r.progress, { "t1-01": 1, "t1-02": 1, "h1-01": 1 }) && r.profile && r.profile.naam === "Sam" && Object.keys(r.recs).length === 4, `${f}: lessons, profile, recordings`);
    ok(r.points && r.points.awarded["t1-01"]["1"] === 5 && r.points.palette === "tulp", `${f}: points`);
    const w = r.words || {};
    ok(w.duome && w.duome.user === "Voorbeeld_User" && w.duome.words.length === 3 && w.duome.words[1][0] === "fiets" && w.duome.words[1][2] === 71, `${f}: Duolingo words`);
    ok(w.manual && w.manual.length === 2 && w.manual[0][0] === "stroopwafel", `${f}: pasted word list`);
  } else {
    ok(Object.keys(r.progress).length + Object.keys(r.recs).length > 0 && r.bad === 0, `${f}: reads`);
  }
}

/* ---- 2. round trip ---- */
console.log("2. Write → read");
const base = await F.read(new Uint8Array(readFileSync(join(FIX, `v${F.VERSION}-sample.leernl`))));
const again = await F.read(F.write(base).bytes);
ok(JSON.stringify(again.points) === JSON.stringify(base.points), "points identical");
ok(JSON.stringify(again.progress) === JSON.stringify(base.progress), "lessons identical");
ok(JSON.stringify(again.profile) === JSON.stringify(base.profile), "profile identical");
ok(JSON.stringify(again.words) === JSON.stringify(base.words), "imported words identical");
ok(Object.keys(base.recs).every((k) => again.recs[k] && again.recs[k].data.every((x, i) => x === base.recs[k].data[i])), "recordings identical, sample for sample");
ok(again.manifest.version === F.VERSION && again.manifest.minReader === F.MIN_READER, `writes version ${F.VERSION}, minReader ${F.MIN_READER}`);

/* ---- 3. upgrades + fixtures per version ---- */
console.log("3. Every version can be upgraded and has a saved example");
for (let v = 1; v < F.VERSION; v++) ok(typeof F.UPGRADES[v] === "function", `upgrade step ${v} → ${v + 1}`);
for (let v = 1; v <= F.VERSION; v++) ok(fixtures.some((f) => f.startsWith(`v${v}-`)), `fixture for version ${v} (tests/fixtures/v${v}-*.leernl)`);

/* ---- 4. files from a newer site ---- */
console.log("4. Files from a newer version of the site");
const { unzip, zip } = F;
async function withManifest(patch) {
  const files = await unzip(new Uint8Array(readFileSync(join(FIX, "v1-sample.leernl"))));
  const m = { ...JSON.parse(new TextDecoder().decode(files.get("manifest.json"))), ...patch };
  files.set("manifest.json", new TextEncoder().encode(JSON.stringify(m)));
  files.set("something-new.json", new TextEncoder().encode("{}"));
  return zip([...files].map(([name, data]) => ({ name, data })));
}
const newer = await F.read(await withManifest({ version: F.VERSION + 1, minReader: 1 }));
ok(newer.newer && Object.keys(newer.progress).length === 3, "newer file that allows old readers: imported best-effort, marked as newer");
let refused = false;
try { await F.read(await withManifest({ version: F.VERSION + 5, minReader: F.VERSION + 1 })); } catch (e) { refused = e.message === "toonew"; }
ok(refused, "newer file that needs a newer reader: refused with 'toonew'");
let notzip = false; try { await F.read(new TextEncoder().encode("hello")); } catch (e) { notzip = e.message === "notzip"; }
ok(notzip, "not a zip: refused");

/* ---- 5. renamed ids ---- */
console.log("5. Renamed lessons and words");
const renamed = await F.read(new Uint8Array(readFileSync(join(FIX, "v1-sample.leernl"))), { aliases: { lessons: { "t1-02": "x-02", "x-02": "y-02" }, words: { ik: "ikke" } } });
ok("y-02" in renamed.progress && !("t1-02" in renamed.progress) && "ikke" in renamed.recs && renamed.renamed, "aliases rename keys (chains included)");
const renamed2 = await F.read(new Uint8Array(readFileSync(join(FIX, "v2-sample.leernl"))), { aliases: { lessons: { "t1-01": "t1-01x", "t1-02": "t1-02x" } } });
ok(renamed2.points.awarded["t1-01x"] && !renamed2.points.awarded["t1-01"] && renamed2.points.legacy[0] === "t1-02x", "aliases also rename lessons inside points");

const aliases = json("public/data/aliases.json");
const slug = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
const themes = json("public/data/themes.json"), spel = json("public/data/spel.json");
const now = {
  lessons: themes.themes.flatMap((t) => t.lessons.map((l) => l.id)),
  words: [...new Set([...spel.words.map((w) => slug(w.nl)), ...((spel.profile && spel.profile.helpers) || []).map((w) => slug(w.nl))])],
  milestones: json("public/data/milestones.json").milestones.map((m) => m.id),
};
const KNOWN = join(ROOT, "tests/known-ids.json");
const known = existsSync(KNOWN) ? JSON.parse(readFileSync(KNOWN, "utf8")) : {};
for (const kind of ["lessons", "words", "milestones"]) {
  known[kind] = known[kind] || [];
  const have = new Set(now[kind]);
  const lost = known[kind].filter((id) => !have.has(F.resolve(aliases[kind], id)));
  ok(!lost.length, `no ${kind} lost${lost.length ? ": " + lost.join(", ") + (kind === "milestones" ? " — never remove or rename a milestone id (devices store them)" : " — add old → new to public/data/aliases.json") : ""}`);
  const broken = kind === "milestones" ? [] : Object.entries(aliases[kind] || {}).filter(([, to]) => !have.has(F.resolve(aliases[kind], to)));
  ok(!broken.length, `aliases for ${kind} point to existing ids${broken.length ? ": " + broken.map((b) => b.join(" → ")).join(", ") : ""}`);
  const fresh = now[kind].filter((id) => !known[kind].includes(id));
  if (process.argv.includes("--update")) known[kind] = [...known[kind], ...fresh];
  else ok(!fresh.length, `all current ${kind} are recorded in tests/known-ids.json${fresh.length ? ` (${fresh.length} new — run with --update)` : ""}`);
}
if (process.argv.includes("--update")) { writeFileSync(KNOWN, JSON.stringify(known, null, 1) + "\n"); console.log("  tests/known-ids.json updated"); }

/* ---- 6. word lists ---- */
console.log("6. Reading word lists (duome.eu page, pasted list)");
const page = readFileSync(join(FIX, "duome-sample.html"), "utf8");
const prof = W.parseProfile(page);
ok(prof.id === "1000000001" && prof.user === "Voorbeeld_User" && prof.words === 454 && prof.course && prof.course.learning === "Dutch", "duome profile: id, username, word count, course");
const words = W.parseWords(page), learned = words.filter((x) => x.learned);
ok(words.length === 61 && learned.length === 57, `duome words: ${learned.length} learned of ${words.length} (grey = not learned yet)`);
ok(words.find((x) => x.nl === "appel").skill === 1 && words.find((x) => x.nl === "april").skill === 40 && !words.find((x) => x.nl === "april").learned, "duome words: skill numbers and grey words");
ok(W.cleanEn("am, ben's, are, Ben (name), you're") === "am, are", "noisy Duolingo translations are cleaned");
const pasted = W.parseList("1 Basics 1 Use basic phrases\nappel - apple\nben - am, ben's,\nare\nkat = cat\nfiets\tbike\nhagelslag\n");
ok(JSON.stringify(pasted) === JSON.stringify([["appel", "apple"], ["ben", "am, ben's, are"], ["kat", "cat"], ["fiets", "bike"], ["hagelslag", ""]]), "pasted lists: separators, headings skipped, wrapped lines joined");
const merged = W.merge({ duome: { user: "a", at: 1, words: [["x", "", 1]] }, manual: [["kat", "cat"]] }, { duome: { user: "b", at: 2, words: [["y", "", 2]] }, manual: [["Kat", "cat"], ["hond", "dog"]] });
ok(merged.duome.user === "b" && merged.manual.length === 2, "merging: newest Duolingo import wins, lists are combined without duplicates");
ok(W.unlocked({ nl: "de fiets", lesson: "t1-07" }, { done: () => false, known: W.knownSet({ duome: null, manual: [["fiets", ""]] }) }) &&
   !W.unlocked({ nl: "de fiets", lesson: "t1-07" }, { done: () => false, known: new Set() }) &&
   W.unlocked({ nl: "de fiets", lesson: "t1-07" }, { done: (id) => id === "t1-07", known: new Set() }), "unlocked = finished lesson or imported");

console.log(failed ? `\n${failed} check(s) failed.` : "\nAll progress-file checks passed.");
process.exit(failed ? 1 : 0);
