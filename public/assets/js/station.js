/* ==========================================================================
   Op tijd! — controller: place tabs (Trein · Vliegveld · Bus · Metro · Tram · Reizen),
   levels, the game clock, announcements, results and journeys that chain places together.
   Scenes live in station-trein.js, station-schiphol.js, station-bus.js and station-rit.js;
   shared helpers + audio in station-core.js. Nothing is saved.
   ========================================================================== */
(() => {
  "use strict";
  const OT = window.OpTijd;
  if (!OT) return;
  const { root, DATA, U, A, audio } = OT;
  const api = window.LeerNL || { toast: () => {}, sfx: () => {} };
  const $ = (sel) => root.querySelector(sel);
  const ORDER = ["trein", "schiphol", "bus", "metro", "tram"];
  const SCENES = OT.scenes;
  const TEST_SPEED = Number(new URLSearchParams(location.search).get("speed")) || 0;   // for automated tests only
  const unlockedId = (id) => !id || !window.LeerNL || !window.LeerNL.points || window.LeerNL.points.unlocked(id);

  let scene = null, level = null, roundNo = 0, R = null, raf = 0, lastTs = 0, subsOn = false, tab = "trein", J = null;
  let action = null;
  let fast = 1;   // game-speed buttons (1× 2× 4×), per visit only — nothing is saved

  /* ---------------- context handed to the scenes ---------------- */
  const map = $(".st-map");
  const G = {
    map, U, A,
    get round() { return R; },
    get level() { return level; },
    toast: (m) => api.toast && api.toast(m),
    announce,
    finish,
    walkTo(key) {
      if (!R || !R.running || !scene.pathTo) return;
      audio.unlock();
      if (R.player.waiting) { G.toast("Even wachten bij de paspoortcontrole · Wait at passport control"); return; }
      R.player.path = scene.pathTo(R, key); R.player.at = null; R.player.goal = key; R.player.waiting = 0;
      root.querySelectorAll(".st-go__btn").forEach((b) => b.classList.toggle("is-goal", b.dataset.spot === key));
    },
    // Move along the path (budget = map units this frame, speed = map units per game second).
    // A waypoint { wait, x, y, x2 } makes you stand at (x, y) for `wait` game seconds, then puts you at x2.
    step(p, budget, speed = 1) {
      while (p.path && p.path.length && budget > 0) {
        const w = p.path[0];
        if (!Array.isArray(w)) {
          if (!w.started) { w.started = true; w.left = w.wait; p.x = w.x; p.y = w.y; p.waiting = w.label || true; }
          const t = budget / speed;
          if (w.left > t) { w.left -= t; return; }
          budget -= w.left * speed; p.path.shift(); p.waiting = null; if (w.x2 != null) p.x = w.x2;
          continue;
        }
        const [tx, ty] = w, dx = tx - p.x, dy = ty - p.y, d = Math.hypot(dx, dy);
        if (d <= budget) { p.x = tx; p.y = ty; budget -= d; p.path.shift(); }
        else { p.x += dx / d * budget; p.y += dy / d * budget; budget = 0; }
      }
      if (p.path && !p.path.length) { p.path = null; p.at = p.goal; }
    },
    drawPlayer(svg) {
      const g = U.svgEl("g", { class: "st-player" }, svg);
      U.svgEl("circle", { r: 15, class: "st-player__body" }, g);
      U.svgEl("circle", { r: 4, cy: -3, cx: -5, class: "st-player__eye" }, g);
      U.svgEl("circle", { r: 4, cy: -3, cx: 5, class: "st-player__eye" }, g);
      return g;
    },
    placePlayer(g, p) { if (g) g.setAttribute("transform", `translate(${p.x} ${p.y})`); },
    setTicket({ label, icon, nl, en }) {
      $(".st-ticket__label").innerHTML = `${U.ICON(icon || "task_alt")} <span></span>`;
      $(".st-ticket__label span").textContent = label;
      $(".st-ticket__train").textContent = nl;
      $(".st-ticket__en").textContent = en;
    },
    setBoard,
    setAction(a) {
      action = a;
      const b = $(".st-act");
      if (!a) { b.hidden = true; return; }
      b.hidden = false; b.disabled = !!a.disabled;
      const key = `${a.icon}|${a.label}`;
      if (b.dataset.key !== key) { b.dataset.key = key; b.innerHTML = `${U.ICON(a.icon || "arrow_forward")} <span></span>`; b.querySelector("span").textContent = a.label; }
    },
    refreshGo: () => drawGoButtons(),
  };

  /* ---------------- departures board / screen ---------------- */
  function setBoard({ title, head = [], rows = [], note = "", line = null, screen = null }) {
    $(".st-board__title").textContent = title;
    const scr = $(".st-screen");
    scr.hidden = !screen;
    if (screen) {
      $(".st-screen__small").textContent = screen.small; $(".st-screen__big").textContent = screen.big;
      const lamp = $(".st-screen__lamp"); lamp.textContent = screen.lamp || ""; lamp.hidden = !screen.lamp;
    }
    const ln = $(".st-linemap");
    ln.hidden = !line;
    if (line) {
      ln.replaceChildren(U.make("span", "label-medium st-linemap__name", line.name));
      const ol = U.make("ol", "st-linemap__stops");
      line.stops.forEach((s) => { const li = U.make("li", (s.here ? "is-here " : "") + (s.goal ? "is-goal" : ""), s.nl); li.lang = "nl"; ol.append(li); });
      ln.append(ol);
    }
    const table = $(".st-board__table");
    table.hidden = !head.length;
    const thr = table.querySelector("thead tr"); thr.replaceChildren();
    head.forEach((h) => { const th = U.make("th", "", h); th.lang = "nl"; thr.append(th); });
    const tb = table.querySelector("tbody"); tb.replaceChildren();
    rows.forEach((r) => {
      const tr = U.make("tr", r.mine ? "is-mine" : "");
      r.cells.forEach((c) => {
        const cell = typeof c === "object" ? c : { t: c };
        const td = U.make("td", cell.hot ? "is-note" : "");
        if (cell.badge) td.append(U.make("span", `st-badge ${cell.cls || ""}`, cell.t)); else td.append(document.createTextNode(cell.t));
        if (cell.sub) td.append(U.make("small", "st-sub-line", cell.sub));
        if (cell.nl) td.lang = "nl";
        tr.append(td);
      });
      tb.append(tr);
    });
    $(".st-board__note").textContent = note;
  }

  /* ---------------- go buttons ---------------- */
  function drawGoButtons() {
    const box = $(".st-go"); box.replaceChildren();
    const groups = scene.goButtons(R);
    box.classList.toggle("st-go--rows", groups.length > 2);
    groups.forEach((gr) => {
      const row = U.make("div", "st-go__group");
      const p = U.make("p", "label-large", gr.label);
      const wrap = U.make("div", "st-go__buttons"); wrap.setAttribute("role", "group"); wrap.setAttribute("aria-label", gr.label);
      gr.buttons.forEach((b) => {
        const btn = U.make("button", "tile-word st-go__btn state-layer", b.label);
        btn.type = "button"; btn.dataset.spot = b.key; btn.setAttribute("aria-label", b.aria || b.label);
        btn.addEventListener("click", () => G.walkTo(b.key));
        wrap.append(btn);
      });
      row.append(p, wrap); box.append(row);
    });
  }

  /* ---------------- rounds ---------------- */
  function newRound(opts = {}) {
    stop();
    roundNo++;
    R = scene.newRound(G, level, opts);
    Object.assign(R, { speed: TEST_SPEED || level.speed, log: [], queue: [], playing: false, running: false, done: false, lastAnn: null, opts });
    R.events.sort((a, b) => (a.at ?? 1e12) - (b.at ?? 1e12));
    $(".st-result").hidden = true;
    scene.draw(G);
    G.setAction(null);
    scene.render(G, R, level);
    drawGoButtons();
    showClock();
    $(".st-start span").textContent = "Start";
    $(".st-start").hidden = false; $(".st-replay").disabled = true;
    hideSub();
    R.events.forEach((e) => { if (typeof e.ann === "function") { try { audio.preload(e.ann()); } catch {} } });
  }
  function start() {
    audio.unlock();
    if (!R || R.done) { if (J) return runLeg(); newRound(); }
    R.running = true;
    $(".st-start").hidden = true;
    lastTs = 0;
    cancelAnimationFrame(raf); raf = requestAnimationFrame(tick);
  }
  function stop() { cancelAnimationFrame(raf); if (R) R.running = false; audio.stop(); }

  function tick(ts) {
    if (!R || !R.running) return;
    const dt = lastTs ? Math.min(0.1, (ts - lastTs) / 1000) : 0; lastTs = ts;
    // Faster game speed, but back to normal while an announcement is playing so the clock never runs ahead of what you hear.
    const dg = dt * R.speed * (R.playing ? 1 : fast * (R.boost || 1));   // boost: long rides between stations go quicker
    R.time += dg;
    for (const e of R.events) {
      if (e.fired) continue;
      const due = e.at != null ? R.time >= e.at : e.due && e.due();
      if (!due) continue;
      e.fired = true;
      if (e.apply) e.apply();
      if (e.ann) announce(typeof e.ann === "function" ? e.ann() : e.ann);
    }
    scene.tick(G, R, dg);
    if (!R.running) return;
    scene.render(G, R, level);
    showClock();
    raf = requestAnimationFrame(tick);
  }
  function showClock() { $(".st-clock__time").textContent = R ? U.hhmm(R.time) : "--:--"; }

  /* ---------------- announcements ---------------- */
  function announce(ps) {
    if (!R || scene.audio === false) return;
    R.queue.push(ps); R.log.push(ps);
    if (!R.playing) nextAnn();
  }
  async function nextAnn() {
    const ps = R.queue.shift();
    if (!ps) { R.playing = false; return; }
    const mine = R;
    R.playing = true; R.lastAnn = ps; $(".st-replay").disabled = false;
    showSub(ps, false);
    const r = await audio.render(ps, scene.chime);
    if (mine !== R) return;
    if (!r.complete) {
      showSub(ps, true);
      audio.playChime(scene.chime || "train");
      setTimeout(() => mine === R && nextAnn(), Math.min(9000, 1200 + A.text(ps).length * 55));
      return;
    }
    audio.play(r.url, () => setTimeout(() => mine === R && nextAnn(), 400));
  }
  async function replay() {
    if (!R || !R.lastAnn) return;
    audio.unlock();
    const ps = R.lastAnn; showSub(ps, false);
    const r = await audio.render(ps, scene.chime);
    if (!r.complete) { showSub(ps, true); return; }
    audio.play(r.url);
  }
  function showSub(ps, missing) {
    const box = $(".st-sub");
    box.hidden = !(subsOn || level.subtitles || missing);
    $(".st-sub__nl").textContent = A.text(ps);
    $(".st-sub__en").textContent = A.en(ps);
    $(".st-sub__en").hidden = !(level.subtitles || subsOn);
    $(".st-sub__missing").hidden = !missing;
  }
  function hideSub() { $(".st-sub").hidden = true; $(".st-sub__nl").textContent = ""; $(".st-sub__en").textContent = ""; }

  /* ---------------- end of a round ---------------- */
  function finish(res) {
    if (!R || R.done) return;
    R.running = false; R.done = true; cancelAnimationFrame(raf);
    G.setAction(null);
    scene.render(G, R, level);
    api.sfx(res.ok ? "correct" : "wrong");
    const box = $(".st-result"); box.hidden = false; box.replaceChildren();
    box.className = `st-result ${res.ok ? "is-ok" : "is-miss"}`;
    const head = U.make("div", "st-result__head");
    head.innerHTML = U.ICON(res.ok ? "check_circle" : "cancel", "icon st-result__icon");
    const ht = U.make("div");
    ht.append(U.make("b", "headline-small", res.title), U.make("span", "body-medium", res.text));
    head.append(ht); box.append(head);
    // transcript: every announcement, piece by piece
    if (R.log.length || scene.audio !== false) {
      const tr = U.make("div", "st-transcript");
      tr.append(U.make("p", "label-large", "Wat werd er omgeroepen? · What was announced?"));
      R.log.forEach((ps) => {
        const row = U.make("div", "st-ann");
        const line = U.make("p", "body-large st-ann__nl", A.text(ps)); line.lang = "nl";
        const chips = U.make("ol", "st-ann__chips");
        ps.forEach((x) => {
          if (!x.nl || x.show === "") return;
          const li = U.make("li", "ontleding__w");
          const b = U.make("b", "", x.show); b.lang = "nl";
          li.append(b, U.make("span", "", x.en)); chips.append(li);
        });
        row.append(line, chips); tr.append(row);
      });
      if (!R.log.length) tr.append(U.make("p", "body-medium", "—"));
      box.append(tr);
    }
    if (res.words) {
      const tr = U.make("div", "st-transcript");
      tr.append(U.make("p", "label-large", "Woorden op de schermen · Words on the screens"));
      const chips = U.make("ol", "st-ann__chips");
      res.words.forEach((w) => { const li = U.make("li", "ontleding__w"); const b = U.make("b", "", w.nl); b.lang = "nl"; li.append(b, U.make("span", "", w.en)); chips.append(li); });
      tr.append(chips); box.append(tr);
    }
    const actions = U.make("div", "st-result__actions");
    const btn = (label, icon, fn, cls = "btn--filled") => { const b = U.make("button", `btn ${cls} state-layer`); b.type = "button"; b.innerHTML = `${U.ICON(icon)} <span></span>`; b.querySelector("span").textContent = label; b.addEventListener("click", fn); actions.append(b); return b; };
    if (J) journeyResult(res, box, btn);
    else {
      const lastOfLevel = roundNo % (level.rounds || 3) === 0;
      const nextLevel = scene.levels.find((l) => l.id === level.id + 1);
      const nextOpen = nextLevel && unlockedId(scene.gate && scene.gate[nextLevel.id]);
      if (res.ok && lastOfLevel && nextLevel && nextOpen) btn(`Niveau ${nextLevel.id} · Next level`, "arrow_forward", () => setLevel(nextLevel));
      else btn("Volgende rit · Next trip", "arrow_forward", () => { newRound(); start(); });
    }
    box.append(actions);
    box.scrollIntoView({ block: "nearest", behavior: "smooth" });
    if (!J) { $(".st-start").hidden = false; $(".st-start span").textContent = "Nieuwe rit · New trip"; }
  }

  /* ---------------- journeys (random: station-reizen.js) ---------------- */
  const JR = OT.journey;
  const legName = (leg) => JR.legName(leg);
  const RAIL = (DATA.locations.treinrit || {}).lines || [];
  function startJourney(def, lv) {
    if (!def) return;
    J = { def, idx: 0, lv, misses: 0, clock: def.start, log: [], lastTrain: null };
    J.begin = J.clock;
    $(".st-journeys").hidden = true; root.classList.remove("is-picking");
    runLeg();
  }
  function runLeg() {
    const leg = J.def.legs[J.idx], last = J.idx === J.def.legs.length - 1;
    scene = SCENES[leg.loc];
    level = scene.levels.find((l) => l.id === J.lv) || scene.levels[0];
    $(".st-intro").textContent = leg.loc === "trein" ? `${leg.station}. Listen to the announcements and get to the right platform before your train leaves.` : scene.intro;
    $(".st-level-info").textContent = level.info;
    setHelp();
    drawStrip();
    // in the train: the line you actually got on (the station may have given you another one than planned)
    let line = leg.line;
    if (leg.loc === "treinrit" && J.lastTrain) {
      const L = RAIL.find((x) => x.nr === J.lastTrain.line);
      if (L && L.stops.includes(leg.from) && L.stops.includes(leg.to)) line = L.nr;
    }
    newRound({ start: J.clock, dest: leg.dest, from: leg.from, to: leg.to, ride: leg.ride || 0, walk: last ? J.def.endWalk : 0,
      station: leg.station, force: leg.force, aboard: leg.aboard || leg.loc === "treinrit", arriveOn: leg.arriveOn,
      prefer: leg.prefer, rail: leg.rail, noTransfer: true, line });
    $(".st-start span").textContent = J.idx ? "Verder · Continue" : "Start";
  }
  function drawStrip() {
    const s = $(".st-jstrip"); s.hidden = !J; s.replaceChildren();
    if (!J) return;
    const d = J.def;
    const title = U.make("div", "st-jstrip__title");
    title.append(U.make("b", "title-medium", d.nl), U.make("span", "body-medium en", ` · ${d.en} · ${U.hhmm(J.begin)}`));
    title.querySelector("b").lang = "nl";
    const story = U.make("p", "body-medium st-jstrip__story");
    const snl = U.make("span", "", d.story.nl); snl.lang = "nl";
    story.append(snl);
    if (J.lv < 3) story.append(U.make("span", "en", ` ${d.story.en}`));
    const parts = [title, story];
    if (d.tip) {
      const tip = U.make("p", "body-medium st-jstrip__tip");
      tip.innerHTML = U.ICON("info");
      const txt = U.make("span", "");
      const tnl = U.make("span", "", d.tip.nl); tnl.lang = "nl"; txt.append(tnl);
      if (J.lv < 3) txt.append(U.make("span", "en", ` ${d.tip.en}`));
      tip.append(txt);
      parts.push(tip);
    }
    // level 1 shows the whole route; from level 2 you only see the legs you have reached
    const ol = U.make("ol", "st-jstrip__legs");
    d.legs.forEach((leg, i) => {
      const hidden = J.lv > 1 && i > J.idx;
      const li = U.make("li", i < J.idx ? "is-done" : i === J.idx ? "is-now" : "");
      li.innerHTML = U.ICON(i < J.idx ? "check" : hidden ? "route" : SCENES[leg.loc].icon);
      const t = U.make("span", "", hidden ? "…" : legName(leg)); t.lang = "nl"; li.append(t);
      ol.append(li);
    });
    const quit = U.make("button", "btn btn--text btn--sm state-layer"); quit.type = "button"; quit.innerHTML = `${U.ICON("close")} <span>Stoppen · Quit</span>`;
    quit.addEventListener("click", () => { stop(); J = null; setTab("reizen"); });
    s.append(...parts, ol, quit);
  }
  function journeyResult(res, box, btn) {
    if (!res.ok) {
      btn("Opnieuw · Try again (the next one)", "replay", () => { J.misses++; J.clock = res.retry || R.time + 600; runLeg(); start(); });
      return;
    }
    if (res.train) J.lastTrain = res.train;
    J.idx++;
    if (J.idx < J.def.legs.length) {
      const next = J.def.legs[J.idx];
      J.clock = res.arrive + 60 * (next.walk || 0);
      const nextName = J.lv > 1 ? "" : ` Volgende · Next: ${legName(next)}.`;
      box.append(U.make("p", "body-medium st-result__next", `Je komt om ${U.hhmm(res.arrive)} aan · You arrive at ${U.hhmm(res.arrive)}.${nextName}`));
      btn(J.lv > 1 ? "Verder · Continue" : `Verder · Continue: ${legName(next)}`, "arrow_forward", () => { runLeg(); start(); });
      drawStrip();
      return;
    }
    const arrive = res.arrive || R.time;
    const card = U.make("div", "st-done");
    card.innerHTML = U.ICON("emoji_events", "icon st-done__icon");
    const t = U.make("div");
    const end = res.fly ? `je vliegt om ${U.hhmm(arrive)} · your plane leaves at ${U.hhmm(arrive)}` : `aangekomen om ${U.hhmm(arrive)} · arrived at ${U.hhmm(arrive)}`;
    const head = res.fly ? "Goede vlucht! · Have a good flight!" : J.def.arrive ? `${J.def.arrive.nl} · ${J.def.arrive.en}` : "Aangekomen! · You made it!";
    t.append(U.make("b", "title-large", head),
      U.make("span", "body-medium", `Vertrokken om ${U.hhmm(J.begin)} · Left at ${U.hhmm(J.begin)}; ${end}. ` +
        (J.misses ? `${J.misses}× gemist · missed ${J.misses}×.` : "Niets gemist! · Nothing missed!")));
    card.append(t); box.append(card);
    J.idx = J.def.legs.length; drawStrip();
    const lv = J.lv;
    btn("Nog een reis · Another journey", "route", () => { stop(); startJourney(JR.make(lv), lv); });
  }
  function drawJourneys() {
    const box = $(".st-journeys"); box.replaceChildren();
    box.append(U.make("p", "body-large en", "Travel from door to door. Every journey is new: where you live, where you go and why are picked at random — sometimes you're on your way back home. The route uses the real lines; at the start you get the information you would have in real life."));
    const lvRow = U.make("div", "st-levels st-levels--3"); lvRow.setAttribute("role", "group"); lvRow.setAttribute("aria-label", "Moeilijkheid · Difficulty");
    const LV = [{ id: 1, nl: "Makkelijk", en: "Easy: you see the whole route" }, { id: 2, nl: "Normaal", en: "Normal: only the tip, one leg at a time" }, { id: 3, nl: "Moeilijk", en: "Hard: Dutch only", unlock: "station-3" }];
    let chosen = J ? J.lv : 1;
    LV.forEach((l) => {
      const b = levelButton(l, l.unlock);
      b.setAttribute("aria-pressed", String(l.id === chosen));
      b.addEventListener("click", () => { if (b.classList.contains("is-locked")) return; chosen = l.id; lvRow.querySelectorAll(".st-level").forEach((x) => x.setAttribute("aria-pressed", String(Number(x.dataset.level) === chosen))); });
      lvRow.append(b);
    });
    box.append(lvRow);
    const go = U.make("button", "card card--interactive st-jcard st-jcard--new state-layer"); go.type = "button";
    go.innerHTML = `<span class="st-jcard__icon">${U.ICON("route")}</span>`;
    const body = U.make("span", "st-jcard__body");
    const h = U.make("b", "title-large", "Nieuwe reis"); h.lang = "nl";
    body.append(h, U.make("span", "body-medium en", "New journey — a surprise"));
    const kinds = U.make("span", "st-jcard__legs");
    (DATA.reizen ? DATA.reizen.scenarios : []).forEach((sc) => {
      const k = U.make("span", "st-jcard__kind"); k.innerHTML = U.ICON(sc.icon);
      const n = U.make("span", "body-small", sc.nl); n.lang = "nl"; k.append(n); kinds.append(k);
    });
    body.append(kinds);
    go.append(body);
    go.addEventListener("click", () => startJourney(JR.make(chosen), chosen));
    box.append(go);
    if (window.LeerNL && window.LeerNL.refreshPoints) window.LeerNL.refreshPoints();
  }

  /* ---------------- tabs, levels, help ---------------- */
  function levelButton(l, unlock) {
    const b = U.make("button", "st-level state-layer"); b.type = "button"; b.dataset.level = l.id;
    b.innerHTML = `<span class="st-level__num">${l.id}</span><span><b lang="nl"></b><span class="st-level__en"></span></span>`;
    if (unlock) b.dataset.unlock = unlock;
    b.querySelector("b").textContent = l.nl; b.querySelector(".st-level__en").textContent = l.en;
    return b;
  }
  function drawLevels() {
    const lv = $(".st-levels--main"); lv.replaceChildren();
    lv.classList.toggle("st-levels--3", scene.levels.length === 3);
    scene.levels.forEach((l) => {
      const b = levelButton(l, scene.gate && scene.gate[l.id]);
      b.addEventListener("click", () => setLevel(l));
      lv.append(b);
    });
    if (window.LeerNL && window.LeerNL.refreshPoints) window.LeerNL.refreshPoints();   // lock the buttons just made
  }
  function setLevel(l) {
    level = l; roundNo = 0;
    root.querySelectorAll(".st-levels--main .st-level").forEach((b) => b.setAttribute("aria-pressed", String(Number(b.dataset.level) === l.id)));
    $(".st-level-info").textContent = l.info;
    newRound();
  }
  function setHelp() { $(".st-help .info-card__body").innerHTML = scene.help; }
  function setTab(id) {
    stop();
    tab = id;
    root.querySelectorAll(".st-place").forEach((b) => b.setAttribute("aria-selected", String(b.dataset.place === id)));
    const picking = id === "reizen";
    if (picking) {
      J = null;
      root.classList.add("is-picking");
      $(".st-journeys").hidden = false; $(".st-jstrip").hidden = true;
      $(".st-intro").textContent = "Reizen · Journeys: tram, train, plane, metro and bus — one after the other.";
      drawJourneys();
      return;
    }
    root.classList.remove("is-picking");
    J = null; $(".st-journeys").hidden = true; drawStrip();
    scene = SCENES[id];
    $(".st-intro").textContent = scene.intro;
    $(".st-replay").hidden = $(".st-subs").hidden = scene.audio === false;
    drawLevels(); setHelp();
    setLevel(scene.levels[0]);
  }

  const tabs = $(".st-places");
  [...ORDER, "reizen"].forEach((id) => {
    const s = SCENES[id];
    const b = U.make("button", "st-place state-layer"); b.type = "button"; b.dataset.place = id; b.setAttribute("role", "tab");
    b.innerHTML = `${U.ICON(s ? s.icon : "route")}<span><b lang="nl"></b><span class="st-place__en"></span></span>`;
    b.querySelector("b").textContent = s ? s.nl : "Reizen";
    b.querySelector(".st-place__en").textContent = s ? s.place : "Journeys";
    b.addEventListener("click", () => { history.replaceState(null, "", `#${id}`); setTab(id); });
    tabs.append(b);
  });
  // the replay/subs buttons follow the scene; the action button runs the scene's current action
  $(".st-start").addEventListener("click", start);
  $(".st-replay").addEventListener("click", replay);
  $(".st-act").addEventListener("click", () => { audio.unlock(); if (action && !action.disabled && action.onClick) action.onClick(); });
  root.querySelectorAll(".st-speed__btn").forEach((b) => b.addEventListener("click", () => {
    fast = Number(b.dataset.speed) || 1;
    root.querySelectorAll(".st-speed__btn").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
  }));
  $(".st-subs").addEventListener("click", () => {
    subsOn = !subsOn; $(".st-subs").setAttribute("aria-pressed", String(subsOn));
    if (R && R.lastAnn) showSub(R.lastAnn, false);
  });

  window.LeerNLStation = { get round() { return R; }, get scene() { return scene && scene.id; }, get journey() { return J; },   // read-only peek for tests
    journeyWith: (lv, want) => { setTab("reizen"); startJourney(JR.make(lv, want), lv); } };
  const first = location.hash.slice(1);
  setTab([...ORDER, "reizen"].includes(first) ? first : "trein");
})();
