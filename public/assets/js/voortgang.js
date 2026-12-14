/* ==========================================================================
   Voortgang · Progress — export / import everything this site keeps on the device.
   File format ".leernl" = an ordinary ZIP (stored, UTF-8 names):
     manifest.json            { format:"leernl-voortgang", version:1, created, contents:{…} }
     voortgang.json           lesson progress (localStorage "leernl-voortgang": { lessonId: timestamp })
     profiel.json             Zinnenmixer profile (localStorage "leernl-profiel"), only if filled in
     opnames/index.json       [{ id, file, sampleRate }]
     opnames/<n>-<id>.wav     Zinnenmixer recordings (IndexedDB "leernl-zinnenmixer", 16-bit mono WAV)
   Import reads stored and deflated entries (deflate via DecompressionStream), so a file that was
   unzipped and zipped again still works. Nothing leaves the device unless the user shares the file.
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".voortgang");
  if (!root) return;
  const api = window.LeerNL || { toast: () => {}, sfx: () => {} };
  const $ = (s) => root.querySelector(s);
  const make = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const FORMAT = "leernl-voortgang", VERSION = 1, EXT = ".leernl";
  const PROGRESS_KEY = "leernl-voortgang", PROFILE_KEY = "leernl-profiel", DB_NAME = "leernl-zinnenmixer";

  /* ---------------- device storage ---------------- */
  const readJSON = (k) => { try { return JSON.parse(localStorage.getItem(k)) || null; } catch { return null; } };
  const writeJSON = (k, v) => localStorage.setItem(k, JSON.stringify(v));
  let dbp = null;
  const db = () => dbp || (dbp = new Promise((res, rej) => {
    if (!window.indexedDB) return rej(new Error("no indexedDB"));
    const r = indexedDB.open(DB_NAME, 1);
    r.onupgradeneeded = () => r.result.createObjectStore("words");
    r.onsuccess = () => res(r.result);
    r.onerror = () => rej(r.error);
  }));
  async function allRecordings() {
    try {
      const d = await db();
      return await new Promise((res) => {
        const out = {}, c = d.transaction("words").objectStore("words").openCursor();
        c.onsuccess = () => { const cur = c.result; if (cur) { out[cur.key] = cur.value; cur.continue(); } else res(out); };
        c.onerror = () => res(out);
      });
    } catch { return {}; }
  }
  async function writeRecordings(map, replace) {
    const d = await db();
    await new Promise((res, rej) => {
      const t = d.transaction("words", "readwrite"), s = t.objectStore("words");
      if (replace) s.clear();
      Object.entries(map).forEach(([id, clip]) => s.put(clip, id));
      t.oncomplete = res; t.onerror = () => rej(t.error);
    });
  }

  /* ---------------- WAV ---------------- */
  function toWav(clip) {
    const data = clip.data, n = data.length, buf = new ArrayBuffer(44 + n * 2), v = new DataView(buf);
    const str = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
    str(0, "RIFF"); v.setUint32(4, 36 + n * 2, true); str(8, "WAVE"); str(12, "fmt ");
    v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
    v.setUint32(24, clip.sampleRate, true); v.setUint32(28, clip.sampleRate * 2, true);
    v.setUint16(32, 2, true); v.setUint16(34, 16, true); str(36, "data"); v.setUint32(40, n * 2, true);
    for (let i = 0; i < n; i++) { const x = Math.max(-1, Math.min(1, data[i])); v.setInt16(44 + i * 2, x < 0 ? x * 0x8000 : x * 0x7fff, true); }
    return new Uint8Array(buf);
  }
  function fromWav(bytes) {
    const v = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
    const tag = (o) => String.fromCharCode(...bytes.subarray(o, o + 4));
    if (tag(0) !== "RIFF" || tag(8) !== "WAVE") throw new Error("not a wav");
    let o = 12, sr = 0, bits = 16, ch = 1;
    while (o + 8 <= bytes.length) {
      const id = tag(o), size = v.getUint32(o + 4, true);
      if (id === "fmt ") { ch = v.getUint16(o + 10, true); sr = v.getUint32(o + 12, true); bits = v.getUint16(o + 22, true); }
      if (id === "data") {
        if (bits !== 16) throw new Error("16-bit only");
        const frames = Math.floor(size / 2 / ch), out = new Float32Array(frames);
        for (let i = 0; i < frames; i++) out[i] = v.getInt16(o + 8 + i * 2 * ch, true) / 0x8000;
        return { sampleRate: sr, data: out };
      }
      o += 8 + size + (size & 1);
    }
    throw new Error("no data chunk");
  }

  /* ---------------- ZIP (store) writer + reader ---------------- */
  const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  const crc32 = (b) => { let c = 0xffffffff; for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 0xff] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; };
  const enc = new TextEncoder(), dec = new TextDecoder();
  function zip(files) {                       // files: [{ name, data: Uint8Array }]
    const parts = [], central = [];
    let offset = 0;
    const now = new Date();
    const dosTime = (now.getHours() << 11) | (now.getMinutes() << 5) | (now.getSeconds() >> 1);
    const dosDate = ((now.getFullYear() - 1980) << 9) | ((now.getMonth() + 1) << 5) | now.getDate();
    for (const f of files) {
      const name = enc.encode(f.name), crc = crc32(f.data), size = f.data.length;
      const lh = new DataView(new ArrayBuffer(30));
      lh.setUint32(0, 0x04034b50, true); lh.setUint16(4, 20, true); lh.setUint16(6, 0x0800, true); lh.setUint16(8, 0, true);
      lh.setUint16(10, dosTime, true); lh.setUint16(12, dosDate, true); lh.setUint32(14, crc, true);
      lh.setUint32(18, size, true); lh.setUint32(22, size, true); lh.setUint16(26, name.length, true); lh.setUint16(28, 0, true);
      parts.push(new Uint8Array(lh.buffer), name, f.data);
      const ch = new DataView(new ArrayBuffer(46));
      ch.setUint32(0, 0x02014b50, true); ch.setUint16(4, 20, true); ch.setUint16(6, 20, true); ch.setUint16(8, 0x0800, true); ch.setUint16(10, 0, true);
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
    return new Blob([...parts, ...central, new Uint8Array(end.buffer)], { type: "application/zip" });
  }
  async function unzip(bytes) {               // → Map(name → Uint8Array)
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
        else if (method === 8 && window.DecompressionStream) {
          const ds = new Blob([raw]).stream().pipeThrough(new DecompressionStream("deflate-raw"));
          out.set(name, new Uint8Array(await new Response(ds).arrayBuffer()));
        } else throw new Error("compression");
      }
      p += 46 + nlen + xlen + clen;
    }
    return out;
  }

  /* ---------------- summary of what's on this device ---------------- */
  const progressCount = (p) => Object.keys(p || {}).length;
  async function deviceState() {
    const progress = readJSON(PROGRESS_KEY) || {};
    const profile = readJSON(PROFILE_KEY);
    const recs = await allRecordings();
    return { progress, profile: profile && Object.values(profile).some(Boolean) ? profile : null, recs };
  }
  function line(icon, nl, en) {
    const li = make("li", "vg-line");
    li.innerHTML = `<svg class="icon" aria-hidden="true"><use href="/assets/icons/icons.svg#${icon}"/></svg>`;
    const t = make("span"); t.append(make("span", "body-large", nl), make("span", "body-medium en", en)); li.append(t);
    return li;
  }
  function describe(list, s) {
    list.replaceChildren();
    const n = progressCount(s.progress), r = Object.keys(s.recs || {}).length;
    list.append(
      line("task_alt", `${n} ${n === 1 ? "les" : "lessen"} gedaan`, `${n} lesson${n === 1 ? "" : "s"} done`),
      line("face", s.profile ? `Profiel${s.profile.naam ? ": " + s.profile.naam : ""}` : "Geen profiel", s.profile ? "Zinnenmixer profile" : "No Zinnenmixer profile"),
      line("mic", `${r} ${r === 1 ? "opname" : "opnames"} in de Zinnenmixer`, `${r} Zinnenmixer recording${r === 1 ? "" : "s"}`),
    );
  }
  async function refreshHere() { describe($(".vg-here"), await deviceState()); }

  /* ---------------- export ---------------- */
  const stamp = () => { const d = new Date(), z = (x) => String(x).padStart(2, "0"); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`; };
  async function buildFile() {
    const s = await deviceState();
    const files = [];
    const ids = Object.keys(s.recs);
    const index = ids.map((id, i) => ({ id, file: `opnames/${String(i + 1).padStart(3, "0")}-${id.replace(/[^a-z0-9-]+/gi, "_").slice(0, 40)}.wav`, sampleRate: s.recs[id].sampleRate }));
    const manifest = { format: FORMAT, version: VERSION, app: "Leer NL", site: location.origin, created: new Date().toISOString(),
      contents: { lessons: progressCount(s.progress), profile: !!s.profile, recordings: ids.length } };
    files.push({ name: "manifest.json", data: enc.encode(JSON.stringify(manifest, null, 2)) });
    files.push({ name: "voortgang.json", data: enc.encode(JSON.stringify(s.progress, null, 2)) });
    if (s.profile) files.push({ name: "profiel.json", data: enc.encode(JSON.stringify(s.profile, null, 2)) });
    if (ids.length) {
      files.push({ name: "opnames/index.json", data: enc.encode(JSON.stringify(index, null, 2)) });
      index.forEach((it) => files.push({ name: it.file, data: toWav(s.recs[it.id]) }));
    }
    return { blob: zip(files), name: `leernl-voortgang-${stamp()}${EXT}`, manifest };
  }
  function download(blob, name) {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = name;
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  }
  $(".vg-download").addEventListener("click", async () => {
    const f = await buildFile();
    download(f.blob, f.name);
    api.toast(`Opgeslagen als ${f.name} · Saved`);
  });
  const shareBtn = $(".vg-share");
  const canShareFiles = (() => { try { return !!(navigator.canShare && navigator.canShare({ files: [new File(["x"], "t" + EXT, { type: "application/octet-stream" })] })); } catch { return false; } })();
  if (canShareFiles) shareBtn.hidden = false;
  shareBtn.addEventListener("click", async () => {
    const f = await buildFile();
    // Some apps refuse unknown types; octet-stream keeps the .leernl name intact.
    const file = new File([f.blob], f.name, { type: "application/octet-stream" });
    try { await navigator.share({ files: [file], title: "Leer NL — voortgang" }); }
    catch (err) { if (err && err.name !== "AbortError") { download(f.blob, f.name); api.toast("Delen lukte niet — het bestand is gedownload · Sharing failed, downloaded instead"); } }
  });

  /* ---------------- import ---------------- */
  let pending = null;
  const input = $(".vg-file");
  const pickBtn = $(".vg-pick");
  pickBtn.addEventListener("click", () => input.click());
  const drop = $(".vg-drop");
  ["dragenter", "dragover"].forEach((t) => drop.addEventListener(t, (e) => { e.preventDefault(); drop.classList.add("is-over"); }));
  ["dragleave", "drop"].forEach((t) => drop.addEventListener(t, (e) => { e.preventDefault(); drop.classList.remove("is-over"); }));
  drop.addEventListener("drop", (e) => { const f = e.dataTransfer.files[0]; if (f) readFile(f); });
  input.addEventListener("change", () => { const f = input.files[0]; if (f) readFile(f); input.value = ""; });

  function fail(nl, en) {
    const box = $(".vg-preview"); box.hidden = false; box.replaceChildren();
    const fb = make("div", "feedback feedback--wrong");
    fb.innerHTML = `<svg class="icon feedback__icon" aria-hidden="true"><use href="/assets/icons/icons.svg#cancel"/></svg>`;
    const b = make("div", "feedback__body"); b.append(make("b", "feedback__verdict", nl), make("span", "body-medium", en)); fb.append(b);
    box.append(fb); pending = null;
  }
  async function readFile(file) {
    let entries;
    try { entries = await unzip(new Uint8Array(await file.arrayBuffer())); }
    catch { return fail("Dit is geen voortgangsbestand.", `"${file.name}" is not a Leer NL progress file (${EXT}).`); }
    let manifest;
    try { manifest = JSON.parse(dec.decode(entries.get("manifest.json"))); } catch { manifest = null; }
    if (!manifest || manifest.format !== FORMAT) return fail("Dit is geen voortgangsbestand.", `"${file.name}" has no Leer NL manifest.`);
    if (manifest.version > VERSION) return fail("Dit bestand is van een nieuwere versie.", "This file was made by a newer version of the site. Reload the page and try again.");
    const parse = (n) => { try { return entries.has(n) ? JSON.parse(dec.decode(entries.get(n))) : null; } catch { return null; } };
    const progress = parse("voortgang.json") || {};
    const profile = parse("profiel.json");
    const recs = {};
    let bad = 0;
    (parse("opnames/index.json") || []).forEach((it) => {
      try { if (entries.has(it.file) && typeof it.id === "string") recs[it.id] = fromWav(entries.get(it.file)); else bad++; } catch { bad++; }
    });
    pending = { progress, profile, recs };
    showPreview(file.name, manifest, bad);
  }
  function showPreview(name, manifest, bad) {
    const box = $(".vg-preview"); box.hidden = false; box.replaceChildren();
    const card = make("div", "card vg-card");
    const when = new Date(manifest.created);
    card.append(make("h3", "title-large", name),
      make("p", "body-medium en", `Gemaakt op · Made on ${isNaN(when) ? "?" : when.toLocaleString()}`));
    const ul = make("ul", "vg-list"); describe(ul, pending); card.append(ul);
    if (bad) card.append(make("p", "body-medium vg-warn", `${bad} opname(s) konden niet gelezen worden · ${bad} recording(s) could not be read.`));

    const opts = make("fieldset", "vg-opts");
    opts.append(make("legend", "label-large", "Wat wil je overnemen? · What do you want to import?"));
    const chk = (key, nl, en, on, disabled) => {
      const l = make("label", "vg-check"); const c = make("input"); c.type = "checkbox"; c.name = key; c.checked = on; c.disabled = disabled;
      l.append(c, make("span", "body-large", nl), make("span", "body-medium en", en)); opts.append(l);
    };
    chk("progress", "Lessen", "Lesson progress", true, !progressCount(pending.progress));
    chk("profile", "Profiel", "Zinnenmixer profile", !!pending.profile, !pending.profile);
    chk("recs", "Opnames", "Zinnenmixer recordings", !!Object.keys(pending.recs).length, !Object.keys(pending.recs).length);
    card.append(opts);

    const mode = make("fieldset", "vg-opts");
    mode.append(make("legend", "label-large", "Hoe? · How?"));
    const radio = (val, nl, en, on) => {
      const l = make("label", "vg-check"); const r = make("input"); r.type = "radio"; r.name = "vg-mode"; r.value = val; r.checked = on;
      l.append(r, make("span", "body-large", nl), make("span", "body-medium en", en)); mode.append(l);
    };
    radio("merge", "Samenvoegen", "Merge: keep what's here and add what's in the file (recordings from the file replace the same words).", true);
    radio("replace", "Vervangen", "Replace: what's here is removed first for the parts you picked.", false);
    card.append(mode);

    const go = make("button", "btn btn--filled state-layer"); go.type = "button";
    go.innerHTML = `<svg class="icon" aria-hidden="true"><use href="/assets/icons/icons.svg#upload"/></svg> Importeren · Import`;
    go.addEventListener("click", () => doImport(card, go));
    card.append(go);
    box.append(card);
    box.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  async function doImport(card, go) {
    if (!pending) return;
    const want = (k) => { const c = card.querySelector(`input[name="${k}"]`); return c && c.checked && !c.disabled; };
    const replace = card.querySelector('input[name="vg-mode"]:checked').value === "replace";
    go.disabled = true;
    try {
      if (want("progress")) {
        const now = replace ? {} : readJSON(PROGRESS_KEY) || {};
        Object.entries(pending.progress).forEach(([id, t]) => { now[id] = now[id] ? Math.min(now[id], t) : t; });
        writeJSON(PROGRESS_KEY, now);
      }
      if (want("profile")) writeJSON(PROFILE_KEY, pending.profile);
      if (want("recs")) await writeRecordings(pending.recs, replace);
      api.sfx("correct");
      const ok = make("div", "feedback feedback--right");
      ok.innerHTML = `<svg class="icon feedback__icon" aria-hidden="true"><use href="/assets/icons/icons.svg#check_circle"/></svg>`;
      const b = make("div", "feedback__body");
      b.append(make("b", "feedback__verdict", "Gelukt!"), make("span", "body-medium", "Your progress is on this device now."));
      const links = make("span", "body-medium vg-links");
      links.innerHTML = `<a href="/thema.php?t=1">Thema 1</a> · <a href="/spel.php">Zinnenmixer</a> · <a href="/">Home</a>`;
      b.append(links); ok.append(b); card.append(ok);
      pending = null;
      refreshHere();
    } catch (err) {
      go.disabled = false;
      api.toast("Importeren lukte niet · Import failed");
    }
  }

  window.LeerNLVoortgang = { buildFile, unzip, fromWav, toWav };   // test hook
  refreshHere();
})();
