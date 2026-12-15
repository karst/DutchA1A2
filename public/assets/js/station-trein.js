/* ==========================================================================
   Op tijd! · Trein — a simplified Utrecht Centraal (islands 5|7 … 21, every track an a and b part).
   Listen to the announcements and walk to the right platform before your train leaves.
   ========================================================================== */
(() => {
  "use strict";
  const OT = window.OpTijd;
  if (!OT) return;
  const { U, A } = OT;
  const D = OT.DATA.locations.trein;
  const F = D.folder;
  const P = D.pieces;
  const piece = (k, comma = false) => A.p(P[k], F, comma);
  // Stations: Utrecht Centraal (the main one) and Groningen with their real 9292 boards; every other station a journey
  // leaves from is generated from the rail network (real lines and stop order, estimated minutes, simplified platforms).
  const RAIL = ((OT.DATA.locations.treinrit || {}).lines) || [];
  const RZ = OT.DATA.reizen || {};
  const STATIONS = { utrecht: { station: D.station, islands: D.islands, lines: D.lines }, ...(D.more || {}) };
  const mod = (a, n) => ((a % n) + n) % n;
  const cum = (L) => L.minutes.reduce((a, m) => (a.push(a[a.length - 1] + m), a), [0]);
  const goesOn = (L, k, dir) => (dir > 0 ? k < L.stops.length - 1 || L.ends[1] !== L.stops[L.stops.length - 1] : k > 0 || L.ends[0] !== L.stops[0]);
  // the stops after station k in direction dir, ending with the real end station
  function after(L, k, dir) {
    const s = dir > 0 ? L.stops.slice(k + 1) : L.stops.slice(0, k).reverse();
    const end = L.ends[dir > 0 ? 1 : 0];
    if (s[s.length - 1] !== end) s.push(end);
    return s;
  }
  // minute past the hour the line leaves station k (fwd/back give one known departure)
  function depMin(L, k, dir) {
    const ref = dir > 0 ? L.fwd : L.back;
    if (!ref) return null;
    const c = cum(L), last = c[c.length - 1], r = L.stops.indexOf(ref[0]);
    if (r < 0) return null;
    return mod(dir > 0 ? ref[1] + c[k] - c[r] : ref[1] + (last - c[k]) - (last - c[r]), 60);
  }
  const MAJOR = new Set(["Utrecht Centraal", "Groningen", "Zwolle", "Amersfoort Centraal", "Schiphol Airport", "Amsterdam Zuid", "Amsterdam Centraal",
    "'s-Hertogenbosch", "Eindhoven Centraal", "Assen", "Almere Centrum", "Lelystad Centrum", "Amsterdam Bijlmer ArenA"]);
  const mainOf = (L, s) => (L.type === "sprinter" ? s.slice(0, -1).slice(0, 3) : s.slice(0, -1).filter((x) => MAJOR.has(x)).slice(0, 3));
  function genStation(name) {
    const def = (RZ.stations || {})[name] || {};
    const lay = Array.isArray(def) ? def : def.islands || [["1", "2"]];
    const real = def.tracks || {};                                    // platforms from 9292 per "LINE>END"
    const tracks = lay.flat(), lines = [], byNext = new Map();
    RAIL.forEach((L) => {
      const k = L.stops.indexOf(name); if (k < 0) return;
      [1, -1].forEach((dir) => {
        if (!goesOn(L, k, dir)) return;
        const s = after(L, k, dir);
        if (!byNext.has(s[0])) byNext.set(s[0], tracks[byNext.size % tracks.length]);   // trains to the same next station share a platform
        lines.push({ line: L.nr, type: L.type, stops: s, main: mainOf(L, s), min: depMin(L, k, dir), every: L.every, track: real[`${L.nr}>${s[s.length - 1]}`] || byNext.get(s[0]) });
      });
    });
    return { station: name, islands: lay.map((t) => ({ tracks: t })), lines, simplified: true };
  }
  // the real boards list main stops only: add every stop of the same line and direction from the rail network
  function mergeRail(st) {
    st.lines.forEach((ld) => {
      const L = RAIL.find((x) => x.nr === ld.line); if (!L) return;
      const k = L.stops.indexOf(st.station); if (k < 0) return;
      const last = ld.stops[ld.stops.length - 1];
      const dir = L.ends[1] === last ? 1 : L.ends[0] === last ? -1 : after(L, k, 1).includes(ld.stops[0]) ? 1 : -1;
      if (!goesOn(L, k, dir)) return;
      ld.main = ld.main || ld.stops.slice(0, -1);
      const a = after(L, k, dir), cut = a.indexOf(last);              // a train that ends early (S61 to Assen) stops there
      ld.stops = [...new Set([...(cut >= 0 ? a.slice(0, cut) : a.slice(0, -1)), ...ld.stops])];
    });
  }
  Object.values(STATIONS).forEach(mergeRail);
  const BYNAME = {};
  Object.entries(STATIONS).forEach(([k, st]) => { BYNAME[st.station] = k; });
  Object.keys(RZ.stations || {}).forEach((n) => { if (!BYNAME[n]) { STATIONS[n] = genStation(n); BYNAME[n] = n; } });
  const stationKey = (x) => (STATIONS[x] ? x : BYNAME[x] || (RAIL.some((L) => L.stops.includes(x)) ? (STATIONS[x] = genStation(x), BYNAME[x] = x) : "utrecht"));
  OT.stationKey = stationKey;
  const DEST = Object.fromEntries(D.destinations.map((d) => [d.nl, d]));
  Object.entries((OT.DATA.locations.treinrit || {}).stops || {}).forEach(([n, s]) => { if (!DEST[n]) DEST[n] = { nl: n, en: s.en || n }; });
  Object.values(STATIONS).forEach((st) => st.lines.forEach((l) => l.stops.forEach((n) => { if (!DEST[n]) DEST[n] = { nl: n, en: n }; })));
  const dest = (d, comma = false) => { d = typeof d === "string" ? DEST[d] : d; return A.word(d.nl, d.en, F, comma); };
  // NS line numbers (2027 timetable): every line-direction from Utrecht with its main stops; the last stop is where it goes.
  let LDS = [];
  const serves = (ld, place) => ld.stops.includes(place);
  const track = (t, sec, comma = false) => [A.num(Number(t)), { ...A.p(P[sec], F, comma), tight: true }];
  const head = (tr) => [piece(D.types[tr.type].piece), dest(tr.dest, true), piece("van"), ...A.time(tr.planTime)];   // always the planned time
  const ANN = {
    plan: (tr) => [...head(tr), piece("vertrektVanSpoor"), ...track(tr.track, tr.sec)],
    change: (tr, from) => [piece("letOp"), ...head(tr), piece("vertrektVanSpoor"), ...track(tr.track, tr.sec, true), piece("inPlaatsVanSpoor"), ...track(from.track, from.sec)],
    delay: (tr, min) => [...head(tr), piece("heeftOngeveer"), A.num(min), piece("minutenVertraging")],
    ready: (tr) => [...head(tr), piece("staatKlaarOpSpoor"), ...track(tr.track, tr.sec)],
    soon: (tr) => [...head(tr), piece("vertrektOverTweeMinuten")],
    cancel: (tr, alt, goal) => [piece("letOp"), ...head(tr), piece("rijdtVandaagNiet"), piece("reizigersNaar"), dest(goal, true),
      piece(D.types[alt.type].piece2), ...A.time(alt.planTime), piece("vanafSpoor"), ...track(alt.track, alt.sec)],
    transfer: (tr, alt, goal, via) => [piece("letOp"), ...head(tr), piece("rijdtVandaagNiet"), piece("reizigersNaar"), dest(goal, true),
      piece("reizenVia"), dest(via, true), piece(D.types[alt.type].piece3), ...A.time(alt.planTime), piece("vanafSpoor"), ...track(alt.track, alt.sec, true), piece("enStappenOver")],
  };

  /* ---------------- layout ---------------- */
  const HALL_Y = 60, TOP = 132, MID = 376, BOT = 620;
  let islands = [], SPOTS = {}, ALL_TRACKS = [], ST = null;
  function useStation(key) {
    ST = STATIONS[stationKey(key)] || STATIONS.utrecht;
    const n = ST.islands.length;
    islands = ST.islands.map((isl, i) => ({ ...isl, cx: 500 + (i - (n - 1) / 2) * 158 }));
    SPOTS = {};    // "7b" → { x, y, island, side }
    islands.forEach((isl, i) => isl.tracks.forEach((t, k) => {
      const side = isl.tracks.length === 1 ? 1 : k === 0 ? -1 : 1;
      ["a", "b"].forEach((sec) => { SPOTS[t + sec] = { track: t, sec, island: i, side, x: isl.cx + side * 17, y: sec === "a" ? (TOP + MID) / 2 : (MID + BOT) / 2, tx: isl.cx + side * 54 }; });
    }));
    ALL_TRACKS = islands.flatMap((i) => i.tracks);
    LDS = ST.lines.map((l, i) => { const e = l.stops[l.stops.length - 1]; return { ...l, i, dest: DEST[e] || (DEST[e] = { nl: e, en: e }) }; });
  }
  useStation("utrecht");
  const WALK = 11;   // map units per game second
  let gTrains, gPlayer;

  function draw(G) {
    const map = G.map; map.replaceChildren();
    map.setAttribute("viewBox", "0 0 1000 640");
    map.setAttribute("aria-label", `Plattegrond van ${ST.station} · Station map`);
    U.svgEl("rect", { x: 8, y: 18, width: 984, height: 86, rx: 28, class: "st-hall" }, map);
    U.svgText(map, 500, 50, `Stationshal · ${ST.station}`, "st-hall__label", { "text-anchor": "middle" });
    islands.forEach((isl) => {
      isl.tracks.forEach((t, k) => {
        const x = isl.cx + (SPOTS[t + "a"].side * 54);
        U.svgEl("rect", { x: x - 16, y: TOP - 4, width: 32, height: BOT - TOP + 8, rx: 6, class: "st-bed" }, map);
        [-7, 7].forEach((d) => U.svgEl("line", { x1: x + d, y1: TOP, x2: x + d, y2: BOT, class: "st-rail" }, map));
      });
      U.svgEl("rect", { x: isl.cx - 34, y: TOP, width: 68, height: BOT - TOP, rx: 18, class: "st-island" }, map);
      U.svgEl("line", { x1: isl.cx - 30, y1: MID, x2: isl.cx + 30, y2: MID, class: "st-split" }, map);
      U.svgEl("rect", { x: isl.cx - 14, y: 96, width: 28, height: 44, rx: 6, class: "st-stair" }, map);
      U.svgText(map, isl.cx, 88, isl.tracks.join(" | "), "st-island__label", { "text-anchor": "middle" });
      isl.tracks.forEach((t, k) => ["a", "b"].forEach((sec) => {
        const s = SPOTS[t + sec];
        U.svgText(map, isl.cx + s.side * 20, s.y - 94 + 6, t + sec, "st-spot__label", { "text-anchor": "middle" });
      }));
    });
    gTrains = U.svgEl("g", { class: "st-trains" }, map);
    Object.entries(SPOTS).forEach(([key, s]) => {
      const r = U.svgEl("rect", { x: s.side < 0 ? s.tx - 22 : islands[s.island].cx, y: s.sec === "a" ? TOP : MID, width: Math.abs(s.tx - islands[s.island].cx) + 22,
        height: (BOT - TOP) / 2, class: "st-hit", "data-spot": key }, map);
      r.addEventListener("click", () => G.walkTo(key));
    });
    gPlayer = G.drawPlayer(map);
  }

  /* ---------------- trains ---------------- */
  function freeTrack(used) { return U.pick(ALL_TRACKS.filter((t) => !used.has(t))) || U.pick(ALL_TRACKS); }   // small stations: tracks get shared
  // Real timetable (9292, 15 Dec 2026): a line leaves at minute `min` past the hour, every `every` minutes, from `track`.
  function nextTime(ld, after) {
    if (ld.min == null) return null;
    const every = ld.every || 60;
    let t = Math.floor(after / 3600) * 3600 + ld.min * 60 - 3600;
    while (t < after) t += every * 60;
    return t;
  }
  function makeTrain(ld, t0, used, opts = {}) {
    const t = opts.track || (ld.track && !opts.newTrack ? ld.track : freeTrack(used)); used.add(t);
    const time = opts.time || t0 + 60 * U.rnd(4, 14);
    return { ld, line: ld.line, type: ld.type, dest: ld.dest, track: t, sec: opts.sec || U.pick(["a", "b"]), time, planTime: time, plan: null };
  }
  // Choose the train on your ticket and where you are going. Cancel/transfer need a real alternative line.
  function chooseTicket(kind, goalWanted, force, prefer, railOk, when) {
    if (force) {                                   // a journey can say what goes wrong (e.g. IC17 → travel via Utrecht with IC5)
      const ld = LDS.find((x) => x.line === force.line && serves(x, goalWanted)) || LDS.find((x) => x.line === force.line);
      const alt = LDS.find((x) => x.line === force.alt && serves(x, force.via));
      return { ld, goal: goalWanted, alt, via: force.via };
    }
    for (let n = 0; n < 300; n++) {
      const cands = goalWanted ? LDS.filter((x) => serves(x, goalWanted)) : LDS;
      const best = prefer && prefer.length ? cands.filter((x) => prefer.includes(x.line)) : [];   // journeys: the fastest line(s) of the plan
      // in a journey you take the first of the fastest trains
      const soon = when != null && best.length ? best.slice().sort((a, b) => (nextTime(a, when) ?? 1e9) - (nextTime(b, when) ?? 1e9)) : null;
      const ld = soon && n < 20 ? soon[0] : U.pick(best.length ? best : cands);
      if (!ld) return null;
      const goal = goalWanted || ld.dest.nl;
      if (kind === "cancel") {
        const alts = LDS.filter((x) => x.line !== ld.line && serves(x, goal) && (!railOk || railOk.includes(x.line)));
        if (!alts.length) continue;
        return { ld, goal, alt: U.pick(alts) };
      }
      if (kind === "transfer") {
        const before = ld.stops.slice(0, ld.stops.indexOf(goal));
        const opts = before.flatMap((v) => LDS.filter((x) => x.line !== ld.line && serves(x, v) && !serves(x, goal)).map((x) => ({ v, x })));
        if (!opts.length) continue;
        const o = U.pick(opts);
        return { ld, goal, alt: o.x, via: o.v };
      }
      return { ld, goal };
    }
    return null;
  }

  function newRound(G, level, opts = {}) {
    useStation(opts.station || "utrecht");
    const used = new Set();
    const lead = 60 * (level.id === 1 ? 9 : level.id === 2 ? 8 : 7);
    let kind = opts.force ? opts.force.kind : U.pick(level.events);
    if (opts.noTransfer && kind === "transfer") kind = "cancel";       // random journeys keep to their planned route
    const when = opts.start != null ? opts.start + lead : null;
    let pick = chooseTicket(kind, opts.dest, opts.force, opts.prefer, opts.rail, when);
    if (!pick && kind === "transfer") { kind = "cancel"; pick = chooseTicket(kind, opts.dest, null, opts.prefer, opts.rail, when); }
    if (!pick) { kind = "change"; pick = chooseTicket(kind, opts.dest, null, opts.prefer, opts.rail, when); }
    const from = opts.start != null ? opts.start + lead : 60 * U.rnd(7 * 60, 20 * 60);
    const dep = nextTime(pick.ld, from) || U.niceTime(from + 60 * U.rnd(0, 3));
    const t0 = dep - lead;
    const ticket = makeTrain(pick.ld, t0, used, { time: dep });
    ticket.plan = { track: ticket.track, sec: ticket.sec };
    const R = { forced: !!opts.force, t0, time: t0, ticket, target: ticket, goal: pick.goal, trains: [ticket], events: [], kind, ride: opts.ride || 0, player: { x: 500, y: HALL_Y, at: null, path: null } };
    // changing trains: you start on the platform where your last train came in
    if (opts.arriveOn) {
      const k = U.pick(Object.keys(SPOTS).filter((x) => !used.has(SPOTS[x].track)));
      Object.assign(R.player, { x: SPOTS[k].x, y: SPOTS[k].y, at: k }); used.add(SPOTS[k].track); R.arrivedOn = k;
    }
    const say = (at, ann, apply) => R.events.push({ at, ann, apply });
    if (level.board === "blank") say(t0 + 25, () => ANN.plan(ticket));
    if (kind.includes("change")) {
      const from = { track: ticket.track, sec: ticket.sec };
      const to = { track: freeTrack(used), sec: U.pick(["a", "b"]) }; used.add(to.track);
      say(t0 + Math.round(lead * (level.id === 1 ? 0.25 : 0.45)), () => ANN.change(ticket, from), () => { ticket.track = to.track; ticket.sec = to.sec; ticket.changed = true; });
    }
    if (kind.includes("delay")) {
      const min = U.pick([5, 10, 15]);
      say(t0 + Math.round(lead * 0.6), () => ANN.delay(ticket, min), () => { ticket.delay = min; ticket.time = dep + min * 60; });
    }
    if (kind.includes("ready")) say(t0 + Math.round(lead * 0.8), () => ANN.ready(ticket));
    if (kind === "cancel") {
      const alt = makeTrain(pick.alt, t0, used, { time: nextTime(pick.alt, dep + 120) || U.niceTime(dep + 60 * U.rnd(3, 6)) });
      R.trains.push(alt);
      say(t0 + Math.round(lead * 0.4), () => ANN.cancel(ticket, alt, pick.goal), () => { ticket.cancelled = true; R.target = alt; });
    }
    if (kind === "transfer") {
      const alt = makeTrain(pick.alt, t0, used, { time: nextTime(pick.alt, dep + 60) || U.niceTime(dep + 60 * U.rnd(2, 5)) });
      R.trains.push(alt); R.transfer = true;
      say(t0 + Math.round(lead * 0.4), () => ANN.transfer(ticket, alt, pick.goal, pick.via), () => { ticket.cancelled = true; R.target = alt; });
    }
    // "vertrekt over twee minuten" for your train (helpful in the first levels)
    if (level.id <= 2) R.events.push({ due: () => R.time >= R.ticket.time - 120 && !R.ticket.cancelled, ann: () => ANN.soon(ticket) });
    const usedLd = new Set(R.trains.map((t) => t.ld));
    // the other trains on the board: their real times in the next 20 minutes
    LDS.filter((x) => !usedLd.has(x) && x.dest !== ticket.dest).map((x) => ({ x, t: nextTime(x, t0 + 180) || U.niceTime(t0 + 60 * U.rnd(3, 16)) }))
      .filter((o) => o.t <= t0 + 20 * 60).sort((a, b) => a.t - b.t).slice(0, 6)
      .forEach((o) => R.trains.push(makeTrain(o.x, t0, used, { time: o.t, track: o.x.track && used.has(o.x.track) ? freeTrack(used) : null })));
    U.shuffle(R.trains.slice(1).filter((t) => t.dest !== ticket.dest)).slice(0, level.distractors).forEach((tr, i) => {
      const at = t0 + Math.round(lead * (0.12 + 0.22 * (i + 1)));
      if (Math.random() < 0.5 && level.id >= 2) {
        const from = { track: tr.track, sec: tr.sec }, to = { track: freeTrack(used), sec: U.pick(["a", "b"]) }; used.add(to.track);
        say(at, () => ANN.change(tr, from), () => { tr.track = to.track; tr.sec = to.sec; tr.changed = true; });
      } else say(at, () => ANN.plan(tr));
    });
    R.trains.forEach((tr) => { if (!tr.plan) tr.plan = { track: tr.track, sec: tr.sec }; });
    return R;
  }

  /* ---------------- walking ---------------- */
  function pathTo(R, key) {
    const p = R.player, s = SPOTS[key], pts = [];
    const cur = p.at ? SPOTS[p.at] : null;
    let isl = cur ? cur.island : null;
    if (isl === null && p.y > TOP - 10) isl = islands.reduce((best, x, i) => (Math.abs(x.cx - p.x) < Math.abs(islands[best].cx - p.x) ? i : best), 0);
    if (isl === s.island) { pts.push([s.x, s.y]); return pts; }
    if (isl !== null) { const cx = islands[isl].cx; pts.push([cx, Math.max(p.y, TOP + 8)], [cx, HALL_Y]); }
    else if (p.y > HALL_Y + 5) pts.push([p.x, HALL_Y]);
    const tx = islands[s.island].cx;
    pts.push([tx, HALL_Y], [tx, TOP + 8], [s.x, s.y]);
    return pts;
  }

  function tick(G, R, dg) {
    G.step(R.player, WALK * dg, WALK);
    if (R.time >= R.target.time) {
      const tgt = R.target, p = R.player;
      const ok = !p.path && p.at === tgt.track + tgt.sec;
      const nearly = !ok && p.at && SPOTS[p.at].track === tgt.track;
      const label = trainLabel(tgt).toLowerCase();
      G.finish({
        ok,
        title: ok ? "Gehaald! · You made it!" : "Trein gemist · Missed it",
        text: ok ? `Je zit in de ${label} · You're on the ${tgt.line} to ${tgt.dest.en}.`
          : `Je trein vertrok van spoor ${tgt.track}${tgt.sec} · Your train left from platform ${tgt.track}${tgt.sec}.` + (nearly ? " (Right track, wrong part — a or b!)" : ""),
        arrive: tgt.time + 60 * (R.ride + (R.transfer && !R.forced ? 25 : 0)), train: { line: tgt.line, dest: tgt.dest.nl },
        retry: tgt.time + 10 * 60,
      });
    }
  }

  /* ---------------- rendering ---------------- */
  function trainLabel(tr) { return `${tr.type === "intercity" ? "intercity" : "sprinter"} ${tr.line} naar ${tr.dest.nl}`; }
  // "via": the main stops; in a journey also your station when this train stops there
  const via = (tr, goal) => {
    const v = (tr.ld.main || tr.ld.stops.slice(0, -1)).slice();
    if (goal && goal !== tr.dest.nl && serves(tr.ld, goal) && !v.includes(goal)) v.push(goal);
    return v;
  };
  function render(G, R, level) {
    const t = R.ticket;
    const goal = R.goal !== t.dest.nl ? ` You're going to ${(DEST[R.goal] || {}).en || R.goal}.` : "";
    G.setTicket({ label: "Jouw trein · Your train", icon: "train", nl: `${t.line} naar ${t.dest.nl} · ${U.hhmm(t.planTime)}`,
      en: (R.arrivedOn ? `Your train came in on platform ${R.arrivedOn}. ` : "") + `${t.type === "intercity" ? "Intercity" : "Sprinter"} ${t.line} to ${t.dest.en}, leaves at ${U.hhmm(t.planTime)}.${goal}` + (level.board === "blank" ? " Listen for the platform!" : ` Planned: platform ${t.plan.track}${t.plan.sec}.`) });
    const live = level.board === "live";
    const rows = R.trains.slice().sort((a, b) => a.planTime - b.planTime).map((tr) => {
      const plat = level.board === "blank" ? "—" : live ? `${tr.track}${tr.sec}` : `${tr.plan.track}${tr.plan.sec}`;
      let note = "";
      if (live) note = tr.cancelled ? "Rijdt niet" : [tr.changed ? "Spoorwijziging" : "", tr.delay ? `+${tr.delay} min` : ""].filter(Boolean).join(" · ");
      return { mine: tr === R.ticket, cells: [U.hhmm(tr.planTime), { t: tr.line, badge: true, cls: tr.type === "intercity" ? "st-badge--ic" : "st-badge--spr" },
        { t: tr.dest.nl, sub: via(tr, R.goal).length ? `via ${via(tr, R.goal).join(", ")}` : "", nl: true }, { t: plat, hot: live && tr.changed }, { t: note, nl: true, hot: !!note }] };
    });
    G.setBoard({ title: "Vertrek · Departures", head: ["Tijd", "Lijn", "Naar", "Spoor", "Opm."], rows,
      note: { live: "This board updates when something changes.", planned: "This board only shows the plan — changes are announced, not shown.", blank: "No platforms on this board. Listen!" }[level.board] });
    // trains on the map
    gTrains.replaceChildren();
    for (const tr of R.trains) {
      if (tr.cancelled) continue;
      const arrive = tr.time - (level.id >= 3 ? 70 : 150), gone = tr.time + 20;
      if (R.time < arrive || R.time > gone) continue;
      const s = SPOTS[tr.track + tr.sec];
      const leaving = R.time > tr.time ? (R.time - tr.time) / 20 : 0;
      const y0 = (tr.sec === "a" ? TOP + 8 : MID + 8) + leaving * 300;
      const g = U.svgEl("g", { class: `st-train st-train--${tr.type}` }, gTrains);
      U.svgEl("rect", { x: s.tx - 13, y: y0, width: 26, height: (MID - TOP) - 16, rx: 12 }, g);
      if (level.id <= 2) {
        U.svgText(g, s.tx, y0 + (MID - TOP) / 2, `${tr.line} ${tr.dest.nl.replace(" Centraal", " C.").replace("'s-Hertogenbosch", "'s-Hertogenb.")}`, "st-train__label",
          { "text-anchor": "middle", transform: `rotate(-90 ${s.tx} ${y0 + (MID - TOP) / 2})` });
      }
    }
    G.placePlayer(gPlayer, R.player);
  }

  function goButtons() {
    return [{ label: "Loop naar spoor · Walk to platform", buttons: ALL_TRACKS.flatMap((t) => ["a", "b"].map((sec) => ({ key: t + sec, label: t + sec, aria: `Spoor ${t}${sec}` }))) }];
  }

  OT.scenes.trein = {
    id: "trein", icon: "train", chime: "train", nl: "Trein", en: "Train", place: "Utrecht Centraal",
    intro: "Utrecht Centraal. Listen to the announcements and get to the right platform before your train leaves.",
    levels: D.levels, gate: { 3: "station-3", 4: "station-4" },
    draw, newRound, tick, render, goButtons,
    pathTo, arrived: (R, key) => key === R.target.track + R.target.sec,
    help: `<h2 class="title-large"><span lang="nl">Woorden op het station</span> <span class="en title-medium">· Station words</span></h2>
      <p class="body-large"><b lang="nl">spoor</b> = platform/track · <b lang="nl">vertrekt</b> = departs · <b lang="nl">in plaats van</b> = instead of ·
        <b lang="nl">vertraging</b> = delay · <b lang="nl">rijdt niet</b> = isn't running · <b lang="nl">overstappen</b> = to change trains ·
        <b lang="nl">reizigers</b> = passengers · <b lang="nl">ongeveer</b> = about.</p>
      <p class="body-large">Since 13 December 2026 every Dutch train has a <b>line number</b>, like a bus: <b>IC</b> = intercity, <b>S</b> = sprinter.
        IC31 to Venlo and IC31 to Dordrecht are the same line in opposite directions. The board shows the last stop and the main stops <span lang="nl">via</span> the way —
        to get to Schiphol you take a train <i>via</i> Schiphol Airport. (Line numbers, routes, times and platforms come from the real timetable — NS and 9292, December 2026.)</p>
      <p class="body-large">Platforms have an <b>a</b> part (near the hall) and a <b>b</b> part (further down). 7b means: track 7, the far end.
        Times are said as two numbers: <span lang="nl">veertien twaalf</span> = 14:12.</p>`,
  };
})();
