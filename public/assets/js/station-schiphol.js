/* ==========================================================================
   Op tijd! · Schiphol — a simplified Schiphol: one long lounge with piers M, B, C, D (Schengen)
   and E, F, G, H (non-Schengen) behind passport control. Find your gate among lots of
   announcements that are NOT about your flight. Boarding starts 30 min before departure and
   the gate closes 10 min before; be at the right gate while boarding is open.
   ========================================================================== */
(() => {
  "use strict";
  const OT = window.OpTijd;
  if (!OT) return;
  const { U, A } = OT;
  const D = OT.DATA.locations.schiphol;
  const F = D.folder;
  const P = D.pieces;
  const piece = (k, comma = false) => A.p(P[k], F, comma);
  const BOARD = 30 * 60, CLOSE = 10 * 60;        // boarding starts / gate closes before departure

  /* ---------------- layout (viewBox 1000 × 640) ---------------- */
  const CORR_Y = 566, PIER_TOP = 60, PC_X = 500, PC_WAIT = 150;   // passport control: about 2½ game minutes
  const START = { x: 380, y: CORR_Y };
  const PIER_X = { M: 60, B: 172, C: 284, D: 396, E: 604, F: 716, G: 828, H: 940 };
  const LEVEL_Y = [470, 340, 210];                                // gate rows from the lounge upwards
  const SPOTS = {};                                               // "D43" → { pier, num, x, y, side, schengen }
  D.piers.forEach((p) => p.gates.forEach((n, i) => {
    const side = i % 2 === 0 ? -1 : 1, y = LEVEL_Y[Math.floor(i / 2)];
    SPOTS[p.id + n] = { pier: p.id, num: n, x: PIER_X[p.id] + side * 24, y, side, schengen: p.schengen, cx: PIER_X[p.id] };
  }));
  const GATES = Object.keys(SPOTS);
  const WALK = 3.2;    // map units per game second
  let gPlanes, gPlayer, gPc;

  function draw(G) {
    const map = G.map; map.replaceChildren();
    map.setAttribute("viewBox", "0 0 1000 640");
    map.setAttribute("aria-label", "Plattegrond van Schiphol · Airport map");
    U.svgEl("rect", { x: 8, y: CORR_Y - 38, width: 984, height: 76, rx: 30, class: "st-hall" }, map);
    U.svgText(map, 200, CORR_Y + 52, "Lounge · Schengen", "st-zone__label", { "text-anchor": "middle" });
    U.svgText(map, 770, CORR_Y + 52, "Lounge · niet-Schengen", "st-zone__label", { "text-anchor": "middle" });
    U.svgEl("rect", { x: 450, y: 6, width: 100, height: CORR_Y + 30, rx: 0, class: "st-zone-split" }, map);
    D.piers.forEach((p) => {
      const cx = PIER_X[p.id];
      U.svgEl("rect", { x: cx - 16, y: PIER_TOP, width: 32, height: CORR_Y - PIER_TOP, rx: 14, class: "st-pier" }, map);
      U.svgText(map, cx, PIER_TOP - 14, p.id, "st-island__label", { "text-anchor": "middle" });
      p.gates.forEach((n) => {
        const s = SPOTS[p.id + n];
        U.svgEl("rect", { x: s.side < 0 ? cx - 54 : cx + 16, y: s.y - 26, width: 38, height: 52, rx: 10, class: "st-gate" }, map);
        U.svgText(map, s.side < 0 ? cx - 35 : cx + 35, s.y - 4, p.id, "st-gate__pier", { "text-anchor": "middle" });
        U.svgText(map, s.side < 0 ? cx - 35 : cx + 35, s.y + 16, String(n), "st-gate__num", { "text-anchor": "middle" });
      });
    });
    gPlanes = U.svgEl("g", { class: "st-planes" }, map);
    // passport control in the middle of the lounge
    gPc = U.svgEl("g", { class: "st-pc" }, map);
    U.svgEl("rect", { x: PC_X - 30, y: CORR_Y - 46, width: 60, height: 92, rx: 12 }, gPc);
    U.svgText(gPc, PC_X, CORR_Y - 56, "Paspoortcontrole", "st-pc__label", { "text-anchor": "middle" });
    U.svgText(map, START.x, CORR_Y + 30, "Start", "st-start__label", { "text-anchor": "middle" });
    Object.entries(SPOTS).forEach(([key, s]) => {
      const r = U.svgEl("rect", { x: s.side < 0 ? s.cx - 56 : s.cx, y: s.y - 60, width: 56, height: 110, class: "st-hit", "data-spot": key }, map);
      r.addEventListener("click", () => G.walkTo(key));
    });
    gPlayer = G.drawPlayer(map);
  }

  /* ---------------- flights ---------------- */
  // Real flight numbers from Schiphol (KLM / Transavia), see data/station.json.
  const nice = (f) => `${f.code}\u00a0${f.num}`;
  function makeFlight(t, used, opts = {}) {
    const dests = D.destinations.filter((d) => !(opts.not || []).includes(d.nl) && d.flights.some((x) => !used.flights.has(x.code + x.num)));
    const dest = opts.dest || U.pick(dests);
    const fl = opts.flight || U.pick(dest.flights.filter((x) => !used.flights.has(x.code + x.num)) || dest.flights) || dest.flights[0];
    used.flights.add(fl.code + fl.num);
    const gate = opts.gate || U.pick(GATES.filter((g) => SPOTS[g].schengen === dest.schengen && !used.has(g)));
    used.add(gate);
    return { code: fl.code, num: fl.num, dest, gate, plan: gate, time: t, planTime: t };
  }
  // KL 1734 → kaa · el · een · zeven · drie · vier
  const flightP = (f, comma = false) => {
    const L = f.code, N = f.num;
    return [A.letter(L[0], { show: L, en: L }), A.letter(L[1], { show: "", en: "", tight: true }),
      ...[...N].map((d, i) => ({ ...A.num(Number(d), comma && i === N.length - 1), show: i ? "" : N, en: i ? "" : N }))];
  };
  const gateP = (g, comma = false) => { const s = SPOTS[g]; return [A.letter(s.pier, { en: s.pier }), { ...A.num(s.num, comma), tight: true }]; };
  const destP = (f, comma = true) => A.word(f.dest.nl, f.dest.en, F, comma);
  const ANN = {
    known: (f) => [piece("gateVoorVlucht"), ...flightP(f), piece("naar"), destP(f), piece("isGate"), ...gateP(f.gate)],
    boarding: (f) => [piece("passagiersVanVlucht"), ...flightP(f), piece("naar"), destP(f), piece("boardingBegint"), ...gateP(f.gate)],
    change: (f, from) => [piece("letOp"), piece("vlucht"), ...flightP(f), piece("naar"), destP(f), piece("vertrektNuVanGate"), ...gateP(f.gate, true), piece("inPlaatsVanGate"), ...gateP(from)],
    delay: (f) => [piece("vlucht"), ...flightP(f), piece("naar"), destP(f, false), piece("heeftVertraging"), piece("nieuweVertrektijd"), ...A.time(f.time, false)],
    final: (f) => [piece("laatsteOproep"), ...flightP(f), piece("naar"), destP(f, false), piece("gaDirectNaarGate"), ...gateP(f.gate, true), piece("deGateSluitOver"), A.num(5), piece("minuten")],
    extra: (x) => [A.p(x, F)],
  };

  function newRound(G, level, opts = {}) {
    const used = new Set(); used.flights = new Set();
    const lead = 45 * 60;
    const dep = opts.start != null ? U.niceTime(opts.start + lead + 60 * U.rnd(0, 4)) : U.niceTime(60 * U.rnd(7 * 60, 20 * 60));
    const t0 = dep - lead;
    const kind = U.pick(level.events);
    const mine = makeFlight(dep, used, opts.dest ? { dest: D.destinations.find((d) => d.nl === opts.dest) } : {});
    const R = { t0, time: t0, flights: [mine], ticket: mine, target: mine, events: [], kind, player: { x: START.x, y: START.y, at: null, path: null }, pcWaits: 0 };
    const say = (at, ann, apply) => R.events.push({ at, ann, apply });
    if (level.board === "blank") say(t0 + 150, () => ANN.known(mine));
    if (kind.includes("change")) {
      const from = mine.gate, to = U.pick(GATES.filter((g) => SPOTS[g].schengen === mine.dest.schengen && !used.has(g) && SPOTS[g].pier !== SPOTS[from].pier));
      used.add(to);
      say(t0 + U.rnd(7, 11) * 60, () => ANN.change(mine, from), () => { mine.gate = to; mine.changed = true; });
    }
    if (kind.includes("delay")) {
      const min = U.pick([15, 20, 25]);
      say(t0 + U.rnd(5, 9) * 60, () => ANN.delay(mine), () => { mine.time = U.niceTime(dep + min * 60); mine.delay = min; });
    }
    // boarding + final call for your flight (they follow the delay)
    R.events.push({ due: () => R.time >= mine.time - BOARD, ann: () => ANN.boarding(mine), apply: () => { mine.boarding = true; } });
    R.events.push({ due: () => R.time >= mine.time - CLOSE - 5 * 60 && !(R.player.at === mine.gate && !R.player.path), ann: () => ANN.final(mine), apply: () => { mine.final = true; } });
    // other flights: board rows + announcements that are NOT about your flight
    const others = [];
    const later = () => U.niceTime(t0 + 60 * U.rnd(20, 70));
    if (level.id >= 2) {                                   // a real flight number that sounds almost the same (KL 1955 Athene / KL 1959 Istanbul)
      const near = D.destinations.filter((d) => d !== mine.dest).flatMap((d) => d.flights.map((f) => ({ d, f })))
        .filter(({ f }) => f.code === mine.code && f.num.length === mine.num.length && f.num.slice(0, 2) === mine.num.slice(0, 2));
      if (near.length) { const n = U.pick(near); others.push(makeFlight(later(), used, { dest: n.d, flight: n.f })); }
    }
    if (level.id >= 3) {                                   // another flight to the same city (HV 5951 and HV 5955 to Lissabon)
      const f2 = mine.dest.flights.find((x) => !used.flights.has(x.code + x.num));
      if (f2) others.push(makeFlight(later(), used, { dest: mine.dest, flight: f2 }));
    }
    while (others.length < 6) others.push(makeFlight(later(), used, { not: [mine.dest.nl] }));
    R.flights.push(...others);
    const slots = [];
    for (let i = 0; i < level.distractors; i++) slots.push(t0 + Math.round((60 + i * (26 * 60) / Math.max(1, level.distractors)) + U.rnd(0, 60)));
    const extras = U.shuffle(D.extras);
    slots.forEach((at, i) => {
      const f = others[i % others.length];
      const r = Math.random();
      if (i === 0 && level.id === 1) return say(at, () => ANN.extra(D.extras[0]));
      if (r < 0.35) return say(at, () => ANN.extra(extras[i % extras.length]));
      if (r < 0.6 && level.id >= 2) {
        const from = f.gate, to = U.pick(GATES.filter((g) => SPOTS[g].schengen === f.dest.schengen && !used.has(g))); used.add(to);
        return say(at, () => ANN.change(f, from), () => { f.gate = to; f.changed = true; });
      }
      if (r < 0.8) return say(at, () => ANN.boarding(f), () => { f.boarding = true; });
      return say(at, () => ANN.final(f), () => { f.boarding = true; f.final = true; });
    });
    return R;
  }

  /* ---------------- walking (lounge ↔ piers, passport control costs time) ---------------- */
  function pathTo(R, key) {
    const p = R.player, s = SPOTS[key], pts = [];
    const onPier = p.y < CORR_Y - 20;
    const cx = onPier ? Object.values(PIER_X).reduce((b, x) => (Math.abs(x - p.x) < Math.abs(b - p.x) ? x : b), 9999) : null;
    if (onPier && cx === s.cx) { pts.push([s.cx, p.y], [s.cx, s.y], [s.x, s.y]); return pts; }
    if (onPier) pts.push([cx, p.y], [cx, CORR_Y]);
    const x0 = onPier ? cx : p.x;
    if ((x0 - PC_X) * (s.cx - PC_X) < 0) {          // crossing passport control
      pts.push([PC_X + (x0 < PC_X ? -30 : 30), CORR_Y], { wait: PC_WAIT, x: PC_X, y: CORR_Y, x2: PC_X + (x0 < PC_X ? 32 : -32), label: "Paspoortcontrole" });
    }
    pts.push([s.cx, CORR_Y], [s.cx, s.y], [s.x, s.y]);
    return pts;
  }

  function tick(G, R, dg) {
    G.step(R.player, WALK * dg, WALK);
    const f = R.target, p = R.player;
    const there = !p.path && p.at === f.gate;
    if (there && R.time >= f.time - BOARD) return end(G, R, true);
    if (R.time >= f.time - CLOSE) return end(G, R, false);
  }
  function end(G, R, ok) {
    const f = R.target, p = R.player;
    const nearly = !ok && p.at && SPOTS[p.at].pier === SPOTS[f.gate].pier;
    G.finish({
      ok,
      title: ok ? "Instappen! · Boarding!" : "Gate gesloten · The gate has closed",
      text: ok ? `Je zit in het vliegtuig naar ${f.dest.nl} · You're on the plane to ${f.dest.en}.`
        : `Vlucht ${nice(f)} vertrok van gate ${f.gate} · Flight ${nice(f)} left from gate ${f.gate}.` + (nearly ? " (Right pier, wrong gate!)" : ""),
      arrive: f.time, fly: true, retry: f.time + 60 * 60,
    });
  }

  /* ---------------- rendering ---------------- */
  function status(f, R, live) {
    if (!live) return "";
    if (R.time >= f.time - CLOSE) return "Gate gesloten";
    if (f.final) return "Laatste oproep";
    if (f.boarding || R.time >= f.time - BOARD) return "Boarding";
    return [f.changed ? "Gate gewijzigd" : "", f.delay ? `Vertraagd ${U.hhmm(f.time)}` : ""].filter(Boolean).join(" · ");
  }
  function render(G, R, level) {
    const f = R.ticket;
    const blank = level.board === "blank", live = level.board === "live";
    G.setTicket({ label: "Jouw vlucht · Your flight", icon: "flight", nl: `${nice(f)} naar ${f.dest.nl} · ${U.hhmm(f.planTime)} · Gate ${blank ? "—" : f.plan}`,
      en: `Flight ${nice(f)} to ${f.dest.en}, departs ${U.hhmm(f.planTime)}. Boarding ends 10 minutes before. ` +
        (blank ? "Gate: listen to the announcements!" : `Gate on your boarding pass: ${f.plan}.`) + (f.dest.schengen ? "" : " Not Schengen → passport control.") });
    const rows = R.flights.slice().sort((a, b) => a.planTime - b.planTime).map((x) => {
      const st = status(x, R, live);
      return { mine: x === R.ticket, cells: [U.hhmm(x.planTime), nice(x), { t: x.dest.nl, nl: true }, { t: blank ? "—" : live ? x.gate : x.plan, hot: live && x.changed }, { t: st, nl: true, hot: !!st }] };
    });
    G.setBoard({ title: "Vertrek · Departures", head: ["Tijd", "Vlucht", "Naar", "Gate", "Status"], rows,
      note: { live: "This screen updates when something changes.", planned: "This screen only shows the plan — changes are announced, not shown.", blank: "No gates on this screen yet. Listen!" }[level.board] });
    // gates where a plane is boarding light up
    gPlanes.replaceChildren();
    for (const x of R.flights) {
      if (R.time < x.time - BOARD || R.time > x.time - CLOSE) continue;
      const s = SPOTS[x.gate], cx = s.side < 0 ? s.cx - 35 : s.cx + 35;
      U.svgEl("rect", { x: cx - 19, y: s.y - 26, width: 38, height: 52, rx: 10, class: "st-gate--open" }, gPlanes);
      U.svgText(gPlanes, cx, s.y - 4, s.pier, "st-gate__pier", { "text-anchor": "middle" });
      U.svgText(gPlanes, cx, s.y + 16, String(s.num), "st-gate__num", { "text-anchor": "middle" });
      const g = U.svgEl("g", { transform: `translate(${cx} ${s.y - 40}) scale(.028)` }, gPlanes);
      U.svgEl("path", { d: PLANE, transform: "translate(-480 480)", class: "st-plane" }, g);
    }
    gPc.classList.toggle("is-busy", !!(R.player.waiting));
    G.placePlayer(gPlayer, R.player);
  }
  const PLANE = "M480-120 377-91q-14 4-25.5-4.5T340-118q0-12 3-19.5t8-11.5l69-51v-220l-291 86q-19 5-34-6t-15-31q0-15 5-25t14-15l321-189v-220q0-25 17.5-42.5T480-880q25 0 42.5 17.5T540-820v220l321 189q9 5 14 15t5 25q0 20-15 31t-34 6l-291-86v220l69 51q5 4 8 11.5t3 19.5q0 14-11.5 22.5T583-91l-103-29Z";

  function goButtons() {
    return D.piers.map((p) => ({ label: `Pier ${p.id}${p.schengen ? "" : " *"}`, buttons: p.gates.map((n) => ({ key: p.id + n, label: p.id + n, aria: `Gate ${p.id}${n}` })) }));
  }

  OT.scenes.schiphol = {
    id: "schiphol", icon: "flight", chime: "airport", nl: "Vliegveld", en: "Airport", place: "Schiphol",
    intro: "Schiphol. Find your gate — most announcements are about other flights. Listen for your flight number.",
    levels: D.levels, gate: { 3: "station-3" },
    draw, newRound, tick, render, goButtons, pathTo,
    help: `<h2 class="title-large"><span lang="nl">Woorden op het vliegveld</span> <span class="en title-medium">· Airport words</span></h2>
      <p class="body-large"><b lang="nl">vlucht</b> = flight · <b lang="nl">vertrektijd</b> = departure time · <b lang="nl">het boarden begint</b> = boarding starts ·
        <b lang="nl">laatste oproep</b> = final call · <b lang="nl">de gate sluit</b> = the gate closes · <b lang="nl">vertraging</b> = delay ·
        <b lang="nl">in plaats van</b> = instead of · <b lang="nl">ga direct naar</b> = go straight to · <b lang="nl">bagage</b> = luggage ·
        <b lang="nl">onbeheerd</b> = unattended · <b lang="nl">informatiebalie</b> = information desk.</p>
      <p class="body-large">Flight numbers are read letter by letter, then digit by digit: <span lang="nl">KL 1017</span> = <span lang="nl">kaa el een nul een zeven</span>.
        The flight numbers are real: KL = KLM, HV = Transavia. Long flights have 3 digits (KL 641 to New York), flights in Europe 4.
        Gates are a pier letter and a number: <span lang="nl">D43</span> = <span lang="nl">dee drieënveertig</span>.
        Flights outside the Schengen area (London, Dublin, New York …) leave from piers E–H (marked *), behind <b lang="nl">paspoortcontrole</b> (passport control) — that takes time.
        This map is simplified: at the real Schiphol pier D has both Schengen and non-Schengen gates, and H and M are one pier.</p>`,
  };
})();
