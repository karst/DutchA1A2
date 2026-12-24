/* ==========================================================================
   SO (quiz after a theme) and toets (test after a third of a level).
   The page (includes/toets.php) brings the questions for this attempt as JSON (#toets-data).
   Exam style: answer everything, change answers until you hand in, then get a Dutch grade
   (1,0–10,0; 5,5 = pass at the pass mark in data-pass) and a review with the right answers.
   Passing marks the test as done (LeerNL.progress, which opens what comes next); the best
   number of right answers counts for points (LeerNL.points.award, slot 0) — no new storage.
   ========================================================================== */
(() => {
  "use strict";

  const root = document.getElementById("toets");
  if (!root) return;
  const ICONS = window.LEERNL_ICONS || "/assets/icons/icons.svg";
  const ID = root.dataset.id;
  let N = Number(root.dataset.n);
  let PASS = Number(root.dataset.pass);
  let NEED = Number(root.dataset.need);
  let SLOT = 0;          // points slot of the result: 0 for a SO/toets, the part's slot in an exam with parts
  let PART = null;       // the exam part being taken (Examen A2)
  const NAME = root.dataset.name;
  const isSo = root.dataset.kind === "so";
  const requires = JSON.parse(root.dataset.requires || "null");
  const next = JSON.parse(root.dataset.next || "null");
  const lessonUrl = (id) => `/les/${encodeURIComponent(id)}`;
  let data;
  try { data = JSON.parse(document.getElementById("toets-data").textContent); } catch { data = { texts: [], questions: [] }; }
  let Q = data.questions || [];
  let TEXTS = data.texts || [];

  /* ---------------- helpers (same look as lesson.js) ---------------- */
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
    svg.setAttribute("class", cls); svg.setAttribute("aria-hidden", "true");
    const use = document.createElementNS("http://www.w3.org/2000/svg", "use");
    use.setAttribute("href", `${ICONS}#${name}`); svg.append(use);
    return svg;
  }
  const en = (text, cls = "") => el("span", { class: `en ${cls}`, text });
  const put = (node, ...kids) => node.append(...kids.filter(Boolean));   // append, skipping null
  const shuffle = (arr) => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const audioBtn = (src, label) => el("button", { type: "button", class: "icon-btn icon-btn--tonal audio-btn--native icon-btn--lg audio-btn state-layer", "data-audio": src,
    "aria-label": `Luister · Listen: ${label}`, title: "Luister · Listen" }, icon("volume_up", "icon icon--speaker"), icon("graphic_eq", "icon icon--eq"));
  const norm = (x) => x.toLowerCase().replace(/[.,!?¿]/g, "").replace(/\s+/g, " ").trim();
  // Same forgiving check as lesson.js: one slip in the middle of a word of 5+ letters is a typo, not wrong.
  function wordCheck(given, want) {
    const strip = (x) => x.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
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
  // Dutch grade 1,0–10,0 and its colour: shared with the cijferlijst (LeerNL.grades in app.js).
  const G = window.LeerNL && window.LeerNL.grades;
  const grade = (right, n = N, pass = PASS) => G.grade(right, n, pass);
  const fmtGrade = (g) => G.fmt(g);
  const progress = window.LeerNL && window.LeerNL.progress;
  const pts = window.LeerNL && window.LeerNL.points;
  const best = () => G.best(ID);   // null = never tried

  /* ---------------- locked: the lesson or test before this one isn't done yet ---------------- */
  if (progress && requires && !progress.done(requires.id) && !progress.done(ID)) {
    const what = requires.kind ? requires.nl : `les ${requires.number} ${requires.nl}`;
    root.replaceChildren(el("section", { class: "lesson-section" }, el("div", { class: "card lock-card" },
      el("div", { class: "lock-card__icon", "aria-hidden": "true" }, icon("lock")),
      el("h2", { class: "headline-small" }, el("span", { lang: "nl", text: `${isSo ? "De SO" : "De toets"} is nog op slot` }), en(` · This ${isSo ? "quiz" : "test"} is still locked`, "title-medium")),
      el("p", { class: "body-large" }, requires.kind ? "Haal eerst een voldoende voor " : "Doe eerst ", el("b", { lang: "nl", text: what }), ".",
        el("br"), en(requires.kind ? `Pass ${requires.nl} first.` : `Finish lesson ${requires.number} (${requires.en}) first.`, "body-medium")),
      el("div", { class: "lock-card__actions" }, el("a", { class: "btn btn--filled state-layer", href: lessonUrl(requires.id) }, icon("arrow_back"), `Naar ${what}`)))));
    return;
  }

  /* ---------------- the test ---------------- */
  let answers = new Array(Q.length).fill(null);
  const items = [];          // per question: { li, review(ok) }
  let handedIn = false;
  const counter = el("span", { class: "title-medium toets-bar__count" });
  const handIn = el("button", { type: "button", class: "btn btn--filled state-layer" }, icon("send"), "Inleveren · Hand in");
  const clock = el("span", { class: "title-medium toets-bar__clock", hidden: true, "aria-live": "off" });
  const bar = el("div", { class: "toets-bar card" }, counter, clock, handIn);
  const paintCount = () => {
    const done = answers.filter((a) => a !== null && a !== "").length;
    counter.replaceChildren(el("b", { text: `${done} / ${Q.length}` }), en(" beantwoord · answered", "body-medium"));
  };

  // Show answer options in a random order (most lesson items list the right answer first), except fixed pairs
  // like waar/niet waar and goed/fout. Only the order on screen changes: indexes and checking stay the same.
  const FIXED_ORDER = ["goed|fout", "waar|niet waar", "ja|nee"];
  const displayOrder = (options, btns) => FIXED_ORDER.includes(options.map((o) => String(o).toLowerCase()).join("|")) ? btns : shuffle(btns);
  // Option buttons you can change until handing in.
  function optionRow(i, options, cls = "") {
    const btns = options.map((o, j) => el("button", { type: "button", class: `option state-layer ${cls}`, lang: "nl", text: o,
      onclick: () => { if (handedIn) return; answers[i] = j; btns.forEach((b, k) => b.classList.toggle("is-selected", k === j)); paintCount(); } }));
    return { row: el("div", { class: "options", role: "group" }, displayOrder(options, btns)), btns };
  }
  function markOptions(btns, picked, correct) {
    btns.forEach((b, k) => {
      b.disabled = true; b.classList.remove("is-selected");
      if (k === correct) b.classList.add("is-correct");
      else if (k === picked) b.classList.add("is-wrong");
      if (k === picked) { b.classList.add("is-picked"); b.prepend(icon(k === correct ? "check" : "close", "icon option__mark")); }
    });
  }
  function feedback(i, ok, nlText, enText) {
    return el("div", { class: `feedback ${ok ? "feedback--right" : "feedback--wrong"}` },
      ok && window.LeerNL && window.LeerNL.krul ? null : icon(ok ? "check_circle" : "cancel", "icon feedback__icon"),
      el("div", { class: "feedback__body" },
        el("b", { class: "feedback__verdict", text: ok ? "Goed! · Right!" : answers[i] === null || answers[i] === "" ? "Niet beantwoord · Not answered" : "Helaas · Not quite" }),
        nlText ? el("span", { class: "feedback__nl body-large", lang: "nl", text: nlText }) : null,
        enText ? el("span", { class: "feedback__en body-medium", text: enText }) : null),
      ok && window.LeerNL && window.LeerNL.krul ? window.LeerNL.krul() : null);
  }
  const origin = (q) => q.les ? el("span", { class: "toets-q__from label-small", text: `uit les ${q.les} · from lesson ${q.les}` }) : null;
  const filled = (q, word) => q.q.replace("___", word).replace(/\s*\n\s*/g, " ").replace(/\s+([.!?,])/g, "$1");

  function renderQuestion(q, i) {
    const num = el("span", { class: "toets-q__num label-large", text: `${i + 1}` });
    const li = el("li", { class: "ex-item toets-q" });
    const body = el("div", { class: "ex-item__body" });
    li.append(num, body);
    let review;
    if (q.type === "tf") {
      const { row, btns } = optionRow(i, ["waar", "niet waar"], "option--seg");
      put(body, el("p", { class: "ex-item__q body-large", lang: "nl", text: q.q }), row);
      review = () => {
        const correct = q.a ? 0 : 1, ok = answers[i] === correct;
        markOptions(btns, answers[i], correct);
        put(body, feedback(i, ok, q.why ? q.why.nl : `Het is ${q.a ? "waar" : "niet waar"}.`, q.why ? q.why.en : q.en));
        return ok;
      };
    } else if (q.type === "choice") {
      const parts = q.q ? q.q.split("___") : null;
      const blank = el("span", { class: "blank" }, "  ");
      const { row, btns } = optionRow(i, q.options);
      put(body, el("p", { class: "toets-q__task label-large" }, el("span", { lang: "nl", text: q.title }), q.ten ? en(` · ${q.ten}`) : null),
        parts ? el("p", { class: "ex-item__q body-large", lang: "nl" }, parts.length > 1 ? [parts[0], blank, parts.slice(1).join("___")] : parts[0]) : null, row);
      review = () => {
        const ok = answers[i] === q.a;
        markOptions(btns, answers[i], q.a);
        if (parts && parts.length > 1) { blank.textContent = q.options[q.a]; blank.classList.add(ok ? "is-correct" : "is-wrong"); }
        const nlText = q.why ? q.why.nl : (q.q && q.q.includes("___") ? `Goed is: ${filled(q, q.options[q.a])}` : `Goed is: ${q.options[q.a]}`);
        put(body, feedback(i, ok, nlText, q.why ? q.why.en : q.en), origin(q));
        return ok;
      };
    } else if (q.type === "mc") {      // exam multiple choice (Lezen, KNM)
      const { row, btns } = optionRow(i, q.options);
      put(body, q.theme ? el("p", { class: "toets-q__task label-large", lang: "nl", text: q.theme }) : null,
        el("p", { class: "ex-item__q body-large", lang: "nl", text: q.q }), row);
      review = () => {
        const ok = answers[i] === q.a;
        markOptions(btns, answers[i], q.a);
        put(body, feedback(i, ok, q.why ? q.why.nl : `Goed is: ${q.options[q.a]}`, q.why ? q.why.en : q.en));
        return ok;
      };
    } else if (q.type === "listen") {
      const { row, btns } = optionRow(i, q.options);
      put(body, el("div", { class: "toets-q__listen" }, audioBtn(q.audio, "audio clip"), en("Luister en kies wat je hoort · Listen and choose what you hear", "body-medium")), row);
      review = () => {
        const ok = answers[i] === q.a;
        markOptions(btns, answers[i], q.a);
        put(body, feedback(i, ok, `Je hoorde: ${q.heard}`, `You heard: ${q.heard}`), origin(q));
        return ok;
      };
    } else if (q.type === "conj") {
      const want = [].concat(q.a);
      const parts = q.q.split("___");
      const blanks = want.map(() => el("span", { class: "blank" }, "  "));
      const input = el("input", { class: "text-field conj-input", type: "text", lang: "nl", autocomplete: "off", autocapitalize: "off", spellcheck: "false",
        enterkeyhint: "next", "aria-label": `Vraag ${i + 1}: typ het werkwoord · type the verb` });
      input.addEventListener("input", () => { answers[i] = input.value.trim() || null; paintCount(); });
      put(body, el("p", { class: "toets-q__task label-large" }, el("span", { lang: "nl", text: "Vervoegen" }), en(" · Type the right form of the verb")),
        el("p", { class: "ex-item__q body-large", lang: "nl" }, parts.flatMap((p, k) => (k < blanks.length ? [p, blanks[k]] : [p])),
          q.verb ? el("span", { class: "conj-verb label-large", text: ` (${q.verb})` }) : null),
        q.en ? el("p", { class: "body-medium en", text: q.en }) : null,
        el("div", { class: "conj-row" }, input),
        want.length > 1 ? el("p", { class: "conj-hint body-medium en", text: `Type ${want.length} words, in order.` }) : null);
      review = () => {
        const typed = (input.value || "").trim().toLowerCase().replace(/[.,!?]/g, "").split(/\s+/).filter(Boolean);
        const res = want.map((w, k) => wordCheck(typed[k] || "", w));
        const ok = typed.length === want.length && res.every((r) => r !== "wrong");
        input.disabled = true;
        blanks.forEach((b, k) => { b.textContent = want[k]; b.classList.add(res[k] === "wrong" ? "is-wrong" : "is-correct"); });
        put(body, feedback(i, ok, q.why ? q.why.nl : `Goed is: ${q.full}`, q.why ? q.why.en : null), el("p", { class: "body-large", lang: "nl", text: q.full }), origin(q));
        return ok;
      };
    } else if (q.type === "order") {
      const answersOk = [].concat(q.a);
      let tiles = shuffle(q.words);
      if (answersOk.some((a) => norm(a) === norm(tiles.join(" ")))) tiles = tiles.reverse();
      const row = el("div", { class: "order-answer", "aria-label": "Jouw zin · Your sentence" });
      const pool = el("div", { class: "order-pool", role: "group", "aria-label": "Woorden · Words" });
      const sync = () => { answers[i] = pool.children.length ? null : [...row.children].map((b) => b.textContent).join(" "); paintCount(); };
      tiles.forEach((w) => {
        const b = el("button", { type: "button", class: "tile-word state-layer", lang: "nl", text: w });
        b.addEventListener("click", () => { if (handedIn) return; (b.parentElement === pool ? row : pool).append(b); sync(); });
        pool.append(b);
      });
      put(body, el("p", { class: "toets-q__task label-large" }, el("span", { lang: "nl", text: "Zinsbouw" }), en(" · Tap the words in the right order")),
        q.en ? el("p", { class: "ex-item__q body-large en", text: q.en }) : null, row, pool);
      review = () => {
        const given = norm([...row.children].map((b) => b.textContent).join(" "));
        const hit = pool.children.length ? null : answersOk.find((a) => norm(a) === given);
        const ok = !!hit;
        pool.hidden = true;
        row.classList.add(ok ? "is-correct" : "is-wrong");
        body.querySelectorAll(".tile-word").forEach((b) => (b.disabled = true));
        put(body, feedback(i, ok, q.why ? q.why.nl : `Goed is: ${answersOk[0]}`, q.why ? q.why.en : null), origin(q));
        return ok;
      };
    }
    items.push({ li, review });
    return li;
  }

  function partSection(title, enTitle, intro, children) {
    return el("section", { class: "lesson-section toets-part" },
      el("header", { class: "section-head lesson-section__head" },
        el("p", { class: "label-large eyebrow", text: enTitle }),
        el("h2", { class: "headline-medium", lang: "nl", text: title }),
        intro ? el("p", { class: "body-large en", text: intro }) : null),
      ...children);
  }

  function build() {
    const sections = [];
    let i = 0;
    const read = Q.filter((q) => q.part === "lezen");
    if (read.length) {
      const blocks = TEXTS.map((t, g) => {
        const list = el("ol", { class: "ex-list" });
        Q.forEach((q, k) => { if (q.part === "lezen" && q.group === g) list.append(renderQuestion(q, k)); });
        return el("div", { class: "toets-read" },
          el("article", { class: "card toets-text" },
            el("p", { class: "label-medium eyebrow", text: `Tekst ${g + 1} · Text ${g + 1}` }),
            el("h3", { class: "title-large", lang: "nl", text: t.title }),
            el("div", { class: "toets-text__lines", lang: "nl" }, t.lines.map((l) => el("p", { class: "body-large" },
              l.who ? el("b", { class: "toets-text__who", text: `${l.who}: ` }) : null, l.nl)))),
          list);
      });
      sections.push(partSection("Lezen", "Reading", PART ? "Read the text and choose the right answer." : "Read the text. Is the sentence true (waar) or not true (niet waar)?", blocks));
    }
    const groups = [["luisteren", "Luisteren", "Listening", "Tap the speaker — you can listen as often as you like."], ["woorden", "Woorden en zinnen", "Words and sentences", null],
      ["knm", "Kennis van de Nederlandse Maatschappij", "Knowledge of Dutch society", "Choose the right answer."]];
    groups.forEach(([part, t, e, intro]) => {
      const list = el("ol", { class: "ex-list" });
      Q.forEach((q, k) => { if (q.part === part) list.append(renderQuestion(q, k)); });
      if (list.children.length) sections.push(partSection(t, e, intro, [list]));
    });
    i = items.length;
    // number questions in the order they appear on the page
    root.replaceChildren(...sections, bar);
    root.querySelectorAll(".toets-q__num").forEach((n, k) => (n.textContent = String(k + 1)));
    paintCount();
    return i;
  }

  function intro() {
    const b = best();
    const passed = progress && progress.done(ID);
    const start = el("button", { type: "button", class: "btn btn--filled state-layer" }, icon("play_arrow"), b !== null ? "Opnieuw · Try again" : "Begin · Start");
    const card = el("section", { class: "lesson-section" }, el("div", { class: "card toets-intro" },
      el("div", { class: "toets-intro__icon", "aria-hidden": "true" }, icon(isSo ? "edit_note" : "school")),
      el("div", { class: "toets-intro__body" },
        el("p", { class: "body-large", lang: "nl" }, el("b", { text: `${N} vragen` }), ` · voldoende vanaf ${NEED} goed (een 5,5)`),
        el("p", { class: "body-medium en", text: `Dutch schools grade from 1 to 10. A 5.5 or higher is a pass (een voldoende); 8 or more is very good. Answer all ${N} questions — you can change your answers until you hand in.` }),
        b !== null ? el("p", { class: "body-medium toets-intro__best" }, el("span", { lang: "nl", text: "Je beste cijfer · Your best grade: " }),
          el("span", { class: `grade-chip label-large ${G.cls(grade(b))}`, text: fmtGrade(grade(b)) }), ` (${b} / ${N} goed) · `,
          el("a", { href: "/cijfers", class: "toets-intro__link" }, "Cijferlijst · Grades")) : null,
        el("div", { class: "toets-intro__actions" }, start))));
    start.addEventListener("click", () => { build(); window.scrollTo({ top: root.offsetTop - 80, behavior: "smooth" }); });
    root.replaceChildren(card);
  }

  let armed = 0;
  handIn.addEventListener("click", (e) => {
    if (handedIn) return;
    if (PART && !PART.graded) { finishSelfCheck(); return; }
    const open = answers.filter((a) => a === null || a === "").length;
    if (open && Date.now() - armed > 4000 && !(e && e.forced)) {
      armed = Date.now();
      window.LeerNL && window.LeerNL.toast(`Nog ${open} vragen open — tik nog een keer om toch in te leveren · ${open} unanswered — tap again to hand in anyway.`);
      return;
    }
    handedIn = true;
    stopClock();
    let right = 0;
    items.forEach((it) => { const ok = it.review(); it.li.classList.add("is-answered", ok ? "is-right" : "is-wrong-answer"); if (ok) right++; });
    if (PART) partResult(right); else result(right);
  });

  function result(right) {
    const g = grade(right), passed = right >= NEED;
    const before = progress ? progress.done(ID) : false;
    const prevBest = best();
    if (pts) {
      if (!pts.award(ID, 0, right) && prevBest === null) {   // 0 right on a first try still counts as a grade (1,0)
        const s = pts.state(); s.awarded[ID] = { 0: 0 }; pts.write(s);
      }
    }
    const improved = prevBest !== null && right > prevBest;
    if (passed && progress && !before) progress.set(ID);
    window.LeerNL && window.LeerNL.sfx(passed ? "correct" : "wrong");
    const actions = el("div", { class: "toets-result__actions" },
      next ? el("a", { class: `btn ${passed ? "btn--filled" : "btn--tonal"} state-layer`, href: lessonUrl(next.id) },
        next.kind ? `Naar de ${next.nl}` : `Volgende les · ${next.number}`, icon("arrow_forward")) : null,
      el("button", { type: "button", class: `btn ${passed ? "btn--tonal" : "btn--filled"} state-layer`, onclick: () => location.reload() }, icon("replay"), "Opnieuw, nieuwe vragen · Retry with new questions"),
      el("a", { class: "btn btn--text state-layer", href: "/cijfers" }, icon("grading"), "Cijferlijst · Grades"));
    const card = el("section", { class: "lesson-section" }, el("div", { class: `card toets-result ${passed ? "is-pass" : "is-fail"}` },
      el("div", { class: `toets-result__grade ${G.cls(g)}`, "aria-label": `Cijfer ${fmtGrade(g)}` }, el("span", { class: "display-medium", text: fmtGrade(g) })),
      el("div", { class: "toets-result__body" },
        el("h2", { class: "headline-small" }, el("span", { lang: "nl", text: passed ? "Voldoende — gehaald!" : "Onvoldoende — nog niet gehaald" }),
          en(passed ? " · Pass!" : " · Not a pass yet", "title-medium")),
        el("p", { class: "body-large", lang: "nl" }, `${right} van de ${N} goed. Voor een voldoende heb je ${NEED} goed nodig.`),
        el("p", { class: "body-medium", lang: "nl", text: prevBest === null ? "Dit cijfer staat nu in je cijferlijst." : improved ? `Hoger dan je vorige beste cijfer (${fmtGrade(grade(prevBest))}) — je cijferlijst is bijgewerkt.` : `Je beste cijfer blijft ${fmtGrade(grade(Math.max(prevBest, right)))}.` }),
        el("p", { class: "body-medium en", text: (passed
          ? "Scroll down to see what went wrong, or try again for a higher grade."
          : `A pass needs ${NEED} of ${N} right (a 5.5). Look at the answers below and practise the lessons they come from. You can carry on with the next lessons and come back to redo it — new questions every time.`)
          + " Only your best grade counts in the cijferlijst." }),
        actions)));
    root.prepend(card);
    bar.remove();
    window.scrollTo({ top: root.offsetTop - 80, behavior: "smooth" });
    if (passed && !before) window.LeerNL && window.LeerNL.toast(`${NAME} gehaald met een ${fmtGrade(g)}! · Passed!`);
  }

  /* ---------------- Examen A2: five parts, each with its own timer ---------------- */
  let timer = null, endsAt = 0;
  const fmtClock = (ms) => { const t = Math.max(0, Math.ceil(ms / 1000)); return `${Math.floor(t / 60)}:${String(t % 60).padStart(2, "0")}`; };
  function startClock(minutes) {
    endsAt = Date.now() + minutes * 60000;
    clock.hidden = false;
    const tick = () => {
      const left = endsAt - Date.now();
      clock.replaceChildren(icon("timer"), el("b", { text: ` ${fmtClock(left)}` }));
      clock.classList.toggle("is-low", left < 5 * 60000);
      if (left <= 0) {
        stopClock();
        window.LeerNL && window.LeerNL.toast("De tijd is om — je antwoorden worden ingeleverd · Time's up — handing in.");
        const ev = new Event("click"); ev.forced = true; handIn.dispatchEvent(ev);
      }
    };
    tick(); timer = setInterval(tick, 1000);
  }
  function stopClock() { if (timer) clearInterval(timer); timer = null; }
  const partNeed = (p) => Math.ceil(p.pass * p.n - 1e-9);
  const gradedParts = () => (data.parts || []).filter((p) => p.graded && p.available);

  function examIntro() {
    const examGrade = G.of(ID);
    const rows = data.parts.map((p) => {
      const b = p.graded ? G.partBest(ID, p.slot) : null;
      const chip = b === null ? null : el("span", { class: `grade-chip label-large ${G.cls(grade(b, p.n, p.pass))}`, text: fmtGrade(grade(b, p.n, p.pass)) });
      const start = el("button", { type: "button", class: `btn ${b === null && p.available ? "btn--filled" : "btn--tonal"} state-layer`, disabled: !p.available },
        icon(p.available ? "play_arrow" : "lock"), b === null ? "Begin · Start" : "Opnieuw · Again");
      start.addEventListener("click", () => startPart(p));
      const facts = p.graded
        ? `${p.n} vragen · ${p.minutes} min · voldoende vanaf ${partNeed(p)} goed`
        : `${p.minutes} min · zelf nakijken · self-check`;
      return el("li", { class: "card exam-part" },
        el("div", { class: "exam-part__head" },
          el("h3", { class: "title-large" }, el("span", { lang: "nl", text: p.nl }), en(` · ${p.en}`, "title-small")), chip),
        el("p", { class: "body-medium", lang: "nl", text: facts }),
        b !== null ? el("p", { class: "body-medium en", text: `Best: ${b} / ${p.n} right${b >= partNeed(p) ? " — passed" : " — not passed yet"}` }) : null,
        el("p", { class: "body-medium", lang: "nl", text: p.intro }), el("p", { class: "body-medium en", text: p.introEn }),
        p.available ? null : el("p", { class: "body-medium exam-part__soon" }, el("b", { lang: "nl", text: "Nog niet beschikbaar. " }),
          en(`This part needs recordings of the A2 lessons in the Dutch voice: ${p.have || 0} listening clips recorded, ${p.n} needed. It opens by itself once they're there.`)),
        el("div", { class: "toets-intro__actions" }, start));
    });
    const passedAll = gradedParts().every((p) => { const b = G.partBest(ID, p.slot); return b !== null && b >= partNeed(p); });
    const head = el("div", { class: "card toets-intro" },
      el("div", { class: "toets-intro__icon", "aria-hidden": "true" }, icon("school")),
      el("div", { class: "toets-intro__body" },
        el("p", { class: "body-large", lang: "nl" }, el("b", { text: "Examen A2" }), " · kies een onderdeel"),
        el("p", { class: "body-medium en", text: "Take the parts in any order, on different days if you like. Each part has its own timer; when time's up your answers are handed in. Your exam grade is the average of the graded parts and appears once you've done all of them." }),
        examGrade !== null ? el("p", { class: "body-medium toets-intro__best" }, el("span", { lang: "nl", text: "Je examencijfer · Your exam grade: " }),
          el("span", { class: `grade-chip label-large ${G.cls(examGrade)}`, text: fmtGrade(examGrade) }),
          passedAll ? en(" — every graded part passed!") : en(" — pass every graded part to pass the exam."), " · ",
          el("a", { href: "/cijfers", class: "toets-intro__link" }, "Cijferlijst · Grades")) : null));
    root.replaceChildren(el("section", { class: "lesson-section" }, head, el("ol", { class: "exam-parts" }, rows)));
  }

  function startPart(p) {
    PART = p; handedIn = false; items.length = 0;
    if (p.graded) {
      Q = p.questions; TEXTS = p.texts || []; N = p.n; PASS = p.pass; NEED = partNeed(p); SLOT = p.slot;
      answers = new Array(Q.length).fill(null);
      build();
      handIn.replaceChildren(icon("send"), "Inleveren", en(" · Hand in"));
    } else {
      buildSelfCheck(p);
    }
    startClock(p.minutes);
    window.scrollTo({ top: root.offsetTop - 80, behavior: "smooth" });
  }

  // Schrijven and Spreken: write or speak, then compare with a model answer and tick the checklist (nothing is stored).
  const reveals = [];
  function checklist(lines) {
    return el("ul", { class: "exam-check" }, lines.map((l) => el("li", {}, el("label", { class: "body-medium" }, el("input", { type: "checkbox" }), " ", el("span", { lang: "nl", text: l })))));
  }
  function modelBox(nodes, label = "Voorbeeld · Model answer") { const box = el("div", { class: "card exam-model", hidden: true }, el("p", { class: "label-large eyebrow", text: label }), nodes); reveals.push(box); return box; }
  function recorder() {
    const can = !!(window.isSecureContext && navigator.mediaDevices && window.MediaRecorder);
    if (!can) return null;
    let rec = null, url = null;
    const audio = el("audio", { controls: true, hidden: true, class: "exam-rec__audio" });
    const btn = el("button", { type: "button", class: "btn btn--tonal state-layer" }, icon("mic"), "Opnemen · Record");
    btn.addEventListener("click", async () => {
      if (rec && rec.state === "recording") { rec.stop(); return; }
      let stream;
      try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); } catch { window.LeerNL && window.LeerNL.toast("Geen microfoon · No microphone access."); return; }
      const chunks = [];
      rec = new MediaRecorder(stream);
      rec.ondataavailable = (e) => chunks.push(e.data);
      rec.onstop = () => { stream.getTracks().forEach((t) => t.stop()); if (url) URL.revokeObjectURL(url); url = URL.createObjectURL(new Blob(chunks, { type: rec.mimeType })); audio.src = url; audio.hidden = false; btn.replaceChildren(icon("mic"), "Opnieuw opnemen · Record again"); };
      rec.start(); btn.replaceChildren(icon("stop"), "Stop");
    });
    return el("div", { class: "exam-rec" }, btn, audio);
  }
  function buildSelfCheck(p) {
    reveals.length = 0;
    const sections = [];
    if (p.key === "schrijven") {
      const f = p.form;
      const fields = f.fields.map(([nl, enL], k) => el("label", { class: "exam-field" }, el("span", { class: "label-large", lang: "nl", text: nl }), en(enL, "body-small"),
        el("input", { class: "text-field", type: "text", lang: "nl", autocomplete: "off" }),
        modelBox([el("p", { class: "body-large", lang: "nl", text: f.model[k] })])));
      sections.push(partSection(f.title, f.en, null, [el("p", { class: "body-large", lang: "nl", text: f.intro }), el("div", { class: "exam-form" }, fields), modelBox([checklist(f.check)], "Nakijken · Checklist")]));
      p.tasks.forEach((t, k) => {
        const area = el("textarea", { class: "text-field exam-text", rows: "7", lang: "nl", spellcheck: "false" });
        const count = el("span", { class: "body-small en", text: "0 woorden · words" });
        area.addEventListener("input", () => { const w = area.value.trim().split(/\s+/).filter(Boolean).length; count.textContent = `${w} woorden · words`; });
        sections.push(partSection(`Opdracht ${k + 2} · ${t.title}`, `Task ${k + 2} · ${t.en}`, null,
          [el("p", { class: "body-large", lang: "nl", text: t.intro }), area, count, modelBox([el("p", { class: "body-large exam-model__text", lang: "nl", text: t.model }), checklist(t.check)])]));
      });
    } else {
      const list = el("ol", { class: "ex-list" }, p.prompts.map((s, k) => el("li", { class: "ex-item toets-q" }, el("span", { class: "toets-q__num label-large", text: String(k + 1) }),
        el("div", { class: "ex-item__body" }, el("p", { class: "ex-item__q body-large", lang: "nl", text: s.prompt }), en(s.en, "body-medium"), recorder(),
          modelBox([el("p", { class: "body-large", lang: "nl", text: s.model })])))));
      sections.push(partSection("Spreken", "Speaking", "Say your answer out loud. Record it if you like — the recording stays on this page and is gone when you leave.", [list]));
    }
    counter.replaceChildren(el("span", { class: "body-medium", lang: "nl", text: p.key === "schrijven" ? "Klaar met schrijven?" : "Klaar met spreken?" }));
    handIn.replaceChildren(icon("visibility"), "Klaar", en(" · Show model answers"));
    root.replaceChildren(...sections, bar);
  }
  function finishSelfCheck() {
    handedIn = true; stopClock();
    reveals.forEach((b) => (b.hidden = false));
    root.querySelectorAll("input[type=text], textarea").forEach((x) => (x.readOnly = true));
    bar.remove();
    const back = el("button", { type: "button", class: "btn btn--filled state-layer", onclick: () => location.reload() }, icon("arrow_back"), "Terug naar het examen · Back to the exam");
    root.prepend(el("section", { class: "lesson-section" }, el("div", { class: "card toets-result is-pass" }, el("div", { class: "toets-result__body" },
      el("h2", { class: "headline-small" }, el("span", { lang: "nl", text: "Kijk jezelf na" }), en(" · Check yourself", "title-medium")),
      el("p", { class: "body-medium en", text: "Compare each answer with the model and tick what you did. Your answer doesn't have to be the same — it has to do the job. On the real exam, trained examiners grade this part." }),
      el("div", { class: "toets-result__actions" }, back)))));
    window.scrollTo({ top: root.offsetTop - 80, behavior: "smooth" });
  }

  function partResult(right) {
    const p = PART, g = grade(right), passed = right >= NEED;
    const prev = G.partBest(ID, SLOT);
    if (pts && !pts.award(ID, SLOT, right) && prev === null) { const s = pts.state(); (s.awarded[ID] = s.awarded[ID] || {})[SLOT] = 0; pts.write(s); }
    const allPassed = gradedParts().every((q) => { const b = G.partBest(ID, q.slot); return b !== null && b >= partNeed(q); });
    const before = progress ? progress.done(ID) : false;
    if (allPassed && progress && !before) progress.set(ID);
    window.LeerNL && window.LeerNL.sfx(passed ? "correct" : "wrong");
    const examGrade = G.of(ID);
    const card = el("section", { class: "lesson-section" }, el("div", { class: `card toets-result ${passed ? "is-pass" : "is-fail"}` },
      el("div", { class: `toets-result__grade ${G.cls(g)}`, "aria-label": `Cijfer ${fmtGrade(g)}` }, el("span", { class: "display-medium", text: fmtGrade(g) })),
      el("div", { class: "toets-result__body" },
        el("h2", { class: "headline-small" }, el("span", { lang: "nl", text: `${p.nl}: ${passed ? "gehaald!" : "nog niet gehaald"}` }), en(passed ? " · Passed!" : " · Not passed yet", "title-medium")),
        el("p", { class: "body-large", lang: "nl" }, `${right} van de ${N} goed. Voor een voldoende heb je ${NEED} goed nodig.`),
        el("p", { class: "body-medium", lang: "nl", text: examGrade !== null ? `Je examencijfer is nu ${fmtGrade(examGrade)}.` : "Je examencijfer komt als je alle onderdelen met cijfer hebt gemaakt." }),
        el("p", { class: "body-medium en", text: (allPassed ? "You've passed every graded part of the exam — gefeliciteerd! " : "") + "Scroll down to see the answers. Only your best result per part counts." }),
        el("div", { class: "toets-result__actions" },
          el("button", { type: "button", class: "btn btn--filled state-layer", onclick: () => location.reload() }, icon("arrow_back"), "Terug naar het examen · Back to the exam"),
          el("a", { class: "btn btn--text state-layer", href: "/cijfers" }, icon("grading"), "Cijferlijst · Grades")))));
    root.prepend(card);
    bar.remove();
    window.scrollTo({ top: root.offsetTop - 80, behavior: "smooth" });
    if (allPassed && !before) window.LeerNL && window.LeerNL.toast(`${NAME} gehaald! · Exam passed!`);
  }

  window.LeerNLToets = { grade, questions: Q, parts: data.parts || null };   // for tests
  if (data.parts) { examIntro(); return; }
  if (!Q.length) { root.replaceChildren(el("p", { class: "body-large", text: "Geen vragen gevonden · No questions found." })); return; }
  intro();
})();
