/* ==========================================================================
   Op tijd! · Bus — a simplified version of the new bus station on the south side of
   Groningen Hoofdstation (opened 28 June 2026): two island platforms (perrons A and B)
   with several stops (haltes), reached from the passenger tunnel. No announcements:
   read the screens, follow the line number, check the direction (richting / via) and
   tap "Instappen" when the right bus stands at your stop. Line numbers are made up.
   ========================================================================== */
(() => {
  "use strict";
  const OT = window.OpTijd;
  if (!OT) return;
  const { U } = OT;
  const D = OT.DATA.locations.bus;

  /* ---------------- layout (viewBox 1000 × 640) ---------------- */
  const TUN_Y = 56;
  const ISL = { A: { y: 190, h: 96, stairX: 250 }, B: { y: 440, h: 96, stairX: 300 } };
  const HX = [450, 650, 850];
  const SPOTS = {};   // "A3" → { perron, x, y (where you stand), side, busY }
  D.platforms.forEach((pl) => pl.haltes.forEach((h, i) => {
    const isl = ISL[pl.id], top = i < 3, x = HX[i % 3];
    SPOTS[h] = { perron: pl.id, x, y: top ? isl.y + 4 : isl.y + isl.h - 4, side: top ? -1 : 1, busY: top ? isl.y - 50 : isl.y + isl.h + 8, stairX: isl.stairX, cy: isl.y + isl.h / 2 };
  }));
  const HALTES = Object.keys(SPOTS);
  // The real departures (9292, Groningen Hoofdstation, 15 Dec 2026 16:32–17:08): line, direction, via, stop, minute.
  const DEPS = D.departures.map((x) => ({ ...x, q: D.q[x.nr] || null }));
  const badge = (ld) => (ld.q ? `st-badge--q st-badge--q-${ld.q}` : "");
  // places a bus serves, as words a learner could look for: "Leek - Tolbert" → Leek, Tolbert; "Leek Oostindie" → Leek Oostindie, Leek
  const tokens = (x) => { const t = [...x.to.split(" - "), ...x.via]; return [...new Set([...t, ...t.map((w) => w.split(" ")[0]).filter((w) => w.length > 3 && w !== "P+R")])]; };
  const WALK = 5.5;
  let gBuses, gSigns, gPlayer;

  function draw(G) {
    const map = G.map; map.replaceChildren();
    map.setAttribute("viewBox", "0 0 1000 640");
    map.setAttribute("aria-label", "Plattegrond van het busstation Groningen · Bus station map");
    U.svgEl("rect", { x: 8, y: TUN_Y - 38, width: 984, height: 76, rx: 30, class: "st-hall" }, map);
    U.svgText(map, 640, TUN_Y + 8, "Reizigerstunnel · naar de treinen", "st-hall__label", { "text-anchor": "middle" });
    Object.entries(ISL).forEach(([id, isl]) => {
      U.svgEl("line", { x1: isl.stairX, y1: TUN_Y + 30, x2: isl.stairX, y2: isl.y + 10, class: "st-tunnel" }, map);
      // bus lanes on both sides
      U.svgEl("rect", { x: 340, y: isl.y - 56, width: 650, height: 54, rx: 14, class: "st-lane" }, map);
      U.svgEl("rect", { x: 340, y: isl.y + isl.h + 2, width: 650, height: 54, rx: 14, class: "st-lane" }, map);
      U.svgEl("rect", { x: 20, y: isl.y, width: 970, height: isl.h, rx: 28, class: "st-island" }, map);
      U.svgEl("rect", { x: isl.stairX - 18, y: isl.y + 12, width: 36, height: isl.h - 24, rx: 8, class: "st-stair" }, map);
      U.svgText(map, 40, isl.y + isl.h / 2 + 8, `Perron ${id}`, "st-island__label");
    });
    gSigns = U.svgEl("g", { class: "st-signs" }, map);
    gBuses = U.svgEl("g", { class: "st-buses" }, map);
    Object.entries(SPOTS).forEach(([key, s]) => {
      const r = U.svgEl("rect", { x: s.x - 100, y: s.side < 0 ? s.cy - 106 : s.cy, width: 200, height: 106, class: "st-hit", "data-spot": key }, map);
      r.addEventListener("click", () => (G.round && G.round.player.at === key && !G.round.player.path ? board(G) : G.walkTo(key)));
    });
    gPlayer = G.drawPlayer(map);
  }

  /* ---------------- departures ---------------- */
  const valid = (R, dep) => !dep.cancelled && (R.task.kind === "line" ? dep.ld.nr === R.task.nr && dep.ld.to === R.task.to : tokens(dep.ld).includes(R.task.goal));
  function newRound(G, level, opts = {}) {
    // the real timetable (minutes past the hour as on the real board), repeated every hour
    const t0 = opts.start != null ? opts.start : U.rnd(7, 19) * 3600 + 60 * U.rnd(30, 38);
    const hour = Math.floor(t0 / 3600);
    const R = { t0, time: t0, deps: [], events: [], player: { x: 520, y: TUN_Y, at: null, path: null } };
    const seen = new Set();
    [hour - 1, hour, hour + 1].forEach((h) => DEPS.forEach((x) => {
      const t = h * 3600 + (x.min % 60) * 60, key = `${x.nr}|${x.to}|${t}`;
      if (t < t0 + 60 || t > t0 + 24 * 60 || seen.has(key)) return;
      seen.add(key);
      R.deps.push({ ld: x, time: t, planTime: t, halte: x.halte, plan: x.halte });
    }));
    R.deps.sort((a, b) => a.time - b.time);
    // the bus you need: one you can still reach on foot
    const reachable = R.deps.filter((d) => d.time >= t0 + 5 * 60 && d.time <= t0 + 14 * 60);
    let target = opts.dest ? reachable.find((d) => tokens(d.ld).includes(opts.dest)) : U.pick(reachable);
    if (!target) target = R.deps.find((d) => opts.dest && tokens(d.ld).includes(opts.dest)) || U.pick(reachable);
    let task;
    if (level.task === "line") task = { kind: "line", nr: target.ld.nr, to: target.ld.to, goal: target.ld.to };
    else {
      const goal = opts.dest || U.pick(tokens(target.ld).filter((w) => D.places[w]).concat(target.ld.to).slice(0, 4));
      task = { kind: "place", goal };
    }
    R.task = task;
    R.target = R.deps.find((d) => d.time >= target.time - 600 && valid(R, d) && d.time >= t0 + 5 * 60) || target;
    // changes (level 3): something happens to your bus — the screens say so in Dutch
    if (level.changes) {
      const later = R.deps.filter((d) => valid(R, d) && d.time > R.target.time);
      const what = later.length ? U.pick(["cancel", "halte", "delay"]) : U.pick(["halte", "delay"]);
      const at = t0 + 60 * U.rnd(2, 4), tg = R.target;
      if (what === "cancel") R.events.push({ at, apply: () => { tg.cancelled = true; R.target = later[0]; } });
      if (what === "halte") { const h = U.pick(HALTES.filter((k) => !R.deps.some((d) => d.halte === k && Math.abs(d.time - tg.time) < 300))); R.events.push({ at, apply: () => { tg.halte = h; tg.moved = true; } }); }
      if (what === "delay") R.events.push({ at, apply: () => { tg.time += 5 * 60; tg.delay = 5; } });
      const noise = U.pick(R.deps.filter((d) => !valid(R, d)));
      if (noise) R.events.push({ at: at + 60 * U.rnd(1, 3), apply: () => { if (Math.random() < 0.5) noise.cancelled = true; else { noise.time += 4 * 60; noise.delay = 4; } } });
    }
    return R;
  }

  function pathTo(R, key) {
    const p = R.player, s = SPOTS[key], pts = [];
    const cur = p.at ? SPOTS[p.at] : null;
    if (cur && cur.perron === s.perron) { pts.push([s.x, cur.cy], [s.x, s.y]); return pts; }
    if (cur) pts.push([p.x, cur.cy], [cur.stairX, cur.cy], [cur.stairX, TUN_Y]);
    else if (p.y > TUN_Y + 5) pts.push([p.x, TUN_Y]);
    pts.push([s.stairX, TUN_Y], [s.stairX, s.cy], [s.x, s.cy], [s.x, s.y]);
    return pts;
  }

  const standing = (R) => R.deps.filter((d) => !d.cancelled && !d.gone && R.time >= d.time - 120 && R.time < d.time);
  function busHere(R) { const p = R.player; return !p.path && p.at ? standing(R).find((d) => d.halte === p.at) : null; }
  function board(G) {
    const R = G.round; if (!R || !R.running) return;
    const d = busHere(R); if (!d) return;
    const ok = valid(R, d);
    G.finish({
      ok, title: ok ? "Goede bus! · Right bus!" : "Verkeerde bus · Wrong bus",
      text: ok ? `Je zit in bus ${d.ld.nr} richting ${d.ld.to} · You're on bus ${d.ld.nr} to ${d.ld.to}.`
        : `Dit is bus ${d.ld.nr} richting ${d.ld.to}. ${need(R)}`,
      arrive: d.time + 15 * 60, retry: R.time + 10 * 60, words: wordsFor(R),
    });
  }
  const need = (R) => { const t = R.target; return `Je moest bus ${t.ld.nr} richting ${t.ld.to} hebben, halte ${t.halte} · You needed bus ${t.ld.nr} to ${t.ld.to}, stop ${t.halte}.`; };
  const wordsFor = () => D.words;

  function tick(G, R, dg) {
    G.step(R.player, WALK * dg, WALK);
    R.deps.forEach((d) => { if (!d.gone && R.time >= d.time) d.gone = true; });
    const left = R.deps.filter((d) => valid(R, d) && !d.gone);
    if (!left.length) {
      G.finish({ ok: false, title: "Bus gemist · Missed the bus", text: need(R), retry: R.time + 10 * 60, words: wordsFor(R) });
      return;
    }
    const here = busHere(R);
    G.setAction(here ? { label: `Instappen · Get on (${here.ld.nr})`, icon: "directions_bus", onClick: () => board(G) } : { label: "Instappen · Get on", icon: "directions_bus", disabled: true });
  }

  /* ---------------- rendering ---------------- */
  function note(d) {
    if (d.cancelled) return "Rijdt niet";
    return [d.moved ? `Andere halte: ${d.halte}` : "", d.delay ? `Vertraagd +${d.delay} min` : ""].filter(Boolean).join(" · ");
  }
  function render(G, R, level) {
    const t = R.task, en = level.english;
    G.setTicket(t.kind === "line"
      ? { label: "Jouw bus · Your bus", icon: "directions_bus", nl: `Neem bus ${t.nr} richting ${t.to}.`, en: `Take bus ${t.nr} towards ${t.to} — ${D.places[t.to] || t.to}.` }
      : { label: "Waar ga je heen? · Where to?", icon: "directions_bus", nl: `Je wilt naar ${t.goal}.`, en: `You want to go to ${D.places[t.goal] || t.goal}. Which bus goes there?` });
    const rows = R.deps.filter((d) => !d.gone && d.time >= R.time - 30).slice(0, 9).map((d) => {
      const n = note(d), wait = Math.max(0, Math.ceil((d.time - R.time) / 60));
      return { cells: [U.hhmm(d.planTime), { t: d.ld.nr, badge: true, cls: badge(d.ld) }, { t: d.ld.to, sub: d.ld.via.length ? `via ${d.ld.via.join(", ")}` : "", nl: true },
        { t: d.halte, hot: !!d.moved }, { t: n || (wait <= 5 ? `over ${wait} min.` : ""), nl: true, hot: !!n }] };
    });
    G.setBoard({ title: en ? "Vertrek · Departures" : "Vertrek", head: en ? ["Tijd", "Lijn · Line", "Richting · To", "Halte · Stop", "Opm."] : ["Tijd", "Lijn", "Richting", "Halte", ""], rows,
      note: en ? "Richting = the last stop. Via = stops on the way. The same number can go two ways!" : "" });
    // halte signs: next bus at each stop
    gSigns.replaceChildren();
    HALTES.forEach((h) => {
      const s = SPOTS[h];
      const next = R.deps.find((d) => !d.gone && !d.cancelled && d.halte === h);
      const y = s.side < 0 ? s.cy - 8 : s.cy + 26;
      U.svgText(gSigns, s.x - 90, y, h, "st-halte__id");
      if (next) U.svgText(gSigns, s.x - 52, y, `${next.ld.nr} ${next.ld.to}`, "st-halte__next");
    });
    gBuses.replaceChildren();
    standing(R).concat(R.deps.filter((d) => d.gone && !d.cancelled && R.time < d.time + 20)).forEach((d) => {
      const s = SPOTS[d.halte];
      const inT = Math.min(1, (R.time - (d.time - 120)) / 15), outT = R.time > d.time ? (R.time - d.time) / 20 : 0;
      const x = s.x - 80 + (1 - inT) * 300 - outT * 500;
      const g = U.svgEl("g", { class: "st-bus", transform: `translate(${x} ${s.busY})` }, gBuses);
      U.svgEl("rect", { width: 190, height: 42, rx: 12, class: "st-bus__body" }, g);
      U.svgEl("rect", { x: 6, y: 7, width: 150, height: 28, rx: 6, class: "st-bus__sign" }, g);
      U.svgText(g, 14, 27, `${d.ld.nr}  ${d.ld.to}`, "st-bus__text" + (d.ld.to.length > 12 ? " st-bus__text--sm" : ""));
    });
    G.placePlayer(gPlayer, R.player);
  }

  function goButtons() {
    return D.platforms.map((pl) => ({ label: `Perron ${pl.id}`, buttons: pl.haltes.map((h) => ({ key: h, label: h, aria: `Halte ${h}` })) }));
  }

  OT.scenes.bus = {
    id: "bus", icon: "directions_bus", chime: null, audio: false, nl: "Bus", en: "Bus", place: "Groningen",
    intro: "The new bus station at Groningen Hoofdstation. No announcements here: read the screens, find your bus and check where it goes.",
    levels: D.levels, gate: { 3: "station-3" },
    draw, newRound, tick, render, goButtons, pathTo,
    help: `<h2 class="title-large"><span lang="nl">Woorden op het busstation</span> <span class="en title-medium">· Bus station words</span></h2>
      <p class="body-large">${D.words.map((w) => `<b lang="nl">${w.nl}</b> = ${w.en}`).join(" · ")}.</p>
      <p class="body-large">A bus number goes two ways: <span lang="nl">15 Zernike</span> and <span lang="nl">15 Meerstad</span> are the same line in opposite directions,
        from different stops. The front of the bus shows the number and the last stop. Tap the stop you stand at (or <b>Instappen</b>) to get on.
        The departures are the real ones from 9292 (Groningen Hoofdstation, 15 December 2026, around half past four) — lines, directions, stops (perrons) and minutes.
        <b>Q-link</b> lines have a color (groen 1, blauw 3 and 4, paars 5 and 6, oranje 15).</p>`,
  };
})();
