// Windows-safe file names (runs in CI before the image is built).
//
//   node tools/test/audio-names.mjs
//
// Windows can't create a file or folder whose name before the first dot is CON, PRN, AUX, NUL, COM1–9 or LPT1–9
// (any case, any extension): "nul.nl.mp3" breaks Git checkout and GitHub Desktop on Windows. The site therefore
// stores such recordings under another name (audio_name() in layout.php: "nul" → "0", others get "_").
// This test fails when
//  1. any file or folder in the repo has such a name,
//  2. any recording the site expects (php public/debug/index.php lines) would get such a name,
//  3. the copies of the rename rule (PHP, JS, Python) don't agree.
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..", "..");
const RESERVED = /^(con|prn|aux|nul|com[1-9¹²³]|lpt[1-9¹²³])$/i;
const reserved = (name) => RESERVED.test(name.split(".")[0].replace(/[ .]+$/, ""));
let failed = 0;
const fail = (msg) => { failed++; console.error("✗ " + msg); };

// 1 — every tracked path, folders included
const files = execFileSync("git", ["ls-files", "-z"], { cwd: ROOT, encoding: "utf8" }).split("\0").filter(Boolean);
const badPaths = files.filter((f) => f.split("/").some(reserved));
badPaths.forEach((f) => fail(`reserved Windows name in the repo: ${f}`));
console.log(`${badPaths.length ? "✗" : "✓"} ${files.length} tracked files, ${badPaths.length} with a reserved Windows name`);

// 2 — every expected recording
let lines = [];
try {
  lines = JSON.parse(execFileSync("php", [join(ROOT, "public", "debug", "index.php"), "lines"], { cwd: ROOT, encoding: "utf8", maxBuffer: 64 << 20 }));
} catch (e) {
  fail(`could not list the expected recordings (needs php): ${e.message.split("\n")[0]}`);
}
const badLines = lines.filter((l) => l.path.split("/").some(reserved));
badLines.forEach((l) => fail(`expected recording gets a reserved name: ${l.path} ("${l.text}") — see audio_name() in layout.php`));
if (lines.length) console.log(`${badLines.length ? "✗" : "✓"} ${lines.length} expected recordings, ${badLines.length} with a reserved Windows name`);

// 3 — the copies of the rule agree
const read = (p) => readFileSync(join(ROOT, p), "utf8");
const maps = {
  "public/includes/layout.php": /const AUDIO_RESERVED = \[([^\]]*)\];/,
  "public/assets/js/lesson.js": /const AUDIO_RESERVED = \{([^}]*)\};/,
  "public/assets/js/uitspraak.js": /const AUDIO_RESERVED = \{([^}]*)\};/,
  "public/assets/js/station-core.js": /const AUDIO_RESERVED = \{([^}]*)\};/,
  "tools/audio/import_studio.py": /AUDIO_RESERVED = \{([^}]*)\}/,
  "tools/audio/process.py": /AUDIO_RESERVED = \{([^}]*)\}/,
};
const norm = (s) => s.replace(/=>/g, ":").replace(/['"\s]/g, "");
let want = null;
for (const [p, re] of Object.entries(maps)) {
  const src = read(p);
  const m = src.match(re);
  if (!m) { fail(`${p}: AUDIO_RESERVED not found`); continue; }
  const got = norm(m[1]);
  want ??= got;
  if (got !== want) fail(`${p}: AUDIO_RESERVED {${got}} differs from layout.php {${want}}`);
  if (!src.includes("con|prn|aux|nul|com[1-9]|lpt[1-9]")) fail(`${p}: reserved-name pattern missing or changed`);
}
// the JS helper itself, as written in lesson.js
const js = read("public/assets/js/lesson.js").match(/const AUDIO_RESERVED[^\n]*\n\s*const fileName = [^\n]*/);
if (js) {
  const fileName = new Function(`${js[0]}; return fileName;`)();
  for (const [a, b] of [["nul", "0"], ["con", "con_"], ["lpt9", "lpt9_"], ["nulpunt", "nulpunt"], ["hallo", "hallo"]]) {
    if (fileName(a) !== b) fail(`lesson.js fileName("${a}") = "${fileName(a)}", expected "${b}"`);
  }
}
console.log(failed ? `\n${failed} problem(s)` : "✓ rename rule identical in PHP, JS and Python");
process.exit(failed ? 1 : 0);
