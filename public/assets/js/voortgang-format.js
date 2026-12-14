/* ==========================================================================
   The ".leernl" progress file format — shared by voortgang.js (browser) and
   tools/test/progress-file.mjs (Node). No DOM, no storage: bytes in, data out.

   FORMAT RULES (keep old exports working):
   - VERSION = the format this code writes. Every file says which version made it
     (`version`) and the oldest reader that can still use it (`minReader`).
   - Changing the structure? Bump VERSION, add UPGRADES[old] (old data → new data),
     add a fixture tests/fixtures/v<NEW>-*.leernl, keep the older fixtures. The test fails otherwise.
   - Only raise `minReader` when an older reader would really misread the file; then older
     pages refuse it. Otherwise older pages load the parts they know and say "reload".
   - Renamed a lesson id or Zinnenmixer word? Add old → new to data/aliases.json.
     Imports and the data already on a device are both renamed with it.
   ========================================================================== */
(function (root) {
  "use strict";
  const FORMAT = "leernl-voortgang", VERSION = 3, MIN_READER = 1, EXT = ".leernl";
  const enc = new TextEncoder(), dec = new TextDecoder();

  /* ---------- upgrades: UPGRADES[v](data) turns version-v data into version v+1 ----------
     data = { progress: {lessonId: ts}, profile: {…}|null, recs: {wordId: {sampleRate, data}},
              points: { awarded: {lessonId: {exNo: bestRight}}, legacy: [lessonId], debug, forced: {id: true}, seen: [id], palette } | null,
              words: { duome: {user, at, words: [[nl, en, skill]]} | null, manual: [[nl, en]] } | null }
     History: v1 (2026-12-14) lessons, profile, recordings · v2 (2026-12-14) + punten.json (points)
              · v3 (2026-12-14) + woorden.json (imported vocabulary: Duolingo via duome, pasted lists). */
  const UPGRADES = {
    // v1 files were made before points existed: their finished lessons count as fully correct
    1: (d) => ({ ...d, points: { awarded: {}, legacy: Object.keys(d.progress || {}), debug: 0, forced: {}, seen: null, palette: "standaard" } }),
    // v2 files have no imported vocabulary
    2: (d) => ({ ...d, words: null }),
  };
  const cleanWords = (o) => {
    if (!o || typeof o !== "object") return null;
    const rows = (a, n) => (Array.isArray(a) ? a : []).filter((r) => Array.isArray(r) && typeof r[0] === "string" && r[0].trim())
      .map((r) => (n === 3 ? [r[0], String(r[1] || ""), Number(r[2]) || null] : [r[0], String(r[1] || "")]));
    const d = o.duome && typeof o.duome === "object" ? { user: String(o.duome.user || ""), at: Number(o.duome.at) || 0, words: rows(o.duome.words, 3) } : null;
    const out = { duome: d && d.words.length ? d : null, manual: rows(o.manual, 2) };
    return out.duome || out.manual.length ? out : null;
  };
  const cleanPoints = (p) => {
    if (!p || typeof p !== "object") return null;
    const awarded = {};
    Object.entries(p.awarded || {}).forEach(([l, ex]) => {
      if (ex && typeof ex === "object") { const o = {}; Object.entries(ex).forEach(([k, v]) => { const n = Number(v); if (n > 0) o[k] = n; }); awarded[l] = o; }
    });
    return { awarded, legacy: Array.isArray(p.legacy) ? p.legacy.filter((x) => typeof x === "string") : [],
      debug: Number(p.debug) || 0, forced: p.forced && typeof p.forced === "object" ? { ...p.forced } : {},
      seen: Array.isArray(p.seen) ? p.seen : null, palette: typeof p.palette === "string" ? p.palette : "standaard", since: Number(p.since) || undefined };
  };

  /* ---------- aliases (renamed ids) ---------- */
  const resolve = (map, id) => { const seen = new Set(); while (map && Object.prototype.hasOwnProperty.call(map, id) && !seen.has(id)) { seen.add(id); id = map[id]; } return id; };
  function renameKeys(obj, map, keep) {         // keep(a, b) decides on a clash: returns the value to keep
    if (!obj || !map || !Object.keys(map).length) return obj;
    const out = {};
    for (const [k, v] of Object.entries(obj)) {
      const nk = resolve(map, k);
      out[nk] = Object.prototype.hasOwnProperty.call(out, nk) ? keep(out[nk], v, nk === k) : v;
    }
    return out;
  }
  function applyAliases(d, aliases) {
    if (!aliases) return d;
    let points = d.points;
    if (points && aliases.lessons && Object.keys(aliases.lessons).length) {
      points = { ...points,
        awarded: renameKeys(points.awarded, aliases.lessons, (a, b) => { const o = { ...a }; Object.entries(b).forEach(([k, v]) => { o[k] = Math.max(o[k] || 0, v); }); return o; }),
        legacy: [...new Set((points.legacy || []).map((id) => resolve(aliases.lessons, id)))] };
    }
    return {
      ...d,
      points,
      progress: renameKeys(d.progress, aliases.lessons, (a, b) => Math.min(a, b)),
      recs: renameKeys(d.recs, aliases.words, (a, b, isNew) => (isNew ? b : a)),
      profile: d.profile ? renameKeys(d.profile, aliases.profile, (a, b) => a || b) : d.profile,
    };
  }

  /* ---------- WAV (16-bit mono PCM) ---------- */
  function toWav(clip) {
    const data = clip.data, n = data.length, buf = new ArrayBuffer(44 + n * 2), v = new DataView(buf);
    const str = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
    str(0, "RIFF"); v.setUint32(4, 36 + n * 2, true); str(8, "WAVE"); str(12, "fmt ");
    v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
    v.setUint32(24, clip.sampleRate, true); v.setUint32(28, clip.sampleRate * 2, true);
    v.setUint16(32, 2, true); v.setUint16(34, 16, true); str(36, "data"); v.setUint32(40, n * 2, true);
    // symmetric with fromWav (÷ 0x8000), so save → load → save never changes a recording
    for (let i = 0; i < n; i++) v.setInt16(44 + i * 2, Math.max(-32768, Math.min(32767, Math.round(data[i] * 0x8000))), true);
    return new Uint8Array(buf);
  }
  function fromWav(bytes) {
    const v = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
    const tag = (o) => String.fromCharCode(bytes[o], bytes[o + 1], bytes[o + 2], bytes[o + 3]);
    if (tag(0) !== "RIFF" || tag(8) !== "WAVE") throw new Error("not a wav");
    let o = 12, sr = 0, bits = 16, ch = 1;
    while (o + 8 <= bytes.length) {
      const id = tag(o), size = v.getUint32(o + 4, true);
      if (id === "fmt ") { ch = v.getUint16(o + 10, true); sr = v.getUint32(o + 12, true); bits = v.getUint16(o + 22, true); }
      if (id === "data") {
        if (bits !== 16) throw new Error("16-bit only");
        const frames = Math.floor(Math.min(size, bytes.length - o - 8) / 2 / ch), out = new Float32Array(frames);
        for (let i = 0; i < frames; i++) out[i] = v.getInt16(o + 8 + i * 2 * ch, true) / 0x8000;
        return { sampleRate: sr, data: out };
      }
      o += 8 + size + (size & 1);
    }
    throw new Error("no data chunk");
  }

  /* ---------- ZIP: store-only writer, reader for stored + deflated ---------- */
  const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  const crc32 = (b) => { let c = 0xffffffff; for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 0xff] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; };
  function zip(files, date = new Date()) {       // files: [{ name, data: Uint8Array }] → Uint8Array
    const parts = [], central = [];
    let offset = 0;
    const dosTime = (date.getHours() << 11) | (date.getMinutes() << 5) | (date.getSeconds() >> 1);
    const dosDate = ((date.getFullYear() - 1980) << 9) | ((date.getMonth() + 1) << 5) | date.getDate();
    for (const f of files) {
      const name = enc.encode(f.name), crc = crc32(f.data), size = f.data.length;
      const lh = new DataView(new ArrayBuffer(30));
      lh.setUint32(0, 0x04034b50, true); lh.setUint16(4, 20, true); lh.setUint16(6, 0x0800, true);
      lh.setUint16(10, dosTime, true); lh.setUint16(12, dosDate, true); lh.setUint32(14, crc, true);
      lh.setUint32(18, size, true); lh.setUint32(22, size, true); lh.setUint16(26, name.length, true);
      parts.push(new Uint8Array(lh.buffer), name, f.data);
      const ch = new DataView(new ArrayBuffer(46));
      ch.setUint32(0, 0x02014b50, true); ch.setUint16(4, 20, true); ch.setUint16(6, 20, true); ch.setUint16(8, 0x0800, true);
      ch.setUint16(12, dosTime, true); ch.setUint16(14, dosDate, true); ch.setUint32(16, crc, true);
      ch.setUint32(20, size, true); ch.setUint32(24, size, true); ch.setUint16(28, name.length, true);
      ch.setUint32(42, offset, true);
      central.push(new Uint8Array(ch.buffer), name);
      offset += 30 + name.length + size;
    }
    const cdSize = central.reduce((a, b) => a + b.length, 0);
    const end = new DataView(new ArrayBuffer(22));
    end.setUint32(0, 0x06054b50, true); end.setUint16(8, files.length, true); end.setUint16(10, files.length, true);
    end.setUint32(12, cdSize, true); end.setUint32(16, offset, true);
    const all = [...parts, ...central, new Uint8Array(end.buffer)];
    const out = new Uint8Array(all.reduce((a, b) => a + b.length, 0));
    let p = 0; all.forEach((b) => { out.set(b, p); p += b.length; });
    return out;
  }
  async function inflate(raw) {
    if (typeof DecompressionStream === "undefined") throw new Error("compression");
    const ds = new Blob([raw]).stream().pipeThrough(new DecompressionStream("deflate-raw"));
    return new Uint8Array(await new Response(ds).arrayBuffer());
  }
  async function unzip(bytes) {                  // → Map(name → Uint8Array)
    const v = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
    let e = -1;
    for (let i = bytes.length - 22; i >= Math.max(0, bytes.length - 65557); i--) if (v.getUint32(i, true) === 0x06054b50) { e = i; break; }
    if (e < 0) throw new Error("zip");
    const count = v.getUint16(e + 10, true);
    let p = v.getUint32(e + 16, true);
    const out = new Map();
    for (let k = 0; k < count; k++) {
      if (v.getUint32(p, true) !== 0x02014b50) throw new Error("zip");
      const method = v.getUint16(p + 10, true), csize = v.getUint32(p + 20, true);
      const nlen = v.getUint16(p + 28, true), xlen = v.getUint16(p + 30, true), clen = v.getUint16(p + 32, true);
      const lho = v.getUint32(p + 42, true);
      const name = dec.decode(bytes.subarray(p + 46, p + 46 + nlen));
      const start = lho + 30 + v.getUint16(lho + 26, true) + v.getUint16(lho + 28, true);
      const raw = bytes.subarray(start, start + csize);
      if (!name.endsWith("/")) {
        if (method === 0) out.set(name, raw);
        else if (method === 8) out.set(name, await inflate(raw));
        else throw new Error("compression");
      }
      p += 46 + nlen + xlen + clen;
    }
    return out;
  }

  /* ---------- write ---------- */
  const stamp = (d) => { const z = (x) => String(x).padStart(2, "0"); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`; };
  function write({ progress = {}, profile = null, recs = {}, points = null, words = null }, { site = "", date = new Date() } = {}) {
    const files = [], ids = Object.keys(recs);
    const index = ids.map((id, i) => ({ id, file: `opnames/${String(i + 1).padStart(3, "0")}-${id.replace(/[^a-z0-9-]+/gi, "_").slice(0, 40)}.wav`, sampleRate: recs[id].sampleRate }));
    const manifest = { format: FORMAT, version: VERSION, minReader: MIN_READER, app: "Leer NL", site, created: date.toISOString(),
      contents: { lessons: Object.keys(progress).length, profile: !!profile, recordings: ids.length, points: !!points,
        words: words ? (words.duome ? words.duome.words.length : 0) + (words.manual || []).length : 0 } };
    const json = (o) => enc.encode(JSON.stringify(o, null, 2));
    files.push({ name: "manifest.json", data: json(manifest) });
    files.push({ name: "voortgang.json", data: json(progress) });
    if (profile) files.push({ name: "profiel.json", data: json(profile) });
    if (points) files.push({ name: "punten.json", data: json(points) });
    const w = cleanWords(words);
    if (w) files.push({ name: "woorden.json", data: json(w) });
    if (ids.length) {
      files.push({ name: "opnames/index.json", data: json(index) });
      index.forEach((it) => files.push({ name: it.file, data: toWav(recs[it.id]) }));
    }
    return { bytes: zip(files, date), name: `leernl-voortgang-${stamp(date)}${EXT}`, manifest };
  }

  /* ---------- read ----------
     Returns { manifest, progress, profile, recs, newer, bad, renamed } or throws Error(code):
     "notzip" | "nomanifest" | "toonew" */
  const READERS = {
    // how to read the files of each version into data (a reader may also handle later versions)
    1: (get) => {
      const recs = {}; let bad = 0;
      (get("opnames/index.json") || []).forEach((it) => {
        try { const b = it && typeof it.id === "string" && get.raw(it.file); if (b) recs[it.id] = fromWav(b); else bad++; } catch { bad++; }
      });
      const progress = {};
      Object.entries(get("voortgang.json") || {}).forEach(([k, t]) => { if (typeof k === "string") progress[k] = Number(t) || 1; });
      const profile = get("profiel.json");
      return { data: { progress, profile: profile && typeof profile === "object" ? profile : null, recs }, bad };
    },
    2: (get) => {
      const r = READERS[1](get);
      r.data.points = cleanPoints(get("punten.json"));
      return r;
    },
    3: (get) => {
      const r = READERS[2](get);
      r.data.words = cleanWords(get("woorden.json"));
      return r;
    },
  };
  async function read(bytes, { aliases = null } = {}) {
    let entries;
    try { entries = await unzip(bytes); } catch { throw new Error("notzip"); }
    const get = (n) => { try { return entries.has(n) ? JSON.parse(dec.decode(entries.get(n))) : null; } catch { return null; } };
    get.raw = (n) => entries.get(n);
    const manifest = get("manifest.json");
    if (!manifest || manifest.format !== FORMAT) throw new Error("nomanifest");
    const v = Number(manifest.version) || 1;
    if ((Number(manifest.minReader) || v) > VERSION) throw new Error("toonew");
    const newer = v > VERSION;
    // read with the reader for this version (or the newest we have, for newer files)
    const rv = Math.min(v, VERSION);
    const reader = READERS[rv] || READERS[Math.max(...Object.keys(READERS).map(Number).filter((k) => k <= rv))];
    let { data, bad } = reader(get);
    for (let x = rv; x < VERSION; x++) data = UPGRADES[x](data);
    const before = JSON.stringify([Object.keys(data.progress), Object.keys(data.recs)]);
    data = applyAliases(data, aliases);
    const renamed = before !== JSON.stringify([Object.keys(data.progress), Object.keys(data.recs)]);
    return { manifest, ...data, newer, bad, renamed };
  }

  const api = { FORMAT, VERSION, MIN_READER, EXT, UPGRADES, READERS, cleanWords, write, read, zip, unzip, toWav, fromWav, applyAliases, resolve, renameKeys };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.LeerNLFormat = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
