/* ==========================================================================
   Lesson engine — renders a lesson JSON file into the page.
   Section types: vocab, text, info, exercise
   Exercise kinds: truefalse, choice, listen, match, spell, say, repeat, conjugate, order
   Audio: /audio/<lesson-id>/<slug(text)>.mp3 for every "nl" and "audio" field
   (played by app.js through [data-audio] buttons). Lesson state isn't saved here; recordings of
   Zinnenmixer words (mic on vocab cards / repeat chips) go to the Zinnenmixer's store (stem.js).
   ========================================================================== */
(() => {
  "use strict";

  const root = document.getElementById("lesson");
  if (!root) return;
  const LESSON_ID = root.dataset.id;
  const ICONS = window.LEERNL_ICONS || "/assets/icons/icons.svg";

  /* ---------------- helpers ---------------- */
  // Keep in sync with audio_slug() in includes/layout.php
  const slug = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
  // File name for a slug: Windows can't check out nul.nl.mp3 etc. Keep in sync with audio_name() in layout.php.
  const AUDIO_RESERVED = { nul: "0" };
  const fileName = (s) => (/^(con|prn|aux|nul|com[1-9]|lpt[1-9])$/.test(s) ? AUDIO_RESERVED[s] || s + "_" : s);
  // Two recordings per text: <slug>.nl.mp3 = Dutch speaker (no accent, for LISTENING)
  // and <slug>.mp3 = English-accent version (for REPEATING). Keep in sync with layout.php.
  const audioSrc = (text, mode = "listen") => {
    const base = `/audio/${LESSON_ID}/${fileName(slug(text))}`;
    if (mode === "native") return `${base}.nl.mp3`;
    if (mode === "accent") return `${base}.mp3`;
    return `${base}.nl.mp3|${base}.mp3`; // listen: Dutch, fall back to accent while not recorded
  };

  function el(tag, attrs = {}, ...children) {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (v == null || v === false) continue;
      if (k === "class") n.className = v;
      else if (k === "text") n.textContent = v;
      else if (k.startsWith("on")) n.addEventListener(k.slice(2), v);
      else n.setAttribute(k, v === true ? "" : v);
    }
    for (const c of children.flat()) {
      if (c == null || c === false) continue;
      n.append(c instanceof Node ? c : document.createTextNode(String(c)));
    }
    return n;
  }
  function icon(name, cls = "icon") {
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("class", cls);
    svg.setAttribute("aria-hidden", "true");
    const use = document.createElementNS("http://www.w3.org/2000/svg", "use");
    use.setAttribute("href", `${ICONS}#${name}`);
    svg.append(use);
    return svg;
  }
  const MODES = {
    listen: { icon: "volume_up", cls: "icon-btn--tonal audio-btn--native", label: "Luister · Listen" },
    native: { icon: "hearing", cls: "icon-btn--tonal audio-btn--native", label: "Luister (Nederlands) · Listen (Dutch)" },
    accent: { icon: "record_voice_over", cls: "audio-btn--accent", label: "Zeg na (met accent) · Repeat (English accent)" },
  };
  function audioBtn(text, size = "", label, mode = "listen") {
    const m = MODES[mode];
    return el("button", {
      type: "button",
      class: `icon-btn ${m.cls} ${size} audio-btn state-layer`,
      "data-audio": audioSrc(text, mode),
      "aria-label": `${m.label}: ${label || text}`,
      title: m.label,
    }, icon(m.icon, "icon icon--speaker"), icon("graphic_eq", "icon icon--eq"));
  }
  // Pair for words you both hear and repeat: Dutch + English-accent version
  const audioPair = (text, size = "icon-btn--sm") =>
    el("div", { class: "audio-pair" }, audioBtn(text, size, null, "native"), audioBtn(text, size, null, "accent"));
  /* ---------------- record yourself (Zinnenmixer words) ----------------
     root[data-mixer] = { lesson text: { id, nl } } (layout.php lesson_mixer_words). The take is stored
     under the Zinnenmixer word id, so the game reuses it; recording again replaces it. */
  const MIXER = (() => { try { return JSON.parse(root.dataset.mixer || "{}"); } catch { return {}; } })();
  const STEM = window.LeerNLStem;
  const myClips = {};                    // word id → { sampleRate, data } (this device)
  const recRows = [];                    // { id, cmp } — compare buttons to show once a take exists
  const glyph = (name, cls) => el("span", { class: `btn-glyph ${cls}`, "aria-hidden": "true" }, icon(name));
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  let savedToast = false;
  async function compare(id, text) {
    const clip = myClips[id];
    if (!clip) return;
    STEM.unlock();
    const ok = await STEM.playClips([clip]);
    if (!ok) return;
    await sleep(350);
    await STEM.playUrl(audioSrc(text, "accent"), { rejectMissing: true })
      .catch(() => window.LeerNL && window.LeerNL.toast("De Zeg na-opname komt nog · The repeat-after-me recording isn't there yet."));
  }
  function recControls(text) {
    const m = MIXER[text];
    if (!m || !STEM) return null;
    const mic = el("button", {
      type: "button", class: "icon-btn icon-btn--sm audio-btn--record record-btn state-layer",
      "aria-label": `Neem op · Record yourself: ${m.nl}`, title: "Neem op · Record yourself (for the Zinnenmixer)",
    }, icon("mic"), icon("stop", "icon icon--stop"));
    const cmp = el("button", {
      type: "button", class: "btn btn--tonal btn--sm state-layer rec-compare", hidden: !myClips[m.id],
      "aria-label": `Vergelijk · Compare: jij, dan Zeg na · you, then repeat after me: ${m.nl}`, title: "Jij, dan Zeg na · You, then repeat after me",
    }, icon("face"), "Jij", icon("arrow_forward", "icon rec-compare__arrow"), glyph("record_voice_over", "audio-btn--accent"));
    cmp.addEventListener("click", () => compare(m.id, text));
    mic.addEventListener("click", () => STEM.record(mic, {
      start: () => mic.classList.add("is-recording"),
      finishing: () => mic.classList.add("is-finishing"),
      end: () => mic.classList.remove("is-recording", "is-finishing"),
      done: async (clip) => {
        myClips[m.id] = clip;
        try { await STEM.store.put(m.id, clip); } catch { window.LeerNL && window.LeerNL.toast("Opslaan lukt niet · Couldn't save the recording on this device."); }
        recRows.filter((r) => r.id === m.id).forEach((r) => { r.cmp.hidden = false; });
        if (!savedToast && window.LeerNL) { savedToast = true; window.LeerNL.toast("Bewaard voor de Zinnenmixer · Saved for the Zinnenmixer. Record again to replace it."); }
        compare(m.id, text);
      },
    }));
    recRows.push({ id: m.id, cmp });
    // vocab card says "de vader", the game word is "vader": tell the learner what to say
    const say = el("span", { class: "rec-row__say body-small" }, "Neem op · Record", m.nl !== text ? [": ", el("b", { lang: "nl", text: m.nl })] : null);
    return { mic, cmp, say, differs: m.nl !== text };
  }
  // Takes recorded earlier (here or in the Zinnenmixer): show their compare buttons.
  if (STEM && window.indexedDB && Object.keys(MIXER).length) {
    Promise.resolve(window.LeerNL && window.LeerNL.migrated).catch(() => {})
      .then(() => Promise.all([...new Set(Object.values(MIXER).map((m) => m.id))].map((id) =>
        STEM.store.get(id).then((clip) => { if (clip && !myClips[id]) myClips[id] = clip; }))))
      .then(() => recRows.forEach((r) => { if (myClips[r.id]) r.cmp.hidden = false; }))
      .catch(() => {});
  }
  const nl = (text, cls = "") => el("span", { class: `nl ${cls}`, lang: "nl", text });
  const en = (text, cls = "") => el("span", { class: `en ${cls}`, text });
  const shuffle = (arr) => {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  };
  function sectionHead(s, number) {
    return el("header", { class: "section-head lesson-section__head" },
      el("p", { class: "label-large eyebrow" }, number ? `${number} · ` : "", s.en || ""),
      el("h2", { class: "headline-medium", lang: "nl", text: s.title }),
      s.instruction ? el("p", { class: "body-large en", text: s.instruction }) : null);
  }
  // "Ik ben een ___ ." -> nodes with a blank span; "\n" becomes a line break via CSS
  function withBlank(q) {
    const parts = q.split("___");
    const blank = el("span", { class: "blank", "aria-label": "blank" }, "  ");
    const out = [parts[0]];
    if (parts.length > 1) out.push(blank, parts.slice(1).join("___"));
    return { nodes: out, blank };
  }


  /* ---------------- clock graphic for times like 15:00 ----------------
     Round 12-hour clock + digital 12-hour clock + Dutch part of day,
     shown next to any exercise question or info paragraph with a time. */
  const SVGNS = "http://www.w3.org/2000/svg";
  const TIME_RE = /\b([01]?\d|2[0-3]):([0-5]\d)\b/g;
  const findTimes = (text) => [...new Set([...(text || "").matchAll(TIME_RE)].map((m) => m[0]))];
  function svg(tag, attrs) {
    const n = document.createElementNS(SVGNS, tag);
    for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
    return n;
  }
  function dayPart(h) {
    if (h < 6) return { nl: "'s nachts", en: "at night", cls: "night" };
    if (h < 12) return { nl: "'s ochtends", en: "in the morning", cls: "morning" };
    if (h < 18) return { nl: "'s middags", en: "in the afternoon", cls: "afternoon" };
    return { nl: "'s avonds", en: "in the evening", cls: "evening" };
  }
  function clock(time) {
    const [h, m] = time.split(":").map(Number);
    const face = svg("svg", { viewBox: "0 0 100 100", class: "clock__face", "aria-hidden": "true" });
    face.append(svg("circle", { cx: 50, cy: 50, r: 46, class: "clock__bg" }));
    for (let i = 0; i < 60; i++) {
      const major = i % 5 === 0;
      face.append(svg("line", { x1: 50, y1: 6, x2: 50, y2: major ? 12 : 9, class: major ? "clock__tick clock__tick--major" : "clock__tick", transform: `rotate(${i * 6} 50 50)` }));
    }
    for (let n = 1; n <= 12; n++) {
      const a = (n * 30 - 90) * Math.PI / 180;
      const t = svg("text", { x: (50 + 28.5 * Math.cos(a)).toFixed(2), y: (50 + 28.5 * Math.sin(a)).toFixed(2), class: "clock__num", "text-anchor": "middle", "dominant-baseline": "central" });
      t.textContent = n;
      face.append(t);
    }
    face.append(svg("line", { x1: 50, y1: 50, x2: 50, y2: 27, class: "clock__hour", transform: `rotate(${((h % 12) + m / 60) * 30} 50 50)` }));
    face.append(svg("line", { x1: 50, y1: 56, x2: 50, y2: 14, class: "clock__min", transform: `rotate(${m * 6} 50 50)` }));
    face.append(svg("circle", { cx: 50, cy: 50, r: 3.5, class: "clock__pin" }));
    const h12 = h % 12 === 0 ? 12 : h % 12;
    const ampm = h < 12 ? "AM" : "PM";
    const part = dayPart(h);
    return el("figure", { class: `clock clock--${part.cls}`, "aria-label": `${time} = ${h12}:${String(m).padStart(2, "0")} ${ampm}, ${part.en}` },
      face,
      el("figcaption", { class: "clock__digital" },
        el("span", { class: "clock__12" }, `${h12}:${String(m).padStart(2, "0")}`, el("small", { text: ` ${ampm}` })),
        el("span", { class: "clock__24 label-medium", text: `${time} in het Nederlands` }),
        el("span", { class: "clock__part label-medium" }, el("span", { lang: "nl", text: part.nl }), ` · ${part.en}`)));
  }
  const clocksFor = (text) => {
    const times = findTimes(text);
    return times.length ? el("div", { class: "clocks" }, times.map(clock)) : null;
  };

  /* ---------------- score tracker per exercise ---------------- */
  function tracker(box, total, onReset) {
    let done = 0, right = 0;
    const chip = el("span", { class: "score label-large" });
    const msg = el("span", { class: "score-msg body-medium" });
    const reset = el("button", { type: "button", class: "btn btn--tonal btn--sm state-layer", onclick: onReset },
      icon("replay"), "Opnieuw · Again");
    const foot = el("footer", { class: "exercise__foot" }, chip, msg, reset);
    const update = () => {
      chip.textContent = total ? `${right} / ${total} goed` : "";
      if (done === total && total) {
        box.classList.add("is-complete");
        box.dispatchEvent(new CustomEvent("exercise-complete", { bubbles: true }));
        msg.textContent = right === total ? "Heel goed! · Perfect!" : "Goed gedaan! Probeer het nog eens? · Try again?";
      }
    };
    update();
    const pts = window.LeerNL && window.LeerNL.points;
    return { foot, answer(ok) {
      done++; if (ok) right++; update();
      // 10 points per correct answer; only a better round than before adds points
      if (ok && pts && pts.award(root.dataset.id, box.dataset.ex, right)) {
        const plus = el("span", { class: "points-plus label-large", "aria-hidden": "true", text: `+${pts.data ? pts.data.per : 10}` });
        chip.after(plus); setTimeout(() => plus.remove(), 1200);
      }
    } };
  }

  /* ---------------- long words on word cards ----------------
     A word that doesn't fit next to the buttons first gets a little smaller (22 → 18 px); if it still
     doesn't fit it is split over lines with a hyphen, the Dutch way (hottentot-ten-ten…). Browsers that
     know Dutch hyphenation (Safari, Firefox, Chrome on Mac/Android) do that themselves; elsewhere we add
     soft hyphens from a small syllable rule: one consonant goes to the next syllable (ka-mer), of two
     or more the longest Dutch onset that leaves one behind (kat-ten, toon-stel-ling, ven-ster). */
  const nativeHyphens = (() => {
    const t = el("span", { lang: "nl", text: "tentoonstellingsruimte", class: "hyphen-probe" });
    document.body.append(t);
    const ok = t.scrollWidth <= t.clientWidth + 1;
    t.remove();
    return ok;
  })();
  const V = /^(ieu|eeu|oei|aai|ooi|aa|ee|oo|uu|ie|oe|eu|ui|ij|ei|ou|au|[aeiouyàáâäèéêëìíîïòóôöùúûü])/;
  const ONSETS = new Set(["bl", "br", "chr", "dr", "dw", "fl", "fr", "gl", "gn", "gr", "kl", "kn", "kr", "kw", "pl", "pr", "ps",
    "sch", "schr", "th", "sj", "sk", "sl", "sm", "sn", "sp", "spl", "spr", "st", "str", "sw", "tj", "tr", "ts", "tw", "vl", "vr", "wr", "zw"]);
  function syllables(word) {
    if (word.length < 7) return word;
    const lw = word.toLowerCase(), parts = [];     // [{v: bool, s}]
    for (let i = 0; i < lw.length;) {
      const m = lw.slice(i).match(V);
      if (m) { parts.push({ v: true, s: word.substr(i, m[0].length) }); i += m[0].length; continue; }
      const one = lw.startsWith("ch", i) || lw.startsWith("th", i) ? 2 : 1;   // ch, th are one sound
      const last = parts[parts.length - 1];
      if (last && !last.v) { last.s += word.substr(i, one); last.n++; } else parts.push({ v: false, s: word.substr(i, one), n: 1 });
      i += one;
    }
    let out = "", done = 0;
    parts.forEach((p, k) => {
      const between = !p.v && k > 0 && parts[k + 1] && parts[k - 1].v && parts[k + 1].v;
      if (!between) { out += p.s; done += p.s.length; return; }
      let cut;                                        // characters of the cluster that stay behind
      const c = p.s.toLowerCase();
      if (p.n === 1) cut = 0;
      else {
        cut = c.length - (/(ch|th)$/.test(c) ? 2 : 1);  // default: last consonant goes to the next syllable
        for (let j = 1; j < c.length; j++) if (ONSETS.has(c.slice(j))) { cut = j; break; }
      }
      const at = done + cut;
      out += p.s.slice(0, cut) + (at >= 2 && word.length - at >= 3 ? "\u00AD" : "") + p.s.slice(cut);
      done += p.s.length;
    });
    return out;
  }
  function fitWord(w) {
    if (!w.dataset.text) w.dataset.text = w.textContent;
    w.textContent = w.dataset.text;
    w.classList.remove("is-hyphenated", "is-broken");
    w.style.removeProperty("font-size");
    if (!w.clientWidth) return;
    const over = () => w.scrollWidth > w.clientWidth + 1;
    for (let px = 21; over() && px >= 18; px--) w.style.setProperty("font-size", `${px}px`);
    if (!over()) return;
    w.style.setProperty("font-size", "20px");       // split it, at a size that stays easy to read
    if (!nativeHyphens) w.textContent = w.dataset.text.replace(/\p{L}+/gu, syllables);
    w.classList.add("is-hyphenated");
    if (over()) w.classList.add("is-broken");       // one syllable still too wide: break anywhere
  }
  const fitAll = () => root.querySelectorAll(".vocab-card__nl").forEach(fitWord);
  let fitWidth = 0;
  new ResizeObserver(() => { if (root.clientWidth !== fitWidth) { fitWidth = root.clientWidth; fitAll(); } }).observe(root);
  if (document.fonts) document.fonts.ready.then(fitAll);

  /* ---------------- section renderers ---------------- */
  /* ---------------- live public numbers (Thema 10): poll graph of the Tweede Kamer, minimum wage table ---------------- */
  const LIVE = (() => { try { return JSON.parse(root.dataset.live || "{}"); } catch { return {}; } })();
  const svgEl = (tag, attrs = {}) => svg(tag, attrs);
  const PARTY_COLOR = { PRO: "#d7263d", PVV: "#5b6b7a", JA21: "#1b2a5c", D66: "#3bb273", VVD: "#f28c28", CDA: "#0e6b3c", FvD: "#8c1c3a",
    "50Plus": "#7e4bb3", PvdD: "#9acd32", SP: "#ff6f61", ChristenUnie: "#2a9df4", SGP: "#b8860b", Volt: "#502379", DENK: "#17b3c4", BBB: "#6b8e23" };
  const OTHER_COLORS = ["#8d99ae", "#a26769", "#6d597a", "#b56576", "#355070", "#e56b6f"];
  const nlNum = (x, d = 1) => Number(x).toLocaleString("nl-NL", { minimumFractionDigits: 0, maximumFractionDigits: d });
  const euro = (x) => "€ " + Number(x).toLocaleString("nl-NL", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  // whole seats that add up to `total` (largest remainder)
  function toSeats(values, total) {
    const sum = values.reduce((a, b) => a + b, 0) || 1;
    const raw = values.map((v) => (v * total) / sum), out = raw.map(Math.floor);
    let left = total - out.reduce((a, b) => a + b, 0);
    raw.map((r, i) => [r - Math.floor(r), i]).sort((a, b) => b[0] - a[0]).forEach(([, i]) => { if (left > 0) { out[i]++; left--; } });
    return out;
  }
  // 150 dots in half rings, filled left to right
  function hemicycle(groups) {
    const total = groups.reduce((a, g) => a + g.seats, 0), rows = 8, r0 = 40, r1 = 96;
    const radii = Array.from({ length: rows }, (_, i) => r0 + ((r1 - r0) * i) / (rows - 1));
    const sumR = radii.reduce((a, b) => a + b, 0);
    let per = radii.map((r) => Math.round((total * r) / sumR));
    per[rows - 1] += total - per.reduce((a, b) => a + b, 0);
    const pts = [];
    radii.forEach((r, i) => { for (let k = 0; k < per[i]; k++) { const a = Math.PI - (Math.PI * k) / Math.max(1, per[i] - 1); pts.push({ a, x: 100 + r * Math.cos(a), y: 104 - r * Math.sin(a) }); } });
    pts.sort((p, q) => q.a - p.a);
    const svg = svgEl("svg", { viewBox: "0 0 200 110", class: "hemi", role: "img" });
    let i = 0;
    groups.forEach((g) => { for (let k = 0; k < g.seats; k++, i++) { const p = pts[i]; const c = svgEl("circle", { cx: p.x.toFixed(1), cy: p.y.toFixed(1), r: "3.6", fill: g.color }); c.append(svgEl("title")); c.firstChild.textContent = `${g.name}: ${g.seats}`; svg.append(c); } });
    const t = svgEl("text", { x: "100", y: "100", "text-anchor": "middle", class: "hemi__total" }); t.textContent = String(total); svg.append(t);
    return svg;
  }
  function livePeilingen(d) {
    const parties = (d.parties || []).map((p, i) => ({ ...p, color: PARTY_COLOR[p.name] || OTHER_COLORS[i % OTHER_COLORS.length] }));
    const pollSeats = toSeats(parties.map((p) => p.poll), 150);
    const views = {
      peiling: parties.map((p, i) => ({ name: p.name, seats: pollSeats[i], color: p.color })).sort((a, b) => b.seats - a.seats),
      uitslag: parties.map((p) => ({ name: p.name, seats: p.result, color: p.color })).filter((g) => g.seats > 0).sort((a, b) => b.seats - a.seats),
    };
    const graph = el("div", { class: "hemi-wrap" });
    const legend = el("ol", { class: "hemi-legend body-medium" });
    const note = el("p", { class: "body-small en hemi-note" });
    const pollSum = parties.reduce((a, p) => a + p.poll, 0);
    function show(view) {
      const g = views[view];
      graph.replaceChildren(hemicycle(g));
      graph.firstChild.setAttribute("aria-label", g.map((x) => `${x.name} ${x.seats}`).join(", "));
      legend.replaceChildren(...g.map((x) => {
        const p = parties.find((q) => q.name === x.name);
        const sw = el("span", { class: "hemi-legend__dot", "aria-hidden": "true" }); sw.style.setProperty("--c", x.color);
        return el("li", {}, sw, el("b", { text: x.name }), " ", el("span", { text: String(x.seats) }),
          view === "peiling" ? el("span", { class: "en", text: ` (${nlNum(p.poll)} · nu ${p.result})` }) : null);
      }));
      note.textContent = view === "peiling"
        ? `Peiling = gemiddelde van de laatste peilingen${d.newest ? ` (nieuwste: ${d.newest})` : ""}. Polls: the averages (in brackets) add up to ${nlNum(pollSum)} seats, so for the graph they're shared out over 150; "nu" = seats now. A poll is not an election.`
        : "Verkiezing: the seats of the Tweede Kamer now, from the last election.";
    }
    const seg = el("div", { class: "hemi-seg", role: "radiogroup", "aria-label": "Toon · Show" });
    [["peiling", "Peiling"], ["uitslag", "Verkiezing"]].forEach(([k, label], i) => {
      const b = el("button", { type: "button", class: "hemi-seg__btn state-layer", role: "radio", "aria-checked": String(i === 0), text: label });
      b.addEventListener("click", () => { seg.querySelectorAll("button").forEach((x) => x.setAttribute("aria-checked", String(x === b))); show(k); });
      seg.append(b);
    });
    show("peiling");
    // two quick questions made from today's numbers (not scored)
    const top = views.peiling[0], topRes = views.uitslag[0];
    const quiz = el("div", { class: "hemi-quiz" });
    [[`Welke partij is nu het grootst in de peilingen?`, top.name], [`Welke partij kreeg de meeste zetels bij de laatste verkiezing?`, topRes.name]].forEach(([q, a]) => {
      const opts = shuffle([a, ...shuffle(parties.map((p) => p.name).filter((n) => n !== a)).slice(0, 2)]);
      const out = el("p", { class: "body-medium" });
      quiz.append(el("p", { class: "body-large", lang: "nl", text: q }), el("div", { class: "options", role: "group" }, opts.map((o) => {
        const b = el("button", { type: "button", class: "option state-layer", text: o });
        b.addEventListener("click", () => { out.textContent = o === a ? `Goed! ${a}.` : `Nee — kijk nog eens naar de grafiek. Het is ${a}.`; });
        return b;
      })), out);
    });
    const src = el("p", { class: "body-small en hemi-source" }, "Bron · Source: ",
      el("a", { href: d.source || "https://www.allepeilingen.com/", rel: "noopener", text: "AllePeilingen.com" }), " (data: Wikipedia, CC BY-SA) · ",
      d.via === "snapshot" ? `saved copy of ${d.read}` : `read ${d.read}`);
    return [seg, graph, legend, note, quiz, src];
  }
  function liveMinimumloon(d) {
    const rows = d.rows || [];
    const top = (rows.find((r) => r.min >= 21) || rows[0] || { hour: 1 }).hour;
    const table = el("div", { class: "table-wrap" }, el("table", { class: "info-table body-medium" },
      el("thead", {}, el("tr", {}, ["Leeftijd", "Procent", "Per uur"].map((c) => el("th", { text: c })))),
      el("tbody", {}, rows.map((r) => el("tr", {}, el("td", { lang: "nl", text: r.age }), el("td", { text: `${nlNum((r.hour / top) * 100)}%` }), el("td", { text: euro(r.hour) }))))));
    // a small calculator: age + hours → gross pay
    const age = el("select", { class: "text-field", "aria-label": "Leeftijd · Age" }, rows.map((r, i) => el("option", { value: String(i), text: r.age })));
    const hours = el("input", { class: "text-field", type: "number", min: "1", max: "60", value: "20", inputmode: "numeric", "aria-label": "Uren per week · Hours a week" });
    const out = el("p", { class: "body-large", lang: "nl" });
    const calc = () => { const r = rows[Number(age.value)] || rows[0]; const h = Math.max(0, Math.min(60, Number(hours.value) || 0)); if (r) out.textContent = `${h} uur × ${euro(r.hour)} = ${euro(h * r.hour)} per week (bruto).`; };
    age.addEventListener("change", calc); hours.addEventListener("input", calc); calc();
    const src = el("p", { class: "body-small en hemi-source" }, "Bron · Source: ",
      el("a", { href: d.source || "https://www.rijksoverheid.nl/onderwerpen/minimumloon", rel: "noopener", text: "Rijksoverheid" }),
      d.from ? ` · vanaf ${d.from}` : "", " · bruto (gross) · ", d.via === "snapshot" ? `saved copy of ${d.read}` : `read ${d.read}`);
    return [table, el("div", { class: "wage-calc" }, el("label", { class: "label-large" }, "Leeftijd · Age ", age), el("label", { class: "label-large" }, "Uren per week · Hours a week ", hours)), out, src];
  }

  const render = {
    vocab(s) {
      return el("section", { class: "lesson-section" }, sectionHead(s),
        el("div", { class: "vocab-grid" }, s.items.map((w) =>
          el("article", { class: "card vocab-card" },
            // left: word + meaning; right: Listen above Zeg na, always in the same place; record row along the bottom
            el("div", { class: "vocab-card__main" },
              nl(w.nl, "vocab-card__nl"),
              el("div", { class: "vocab-card__text" },
                en(w.en),
                w.say ? el("span", { class: "say-hint body-medium" }, "Say: ", el("b", { text: w.say })) : null,
                w.note ? el("span", { class: "vocab-card__note body-medium", text: w.note }) : null)),
            audioPair(w.nl),
            ((r) => r && el("div", { class: "rec-row" }, r.mic, r.say, r.cmp))(recControls(w.nl))))));
    },

    text(s) {
      const box = el("div", { class: "card text-card" });
      const toggle = el("button", { type: "button", class: "btn btn--outlined btn--sm state-layer", "aria-pressed": "false" },
        icon("translate"), "Vertaling · Translation");
      toggle.addEventListener("click", () => {
        const on = box.classList.toggle("show-en");
        toggle.setAttribute("aria-pressed", String(on));
      });
      for (const line of s.lines) {
        if (line.heading) { box.append(el("h3", { class: "title-medium text-card__heading", text: line.heading })); continue; }
        const enLine = el("span", { class: "text-line__en body-medium", text: line.en || "" });
        const row = el("div", { class: "text-line" },
          audioBtn(line.nl, "icon-btn--sm", null, "listen"),
          el("div", { class: "text-line__body" },
            line.who ? el("span", { class: "text-line__who label-medium", text: line.who }) : null,
            el("span", { class: "text-line__nl body-large", lang: "nl", text: line.nl }),
            enLine));
        row.addEventListener("dblclick", () => row.classList.toggle("show-en"));
        box.append(row);
      }
      return el("section", { class: "lesson-section" }, sectionHead(s),
        el("div", { class: "text-tools" }, toggle), box);
    },

    live(s) {
      const d = LIVE[s.source];
      const body = !d ? [el("p", { class: "body-large", text: "De cijfers zijn nu niet te laden · The numbers can't be loaded right now." })]
        : s.source === "peilingen" ? livePeilingen(d) : liveMinimumloon(d);
      return el("section", { class: "lesson-section" }, el("aside", { class: "card info-card live-card" },
        el("div", { class: "info-card__icon", "aria-hidden": "true" }, icon(s.source === "peilingen" ? "how_to_vote" : "euro")),
        el("div", { class: "info-card__body" },
          el("h2", { class: "title-large" }, el("span", { lang: "nl", text: s.title }), s.en ? en(` · ${s.en}`, "title-medium") : null),
          (s.paragraphs || []).map((p) => el("p", { class: "body-large", text: p })), body)));
    },

    info(s) {
      const card = el("aside", { class: "card info-card" },
        el("div", { class: "info-card__icon", "aria-hidden": "true" }, icon("lightbulb")),
        el("div", { class: "info-card__body" },
          el("h2", { class: "title-large" }, el("span", { lang: "nl", text: s.title }), s.en ? en(` · ${s.en}`, "title-medium") : null),
          (s.paragraphs || []).flatMap((p) => [el("p", { class: "body-large", text: p }), clocksFor(p)]),
          s.table ? el("div", { class: "table-wrap" }, el("table", { class: "info-table body-medium" },
            el("thead", {}, el("tr", {}, s.table[0].map((c) => el("th", { text: c })))),
            el("tbody", {}, s.table.slice(1).map((r) => el("tr", {}, r.map((c, i) => el("td", { lang: i === 0 && s.tableNl ? "nl" : null, text: c }))))))) : null,
          s.examples ? el("ul", { class: "examples" }, s.examples.map((x) =>
            el("li", {}, audioPair(x.nl), el("span", {}, nl(x.nl), en(x.en))))) : null));
      return el("section", { class: "lesson-section lesson-section--info" }, card);
    },

    exercise(s, number) {
      const box = el("section", { class: "lesson-section exercise", "data-ex": String(number) });
      const build = () => {
        box.classList.remove("is-complete");
        box.replaceChildren(sectionHead(s, `Oefening ${number}`), exercises[s.kind](s, box, build));
      };
      build();
      return box;
    },
  };

  /* ---------------- exercise kinds ---------------- */
  const sfx = (ok) => window.LeerNL && window.LeerNL.sfx(ok ? "correct" : "wrong");

  // Verdict + optional explanation (Dutch, with English underneath).
  function feedback(ok, nlText, enText) {
    return el("div", { class: `feedback ${ok ? "feedback--right" : "feedback--wrong"}`, role: "status" },
      ok && window.LeerNL && window.LeerNL.krul ? null : icon(ok ? "check_circle" : "cancel", "icon feedback__icon"),
      el("div", { class: "feedback__body" },
        el("b", { class: "feedback__verdict", text: ok ? "Goed! · Right!" : "Helaas · Not quite" }),
        nlText ? el("span", { class: "feedback__nl body-large", lang: "nl", text: nlText }) : null,
        enText ? el("span", { class: "feedback__en body-medium", text: enText }) : null),
      ok && window.LeerNL && window.LeerNL.krul ? window.LeerNL.krul() : null);
  }
  function mark(li, ok) {
    li.classList.add("is-answered", ok ? "is-right" : "is-wrong-answer");
    sfx(ok);
  }

  // Show answer options in a random order (most lesson items list the right answer first), except fixed pairs
  // like waar/niet waar and goed/fout. Only the order on screen changes: indexes and checking stay the same.
  const FIXED_ORDER = ["goed|fout", "waar|niet waar", "ja|nee"];
  const displayOrder = (options, btns) => FIXED_ORDER.includes(options.map((o) => String(o).toLowerCase()).join("|")) ? btns : shuffle(btns);
  // Shared: render a list of option buttons for one item.
  function optionRow(options, correct, onPick, cls = "") {
    const btns = options.map((o, i) => el("button", {
      type: "button", class: `option state-layer ${cls}`, lang: "nl", text: o,
      onclick: () => {
        const ok = i === correct;
        btns.forEach((b, j) => {
          b.disabled = true;
          if (j === correct) b.classList.add("is-correct");
          else if (j === i) b.classList.add("is-wrong");
        });
        btns[i].classList.add("is-picked");
        btns[i].prepend(icon(ok ? "check" : "close", "icon option__mark"));
        onPick(ok, i);
      },
    }));
    return el("div", { class: "options", role: "group" }, displayOrder(options, btns));
  }

  // Conjugate: the whole sentence with the answers filled in (also the audio name — keep in sync with layout.php).
  function fullSentence(it) {
    const want = [].concat(it.a);
    let i = 0;
    return it.q.replace(/___/g, () => want[i++] || "").replace(/\s*\n\s*/g, " ").replace(/\s+([.!?,])/g, "$1").replace(/\s+/g, " ").trim();
  }
  // One typed word: "ok", "typo" (one slip in the middle of a longer word) or "wrong".
  function wordCheck(given, want) {
    const strip = (x) => x.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    const g = strip(given), w = strip(want);
    if (g === w) return "ok";
    if (w.length < 5 || g.slice(0, 2) !== w.slice(0, 2) || g.slice(-2) !== w.slice(-2)) return "wrong";
    const d = Array.from({ length: g.length + 1 }, (_, i) => [i]);
    for (let j = 1; j <= w.length; j++) d[0][j] = j;
    for (let i = 1; i <= g.length; i++) for (let j = 1; j <= w.length; j++) {
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (g[i - 1] === w[j - 1] ? 0 : 1));
      if (i > 1 && j > 1 && g[i - 1] === w[j - 2] && g[i - 2] === w[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
    }
    return d[g.length][w.length] <= 1 ? "typo" : "wrong";
  }

  const exercises = {
    truefalse(s, box, rebuild) {
      const t = tracker(box, s.items.length, rebuild);
      return el("div", {},
        el("ol", { class: "ex-list" }, s.items.map((it) => {
          const trans = el("span", { class: "ex-item__en en body-medium", text: it.en || "" });
          const clocks = clocksFor(it.q);
          const li = el("li", { class: `ex-item${clocks ? " has-clock" : ""}` });
          li.append(el("div", { class: "ex-item__body" },
            el("p", { class: "ex-item__q body-large", lang: "nl", text: it.q }),
            optionRow(["waar", "niet waar"], it.a ? 0 : 1, (ok) => {
              mark(li, ok);
              li.querySelector(".ex-item__body").append(feedback(ok,
                it.why ? it.why.nl : (ok ? null : `Het is ${it.a ? "waar" : "niet waar"}.`),
                it.why ? it.why.en : (ok ? null : `It's ${it.a ? "true" : "not true"}.`)));
              t.answer(ok);
            }, "option--seg"),
            trans), ...(clocks ? [clocks] : []));
          return li;
        })), t.foot);
    },

    choice(s, box, rebuild) {
      const t = tracker(box, s.items.length, rebuild);
      return el("div", {},
        el("ol", { class: "ex-list" }, s.items.map((it) => {
          const q = it.q ? withBlank(it.q) : null;
          const clocks = clocksFor(it.q);
          const li = el("li", { class: `ex-item${clocks ? " has-clock" : ""}` });
          li.append(el("div", { class: "ex-item__body" },
            q ? el("p", { class: "ex-item__q body-large", lang: "nl" }, q.nodes) : null,
            optionRow(it.options, it.a, (ok, i) => {
              mark(li, ok);
              if (q) { q.blank.textContent = it.options[it.a]; q.blank.classList.add(ok ? "is-correct" : "is-wrong"); }
              const filled = it.q ? it.q.replace("___", it.options[it.a]).replace(/\s*\n\s*/g, " ").replace(/\s+([.!?,])/g, "$1") : null;
              const nlText = it.why ? it.why.nl
                : (!ok ? (filled ? `Goed is: ${filled}` : `Goed is: ${it.options[it.a]}`) : null);
              li.querySelector(".ex-item__body").append(feedback(ok, nlText, it.why ? it.why.en : it.en));
              t.answer(ok);
            })), ...(clocks ? [clocks] : []));
          return li;
        })), t.foot);
    },

    listen(s, box, rebuild) {
      const t = tracker(box, s.items.length, rebuild);
      return el("div", {},
        el("ol", { class: "ex-list ex-list--grid" }, s.items.map((it) => {
          const li = el("li", { class: "ex-item ex-item--listen card" },
            audioBtn(it.audio, "icon-btn--lg", "audio clip", "listen"),
            optionRow(it.options, it.a, (ok) => {
              mark(li, ok);
              li.append(feedback(ok, ok ? null : `Je hoorde: ${it.options[it.a]}`, ok ? null : `You heard: ${it.options[it.a]}`));
              t.answer(ok);
            }));
          return li;
        })), t.foot);
    },

    match(s, box, rebuild) {
      const pairs = s.pairs.map(([a, b], id) => ({ a, b, id }));
      const t = tracker(box, pairs.length, rebuild);
      let picked = null;
      let firstTry = new Set(pairs.map((p) => p.id));
      const left = shuffle(pairs).map((p) => el("button", { type: "button", class: "option option--match state-layer", lang: "nl", text: p.a, "data-id": p.id, "data-side": "a" }));
      const right = shuffle(pairs).map((p) => el("button", { type: "button", class: "option option--match state-layer", text: p.b, "data-id": p.id, "data-side": "b" }));
      const onClick = (btn) => {
        if (btn.disabled) return;
        if (!picked || picked.dataset.side === btn.dataset.side) {
          if (picked) picked.classList.remove("is-selected");
          picked = btn; btn.classList.add("is-selected"); return;
        }
        const id = btn.dataset.id;
        if (id === picked.dataset.id) {
          [btn, picked].forEach((b) => { b.classList.remove("is-selected"); b.classList.add("is-correct", "is-picked"); b.disabled = true; });
          sfx(true);
          t.answer(firstTry.has(Number(id)));
        } else {
          firstTry.delete(Number(id)); firstTry.delete(Number(picked.dataset.id));
          sfx(false);
          [btn, picked].forEach((b) => { b.classList.remove("is-selected"); b.classList.add("is-wrong"); setTimeout(() => b.classList.remove("is-wrong"), 600); });
        }
        picked = null;
      };
      [...left, ...right].forEach((b) => b.addEventListener("click", () => onClick(b)));
      return el("div", {},
        el("div", { class: "match-grid" }, el("div", { class: "match-col" }, left), el("div", { class: "match-col" }, right)),
        t.foot);
    },

    spell(s, box, rebuild) {
      const t = tracker(box, s.items.length, rebuild);
      return el("div", {},
        el("ol", { class: "ex-list ex-list--grid" }, s.items.map((it) => {
          const target = it.a;
          let letters = shuffle([...target]);
          if (letters.join("") === target && target.length > 1) letters = letters.reverse();
          let typed = [];
          const slots = el("div", { class: "spell-slots", lang: "nl", "aria-live": "polite" });
          const tiles = letters.map((ch) => el("button", { type: "button", class: "tile state-layer", text: ch }));
          const back = el("button", { type: "button", class: "icon-btn state-layer", "aria-label": "Wissen · Delete" }, icon("backspace"));
          const li = el("li", { class: "ex-item ex-item--spell card" },
            el("p", { class: "ex-item__q en body-large", text: it.hint }),
            slots, el("div", { class: "tiles" }, tiles, back));
          const draw = () => {
            slots.replaceChildren(...[...target].map((_, i) => el("span", { class: "slot", text: typed[i] ? typed[i].textContent : "" })));
          };
          const finish = () => {
            const ok = typed.map((b) => b.textContent).join("") === target;
            li.classList.add("is-answered", ok ? "is-correct" : "is-wrong");
            sfx(ok);
            li.append(feedback(ok, null, null));
            tiles.forEach((b) => (b.disabled = true)); back.disabled = true;
            if (!ok) li.querySelector(".feedback__body").append(el("span", { class: "feedback__nl body-large", lang: "nl" }, "Goed is: ", el("b", { text: target })));
            t.answer(ok);
          };
          tiles.forEach((b) => b.addEventListener("click", () => {
            typed.push(b); b.disabled = true; draw();
            if (typed.length === target.length) finish();
          }));
          back.addEventListener("click", () => { const b = typed.pop(); if (b) b.disabled = false; draw(); });
          draw();
          return li;
        })), t.foot);
    },

    // Vervoegen · Conjugate: type the missing verb form(s). Item: { q: "Jij ___ vandaag.", verb: "werken",
    // a: ["werkt"], en, why }. One "___" per answer word. A small typo is only forgiven in the middle of a
    // word — the start (ge-) and the ending (-t, -d, -te, -en) are what you're practising.
    conjugate(s, box, rebuild) {
      const t = tracker(box, s.items.length, rebuild);
      return el("div", {},
        el("ol", { class: "ex-list" }, s.items.map((it) => {
          const want = [].concat(it.a);
          const parts = it.q.split("___");
          const blanks = want.map(() => el("span", { class: "blank", "aria-label": "blank" }, "  "));
          const qNodes = parts.flatMap((p, i) => (i < blanks.length ? [p, blanks[i]] : [p]));
          const input = el("input", { class: "text-field conj-input", type: "text", lang: "nl", autocomplete: "off",
            autocapitalize: "off", spellcheck: "false", enterkeyhint: "done",
            "aria-label": `Typ · Type: ${want.length > 1 ? `${want.length} words` : "the missing word"}` });
          const go = el("button", { type: "button", class: "btn btn--tonal btn--sm state-layer" }, icon("check"), "Check");
          const li = el("li", { class: "ex-item ex-item--conj" });
          const body = el("div", { class: "ex-item__body" },
            el("p", { class: "ex-item__q body-large", lang: "nl" }, qNodes,
              it.verb ? el("span", { class: "conj-verb label-large", lang: "nl", text: ` (${it.verb})` }) : null),
            el("div", { class: "conj-row" }, input, go),
            want.length > 1 ? el("p", { class: "conj-hint body-medium en", text: `Type ${want.length} words, in order.` }) : null);
          li.append(body);
          const check = () => {
            const typed = input.value.trim().toLowerCase().replace(/[.,!?]/g, "").split(/\s+/).filter(Boolean);
            if (!typed.length) { input.focus(); return; }
            const res = want.map((w, i) => wordCheck(typed[i] || "", w));
            const ok = typed.length === want.length && res.every((r) => r !== "wrong");
            input.disabled = true; go.disabled = true; go.hidden = true;
            blanks.forEach((b, i) => { b.textContent = want[i]; b.classList.add(res[i] === "wrong" ? "is-wrong" : "is-correct"); });
            mark(li, ok);
            const fb = feedback(ok, it.why ? it.why.nl : (ok ? null : `Goed is: ${fullSentence(it)}`), it.why ? it.why.en : it.en);
            const fbBody = fb.querySelector(".feedback__body");
            const typos = want.map((w, i) => (res[i] === "typo" ? [typed[i], w] : null)).filter(Boolean);
            if (typos.length) {
              fbBody.append(el("span", { class: "feedback__typed body-medium" }, el("b", { text: "Kleine typfout · Small typo: " }),
                ...typos.flatMap(([g, w]) => [el("mark", { class: "ans ans--typo", text: g }), el("span", { class: "ans__fix", text: `→ ${w} ` })])));
            }
            fbBody.append(el("span", { class: "feedback__full" }, audioBtn(fullSentence(it), "icon-btn--sm", null, "native"),
              el("span", { class: "body-large", lang: "nl", text: fullSentence(it) })));
            body.append(fb);
            t.answer(ok);
          };
          go.addEventListener("click", check);
          input.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); check(); } });
          return li;
        })), t.foot);
    },

    // Zinsbouw · Word order: tap the word tiles into the right order. Item: { words: [...],
    // a: ["Morgen ga ik werken.", "Ik ga morgen werken."], en, why } — every sentence in a is correct.
    order(s, box, rebuild) {
      const t = tracker(box, s.items.length, rebuild);
      return el("div", {},
        el("ol", { class: "ex-list" }, s.items.map((it) => {
          const answers = [].concat(it.a);
          const norm = (x) => x.toLowerCase().replace(/[.,!?¿]/g, "").replace(/\s+/g, " ").trim();
          let tiles = shuffle(it.words);
          if (answers.some((a) => norm(a) === norm(tiles.join(" ")))) tiles = tiles.reverse();
          const row = el("div", { class: "order-answer", "aria-live": "polite", "aria-label": "Jouw zin · Your sentence" });
          const pool = el("div", { class: "order-pool", role: "group", "aria-label": "Woorden · Words" });
          const go = el("button", { type: "button", class: "btn btn--tonal btn--sm state-layer", disabled: true }, icon("check"), "Check");
          const li = el("li", { class: "ex-item ex-item--order" });
          const body = el("div", { class: "ex-item__body" },
            it.en ? el("p", { class: "ex-item__q body-large en", text: it.en }) : null, row, pool, el("div", { class: "order-actions" }, go));
          li.append(body);
          let done = false;
          const refresh = () => { go.disabled = done || pool.children.length > 0; };
          tiles.forEach((w) => {
            const b = el("button", { type: "button", class: "tile-word state-layer", lang: "nl", text: w });
            b.addEventListener("click", () => { if (done) return; (b.parentElement === pool ? row : pool).append(b); refresh(); });
            pool.append(b);
          });
          go.addEventListener("click", () => {
            if (done) return;
            done = true; refresh();
            pool.hidden = true; go.parentElement.hidden = true;
            const given = norm([...row.children].map((b) => b.textContent).join(" "));
            const hit = answers.find((a) => norm(a) === given);
            const ok = !!hit;
            row.classList.add(ok ? "is-correct" : "is-wrong");
            mark(li, ok);
            const shown = hit || answers[0];
            const fb = feedback(ok, it.why ? it.why.nl : (ok ? null : `Goed is: ${answers[0]}`), it.why ? it.why.en : null);
            const fbBody = fb.querySelector(".feedback__body");
            if (ok && answers.length > 1) {
              const others = answers.filter((a) => a !== hit);
              fbBody.append(el("span", { class: "body-medium" }, el("b", { text: "Ook goed · Also right: " }), el("span", { lang: "nl", text: others.join(" · ") })));
            }
            fbBody.append(el("span", { class: "feedback__full" }, audioBtn(shown, "icon-btn--sm", null, "native"),
              el("span", { class: "body-large", lang: "nl", text: shown })));
            body.append(fb);
            t.answer(ok);
          });
          return li;
        })), t.foot);
    },

    say(s) {
      return el("ol", { class: "ex-list ex-list--grid" }, s.items.map((it) => {
        const answer = el("div", { class: "say-answer", hidden: true }, audioBtn(it.nl, "icon-btn--sm", null, "accent"), nl(it.nl, "body-large"));
        const show = el("button", { type: "button", class: "btn btn--tonal btn--sm state-layer" }, icon("lightbulb"), "Voorbeeld · Example");
        show.addEventListener("click", () => { answer.hidden = false; show.remove(); });
        return el("li", { class: "ex-item ex-item--say card" },
          el("p", { class: "body-large en", text: it.prompt }), show, answer);
      }));
    },

    repeat(s) {
      return el("ul", { class: "repeat-grid" }, s.items.map((it) =>
        el("li", { class: "repeat-chip" }, audioBtn(it.nl, "icon-btn--sm", null, "accent"), nl(it.nl), it.en ? en(it.en, "body-medium") : null,
          ((r) => r && el("span", { class: "rec-row rec-row--chip" }, r.mic, r.differs ? r.say : null, r.cmp))(recControls(it.nl)))));
    },
  };

  /* ---------------- progress: locks and completion (forcing lives on /debug) ---------------- */
  const progress = window.LeerNL && window.LeerNL.progress;
  const lessonId = root.dataset.id;
  const requires = JSON.parse(root.dataset.requires || "null");
  const next = JSON.parse(root.dataset.next || "null");
  const lessonUrl = (id) => `/les/${encodeURIComponent(id)}`;

  function lockScreen() {
    if (requires.kind) {   // the SO/toets before this lesson must be passed first
      return el("section", { class: "lesson-section" }, el("div", { class: "card lock-card" },
        el("div", { class: "lock-card__icon", "aria-hidden": "true" }, icon("lock")),
        el("h2", { class: "headline-small" }, el("span", { lang: "nl", text: "Deze les is nog op slot" }), en(" · This lesson is still locked", "title-medium")),
        el("p", { class: "body-large" }, "Haal eerst een voldoende (5,5) voor ", el("b", { lang: "nl", text: requires.nl }), ".",
          el("br"), en(`Pass ${requires.nl} (${requires.en}) with a 5.5 or higher first — then this lesson opens.`, "body-medium")),
        el("div", { class: "lock-card__actions" }, el("a", { class: "btn btn--filled state-layer", href: lessonUrl(requires.id) }, icon("arrow_forward"), `Naar de ${requires.nl}`))));
    }
    const go = el("a", { class: "btn btn--filled state-layer", href: lessonUrl(requires.id) },
      icon("arrow_back"), `Naar les ${requires.number} · Go to lesson ${requires.number}`);
    return el("section", { class: "lesson-section" },
      el("div", { class: "card lock-card" },
        el("div", { class: "lock-card__icon", "aria-hidden": "true" }, icon("lock")),
        el("h2", { class: "headline-small" }, el("span", { lang: "nl", text: "Deze les is nog op slot" }), en(" · This lesson is still locked", "title-medium")),
        el("p", { class: "body-large" }, "Doe eerst ", el("b", { lang: "nl", text: `les ${requires.number} ${requires.nl}` }), ".",
          el("br"), en(`Finish the exercises of lesson ${requires.number} (${requires.en}) first — then this one opens.`, "body-medium")),
        el("div", { class: "lock-card__actions" }, go)));
  }

  function finishCard(total) {
    const doneBoxes = new Set();
    const status = el("p", { class: "body-large finish-card__status" });
    const nextBtn = next ? el("a", { class: "btn btn--filled state-layer", href: lessonUrl(next.id) },
      next.kind ? `Naar de ${next.nl}` : `Volgende les · ${next.number}`, icon("arrow_forward")) : null;
    const card = el("section", { class: "lesson-section" },
      el("div", { class: "card finish-card" },
        el("div", { class: "finish-card__icon", "aria-hidden": "true" }, icon("task_alt")),
        el("div", { class: "finish-card__body" }, status, el("div", { class: "finish-card__actions" }, nextBtn))));
    const paint = () => {
      const done = progress.done(lessonId);
      card.querySelector(".finish-card").classList.toggle("is-done", done);
      if (nextBtn) nextBtn.hidden = !done;
      status.replaceChildren(done
        ? el("span", {}, el("b", { lang: "nl", text: "Les klaar!" }), " · Lesson complete." + (next ? (next.kind ? ` ${next.nl} is open.` : ` Lesson ${next.number} is open.`) : ""))
        : el("span", {}, el("b", { lang: "nl", text: `Nog ${total - doneBoxes.size} van ${total} oefeningen` }),
            ` · ${total - doneBoxes.size} of ${total} exercises to go — finish them to open the next lesson.`));
    };
    root.addEventListener("exercise-complete", (e) => {
      doneBoxes.add(e.target);
      if (doneBoxes.size >= total && !progress.done(lessonId)) {
        progress.set(lessonId); paint();
        window.LeerNL.toast(next ? `Les klaar! Les ${next.number} is open · Lesson complete — the next lesson is open.` : "Les klaar! · Lesson complete!");
      } else paint();
    });
    // a lesson without scored exercises counts as done once you reach the end
    if (!total && "IntersectionObserver" in window) {
      const io = new IntersectionObserver((es) => { if (es.some((x) => x.isIntersecting)) { io.disconnect(); if (!progress.done(lessonId)) { progress.set(lessonId); paint(); } } });
      io.observe(card);
    }
    paint();
    return card;
  }

  /* ---------------- boot ---------------- */
  if (progress && requires && !progress.done(requires.id) && !progress.done(lessonId)) {
    root.replaceChildren(lockScreen());
    document.querySelector(".lesson-nav")?.setAttribute("hidden", "");
    return;
  }
  fetch(root.dataset.src, { cache: "no-cache" })
    .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then((lesson) => {
      let n = 0;
      root.replaceChildren(...lesson.sections.map((s) => {
        if (!render[s.type]) return el("p", { text: `Unknown section: ${s.type}` });
        if (s.type === "exercise" && !exercises[s.kind]) return el("p", { text: `Unknown exercise: ${s.kind}` });
        return render[s.type](s, s.type === "exercise" ? ++n : undefined);
      }));
      if (progress) root.append(finishCard(root.querySelectorAll(".exercise__foot").length));
      fitAll();
      // Shapes inside rendered content (none yet), keep hook for future
    })
    .catch(() => {
      root.replaceChildren(el("p", { class: "body-large", text: "Kon de les niet laden · Could not load the lesson." }));
    });
})();
