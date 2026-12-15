/* ==========================================================================
   Voortgang · Progress — export / import everything this site keeps on the device.
   File format ".leernl" = an ordinary ZIP (stored, UTF-8 names):
     manifest.json            { format:"leernl-voortgang", version:1, created, contents:{…} }
     voortgang.json           lesson progress (localStorage "leernl-voortgang": { lessonId: timestamp })
     profiel.json             Zinnenmixer profile (localStorage "leernl-profiel"), only if filled in
     opnames/index.json       [{ id, file, sampleRate }]
     opnames/<n>-<id>.wav     Zinnenmixer recordings (IndexedDB "leernl-zinnenmixer", 16-bit mono WAV)
   The format itself (writing, reading, upgrades, renamed ids) lives in voortgang-format.js and is
   tested by tools/test/progress-file.mjs. Nothing leaves the device unless the user shares the file.
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".voortgang");
  if (!root) return;
  const api = window.LeerNL || { toast: () => {}, sfx: () => {} };
  const $ = (s) => root.querySelector(s);
  const make = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const PROGRESS_KEY = "leernl-voortgang", PROFILE_KEY = "leernl-profiel", POINTS_KEY = "leernl-punten", DB_NAME = "leernl-zinnenmixer";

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

  const F = window.LeerNLFormat;
  const ALIASES = (() => { try { return JSON.parse(document.querySelector('meta[name="leernl-aliases"]').content); } catch { return null; } })();

  /* ---------------- summary of what's on this device ---------------- */
  const progressCount = (p) => Object.keys(p || {}).length;
  async function deviceState() {
    const progress = readJSON(PROGRESS_KEY) || {};
    const profile = readJSON(PROFILE_KEY);
    const recs = await allRecordings();
    const points = readJSON(POINTS_KEY);
    const W = window.LeerNLWords, wd = W ? W.store.read() : null;
    const words = wd && (wd.duome || wd.manual.length) ? wd : null;
    return { progress, profile: profile && Object.values(profile).some(Boolean) ? profile : null, recs, points, words, here: true };
  }
  const answersSaved = (p) => Object.values((p && p.awarded) || {}).reduce((a, ex) => a + Object.values(ex || {}).reduce((x, y) => x + (Number(y) || 0), 0), 0);
  function line(icon, nl, en) {
    const li = make("li", "vg-line");
    li.innerHTML = `<svg class="icon" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${icon}"/></svg>`;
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
    if (s.here && api.points) {
      const t = api.points.total();
      list.append(line("star", `${t.toLocaleString("nl-NL")} punten`, `${t} points`));
    } else if (s.points) {
      const a = answersSaved(s.points), lg = (s.points.legacy || []).length;
      list.append(line("star", `Punten: ${a} goede antwoorden${lg ? ` + ${lg} lessen van vóór de punten` : ""}`, `Points: ${a} correct answers saved${lg ? `, ${lg} lessons from before points existed` : ""}`));
    }
    const w = wordCount(s.words);
    if (w) list.append(line("menu_book", `${w} ${w === 1 ? "eigen woord" : "eigen woorden"} (Duolingo / lijst)`, `${w} imported word${w === 1 ? "" : "s"} (Duolingo / list)`));
  }
  const wordCount = (w) => (w ? (w.duome ? w.duome.words.length : 0) + (w.manual || []).length : 0);
  async function refreshHere() { describe($(".vg-here"), await deviceState()); }

  /* ---------------- export ---------------- */
  async function buildFile() {
    const s = await deviceState();
    const f = F.write(s, { site: location.origin });
    return { blob: new Blob([f.bytes], { type: "application/zip" }), name: f.name, manifest: f.manifest };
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
  const canShareFiles = (() => { try { return !!(navigator.canShare && navigator.canShare({ files: [new File(["x"], "t" + F.EXT, { type: "application/octet-stream" })] })); } catch { return false; } })();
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
    fb.innerHTML = `<svg class="icon feedback__icon" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#cancel"/></svg>`;
    const b = make("div", "feedback__body"); b.append(make("b", "feedback__verdict", nl), make("span", "body-medium", en)); fb.append(b);
    box.append(fb); pending = null;
  }
  async function readFile(file) {
    let r;
    try { r = await F.read(new Uint8Array(await file.arrayBuffer()), { aliases: ALIASES }); }
    catch (err) {
      const code = err && err.message;
      if (code === "toonew") return fail("Dit bestand is van een nieuwere versie.", "This file was made by a newer version of the site. Reload this page (or clear the cache) and try again.");
      return fail("Dit is geen voortgangsbestand.", `"${file.name}" is not a Leer NL progress file (${F.EXT}).`);
    }
    pending = { progress: r.progress, profile: r.profile, recs: r.recs, points: r.points, words: r.words || null };
    showPreview(file.name, r.manifest, r.bad, r.newer, r.renamed);
  }
  function showPreview(name, manifest, bad, newer, renamed) {
    const box = $(".vg-preview"); box.hidden = false; box.replaceChildren();
    const card = make("div", "card vg-card");
    const when = new Date(manifest.created);
    card.append(make("h3", "title-large", name),
      make("p", "body-medium en", `Gemaakt op · Made on ${isNaN(when) ? "?" : when.toLocaleString()}`));
    const ul = make("ul", "vg-list"); describe(ul, pending); card.append(ul);
    if (bad) card.append(make("p", "body-medium vg-warn", `${bad} opname(s) konden niet gelezen worden · ${bad} recording(s) could not be read.`));
    if (newer) card.append(make("p", "body-medium vg-warn", "Dit bestand komt van een nieuwere versie van de site. We nemen over wat deze pagina kent — herlaad de pagina om alles mee te nemen. · This file comes from a newer version of the site. We'll import what this page knows — reload the page to get everything."));
    if (renamed) card.append(make("p", "body-medium en", "Some lessons or words have a new name since this file was made; they're moved to the new name automatically."));

    const opts = make("fieldset", "vg-opts");
    opts.append(make("legend", "label-large", "Wat wil je overnemen? · What do you want to import?"));
    const chk = (key, nl, en, on, disabled) => {
      const l = make("label", "vg-check"); const c = make("input"); c.type = "checkbox"; c.name = key; c.checked = on; c.disabled = disabled;
      l.append(c, make("span", "body-large", nl), make("span", "body-medium en", en)); opts.append(l);
    };
    chk("progress", "Lessen", "Lesson progress", true, !progressCount(pending.progress));
    chk("profile", "Profiel", "Zinnenmixer profile", !!pending.profile, !pending.profile);
    chk("recs", "Opnames", "Zinnenmixer recordings", !!Object.keys(pending.recs).length, !Object.keys(pending.recs).length);
    chk("points", "Punten", "Points, unlocks and colour", !!pending.points, !pending.points);
    chk("words", "Eigen woorden", "Imported words (Duolingo, word lists)", !!wordCount(pending.words), !wordCount(pending.words));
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
    go.innerHTML = `<svg class="icon" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#upload"/></svg> Importeren · Import`;
    go.addEventListener("click", () => doImport(card, go));
    card.append(go);
    box.append(card);
    box.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  // Points merge: best round per exercise, union of lessons/unlocks; replace = the file's points (device's `since` kept).
  function mergePoints(here, file) {
    const f = file || {};
    if (!here) return { ...f, since: f.since || Date.now() };
    const awarded = JSON.parse(JSON.stringify(here.awarded || {}));
    Object.entries(f.awarded || {}).forEach(([l, ex]) => {
      const o = (awarded[l] = awarded[l] || {});
      Object.entries(ex || {}).forEach(([k, v]) => { o[k] = Math.max(Number(o[k]) || 0, Number(v) || 0); });
    });
    return { ...here, awarded,
      legacy: [...new Set([...(here.legacy || []), ...(f.legacy || [])])],
      forced: { ...(f.forced || {}), ...(here.forced || {}) },
      debug: Math.max(Number(here.debug) || 0, Number(f.debug) || 0),
      seen: [...new Set([...(here.seen || []), ...(f.seen || [])])],
      since: here.since || f.since || Date.now() };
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
      if (want("points")) writeJSON(POINTS_KEY, mergePoints(replace ? null : readJSON(POINTS_KEY), pending.points));
      if (want("words") && window.LeerNLWords) {
        const W = window.LeerNLWords;
        W.store.write(replace ? pending.words : W.merge(W.store.read(), pending.words));
      }
      if (window.LeerNLWoordenschat) window.LeerNLWoordenschat.paint();
      if (api.refreshPoints) api.refreshPoints();
      api.sfx("correct");
      const ok = make("div", "feedback feedback--right");
      ok.innerHTML = `<svg class="icon feedback__icon" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#check_circle"/></svg>`;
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

  window.LeerNLVoortgang = { buildFile, readFile, refreshHere };   // test hook
  Promise.resolve(window.LeerNL && window.LeerNL.migrated).catch(() => {}).then(refreshHere);
})();
