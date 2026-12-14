/* ==========================================================================
   Lesson engine — renders a lesson JSON file into the page.
   Section types: vocab, text, info, exercise
   Exercise kinds: truefalse, choice, listen, match, spell, say, repeat
   Audio: /audio/<lesson-id>/<slug(text)>.mp3 for every "nl" and "audio" field
   (played by app.js through [data-audio] buttons). Nothing is saved.
   ========================================================================== */
(() => {
  "use strict";

  const root = document.getElementById("lesson");
  if (!root) return;
  const LESSON_ID = root.dataset.id;
  const ICONS = "/assets/icons/icons.svg";

  /* ---------------- helpers ---------------- */
  // Keep in sync with audio_slug() in includes/layout.php
  const slug = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
  // Two recordings per text: <slug>.nl.mp3 = Dutch speaker (no accent, for LISTENING)
  // and <slug>.mp3 = English-accent version (for REPEATING). Keep in sync with layout.php.
  const audioSrc = (text, mode = "listen") => {
    const base = `/audio/${LESSON_ID}/${slug(text)}`;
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
    listen: { icon: "volume_up", cls: "icon-btn--tonal", label: "Luister · Listen" },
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
    return { foot, answer(ok) { done++; if (ok) right++; update(); } };
  }

  /* ---------------- section renderers ---------------- */
  const render = {
    vocab(s) {
      return el("section", { class: "lesson-section" }, sectionHead(s),
        el("div", { class: "vocab-grid" }, s.items.map((w) =>
          el("article", { class: "card vocab-card" },
            el("div", { class: "vocab-card__text" },
              nl(w.nl, "vocab-card__nl"),
              en(w.en),
              w.say ? el("span", { class: "say-hint body-medium" }, "Say: ", el("b", { text: w.say })) : null,
              w.note ? el("span", { class: "vocab-card__note body-medium", text: w.note }) : null),
            audioPair(w.nl)))));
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
      const box = el("section", { class: "lesson-section exercise" });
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
      icon(ok ? "check_circle" : "cancel", "icon feedback__icon"),
      el("div", { class: "feedback__body" },
        el("b", { class: "feedback__verdict", text: ok ? "Goed! · Right!" : "Helaas · Not quite" }),
        nlText ? el("span", { class: "feedback__nl body-large", lang: "nl", text: nlText }) : null,
        enText ? el("span", { class: "feedback__en body-medium", text: enText }) : null));
  }
  function mark(li, ok) {
    li.classList.add("is-answered", ok ? "is-right" : "is-wrong-answer");
    sfx(ok);
  }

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
    return el("div", { class: "options", role: "group" }, btns);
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
        el("li", { class: "repeat-chip" }, audioBtn(it.nl, "icon-btn--sm", null, "accent"), nl(it.nl), it.en ? en(it.en, "body-medium") : null)));
    },
  };

  /* ---------------- progress: locks, completion and the cheat ---------------- */
  const progress = window.LeerNL && window.LeerNL.progress;
  const lessonId = root.dataset.id;
  const requires = JSON.parse(root.dataset.requires || "null");
  const before = JSON.parse(root.dataset.before || "[]");
  const next = JSON.parse(root.dataset.next || "null");
  const lessonUrl = (id) => `/les.php?id=${encodeURIComponent(id)}`;

  function lockScreen() {
    const go = el("a", { class: "btn btn--filled state-layer", href: lessonUrl(requires.id) },
      icon("arrow_back"), `Naar les ${requires.number} · Go to lesson ${requires.number}`);
    const cheat = el("button", { type: "button", class: "btn btn--text btn--sm state-layer" }, icon("lock_open"),
      "Toch openen · Open anyway (marks the earlier lessons as done)");
    cheat.addEventListener("click", () => { progress.set(before); location.reload(); });
    return el("section", { class: "lesson-section" },
      el("div", { class: "card lock-card" },
        el("div", { class: "lock-card__icon", "aria-hidden": "true" }, icon("lock")),
        el("h2", { class: "headline-small" }, el("span", { lang: "nl", text: "Deze les is nog op slot" }), en(" · This lesson is still locked", "title-medium")),
        el("p", { class: "body-large" }, "Doe eerst ", el("b", { lang: "nl", text: `les ${requires.number} ${requires.nl}` }), ".",
          el("br"), en(`Finish the exercises of lesson ${requires.number} (${requires.en}) first — then this one opens.`, "body-medium")),
        el("div", { class: "lock-card__actions" }, go, cheat)));
  }

  function finishCard(total) {
    const doneBoxes = new Set();
    const status = el("p", { class: "body-large finish-card__status" });
    const nextBtn = next ? el("a", { class: "btn btn--filled state-layer", href: lessonUrl(next.id) },
      `Volgende les · ${next.number}`, icon("arrow_forward")) : null;
    const cheat = el("button", { type: "button", class: "btn btn--text btn--sm state-layer finish-card__cheat" });
    const card = el("section", { class: "lesson-section" },
      el("div", { class: "card finish-card" },
        el("div", { class: "finish-card__icon", "aria-hidden": "true" }, icon("task_alt")),
        el("div", { class: "finish-card__body" }, status, el("div", { class: "finish-card__actions" }, nextBtn, cheat))));
    const paint = () => {
      const done = progress.done(lessonId);
      card.querySelector(".finish-card").classList.toggle("is-done", done);
      if (nextBtn) nextBtn.hidden = !done;
      status.replaceChildren(done
        ? el("span", {}, el("b", { lang: "nl", text: "Les klaar!" }), " · Lesson complete." + (next ? ` Lesson ${next.number} is open.` : ""))
        : el("span", {}, el("b", { lang: "nl", text: `Nog ${total - doneBoxes.size} van ${total} oefeningen` }),
            ` · ${total - doneBoxes.size} of ${total} exercises to go — finish them to open the next lesson.`));
      cheat.replaceChildren(icon(done ? "replay" : "check"), done ? "Markeer als niet klaar · Mark as not done" : "Markeer als klaar · Mark as complete");
    };
    cheat.addEventListener("click", () => { progress.set(lessonId, !progress.done(lessonId)); paint(); });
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
      // Shapes inside rendered content (none yet), keep hook for future
    })
    .catch(() => {
      root.replaceChildren(el("p", { class: "body-large", text: "Kon de les niet laden · Could not load the lesson." }));
    });
})();
