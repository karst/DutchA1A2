/* ==========================================================================
   Op tijd! · Metro (Amsterdam, line 52) and Tram (Utrecht, line 22).
   1) On the platform: pick the right line and direction (richting) and get on. Inside you hear
      "Deze metro gaat naar …" — wrong one? Get off before "De deuren sluiten".
   2) The ride: listen for "Volgende halte: …" and tap "Uitstappen" at your stop.
   Stop names are real; the station drawings are simplified.
   ========================================================================== */
(() => {
  "use strict";
  const OT = window.OpTijd;
  if (!OT) return;
  const { U, A } = OT;

  function makeScene(id, D, meta) {
    const F = D.folder, P = D.pieces, S = D.stops, LAST = S.length - 1;
    const piece = (k, comma = false) => A.p(P[k], F, comma);
    const stopP = (name, en) => A.word(name, en || name, F);
    const VEH = D.vehicle.nl;            // "metro" / "tram"
    const TRAVEL = 85, DWELL = 60, WALK = 7;
    let gVeh, gPlayer;

    /* ---------------- platforms at a stop ---------------- */
    // Platforms by direction. Metro: one line per direction (+ the 51/53/54 platform at Centraal Station).
    // Tram: trams 20, 21 and 22 all run Centrumzijde ⇄ P+R Science Park; towards the city 20 and 21 go on to Nieuwegein-Zuid / IJsselstein-Zuid.
    const towards = (dir) => (dir > 0 ? S[LAST].nl : D.lines ? "Centraal Station" : S[0].nl);
    function platformsAt(i) {
      const list = [];
      if (i < LAST) list.push({ dir: 1, label: `${D.lines ? "" : D.line + "  "}richting ${towards(1)}` });
      if (i > 0) list.push({ dir: -1, label: `${D.lines ? "" : D.line + "  "}richting ${towards(-1)}` });
      if (D.others && S[i].nl === "Centraal Station") list.push({ dir: 0, label: D.others.map((o) => o.nr).join(" · "), others: D.others });
      return U.shuffle(list).map((p, k) => ({ ...p, n: k + 1 }));
    }
    function vehicleFor(p) {
      if (p.others) { const o = U.pick(p.others); return { line: o.nr, to: o.to }; }
      if (D.lines) { const o = U.pick(D.lines[p.dir > 0 ? "up" : "down"]); return { line: o.nr, to: o.to }; }
      return { line: D.line, to: towards(p.dir) };
    }
    const Y0 = 150, GAP = 108;
    const platY = (k) => Y0 + k * GAP;

    function drawStation(G, R) {
      const map = G.map; map.replaceChildren();
      const h = Math.max(470, Y0 + R.plats.length * GAP + 40);
      map.setAttribute("viewBox", `0 0 1000 ${h}`);
      map.setAttribute("aria-label", `${VEH === "metro" ? "Metrostation" : "Tramhalte"} ${S[R.from].nl}`);
      U.svgEl("rect", { x: 8, y: 18, width: 984, height: 76, rx: 28, class: "st-hall" }, map);
      U.svgText(map, 500, 64, `${VEH === "metro" ? "Metrostation" : "Halte"} ${S[R.from].nl}`, "st-hall__label", { "text-anchor": "middle" });
      U.svgEl("line", { x1: 120, y1: 94, x2: 120, y2: platY(R.plats.length - 1), class: "st-tunnel" }, map);
      R.plats.forEach((p, k) => {
        const y = platY(k);
        U.svgEl("rect", { x: 160, y: y - 52, width: 830, height: 34, rx: 10, class: "st-lane" }, map);
        [-42, -28].forEach((d) => U.svgEl("line", { x1: 165, y1: y + d, x2: 985, y2: y + d, class: "st-rail" }, map));
        U.svgEl("rect", { x: 70, y: y - 14, width: 920, height: 40, rx: 16, class: "st-island" }, map);
        U.svgText(map, 90, y + 12, `${k + 1}`, "st-island__label");
        const sign = U.svgEl("g", { class: "st-psign" }, map);
        U.svgEl("rect", { x: 330, y: y - 10, width: 260, height: 32, rx: 8 }, sign);
        U.svgText(sign, 342, y + 12, p.label, "st-psign__text");
        const r = U.svgEl("rect", { x: 60, y: y - 56, width: 935, height: 86, class: "st-hit", "data-spot": `p${k + 1}` }, map);
        r.addEventListener("click", () => (G.round && G.round.player.at === `p${k + 1}` && !G.round.player.path && vehHere(G.round) ? getOn(G) : G.walkTo(`p${k + 1}`)));
      });
      gVeh = U.svgEl("g", { class: "st-vehicles" }, map);
      gPlayer = G.drawPlayer(map);
    }

    function drawRide(G, R) {
      const map = G.map; map.replaceChildren();
      map.setAttribute("viewBox", "0 0 1000 600");
      map.setAttribute("aria-label", `In de ${VEH} · In the ${D.vehicle.en}`);
      const order = R.ride.order;
      const x0 = 70, x1 = 930, step = (x1 - x0) / Math.max(1, order.length - 1);
      R.ride.xs = order.map((_, k) => x0 + k * step);
      U.svgEl("rect", { x: 8, y: 18, width: 984, height: 60, rx: 24, class: "st-hall" }, map);
      U.svgText(map, 500, 56, `${VEH === "metro" ? "Metro" : "Tram"} ${R.on.line} · richting ${R.on.to}`, "st-hall__label", { "text-anchor": "middle" });
      U.svgEl("line", { x1: x0, y1: 210, x2: x1, y2: 210, class: "st-line" }, map);
      order.forEach((si, k) => {
        const x = R.ride.xs[k];
        U.svgEl("circle", { cx: x, cy: 210, r: 12, class: `st-stop${si === R.from ? " is-from" : ""}` }, map);
        const t = U.svgText(map, x + 8, 250, S[si].nl, "st-stop__label", { "text-anchor": "end", transform: `rotate(-55 ${x + 8} 250)` });
        t.setAttribute("lang", "nl");
      });
      gVeh = U.svgEl("g", { class: "st-vehicles" }, map);
    }

    /* ---------------- round ---------------- */
    function newRound(G, level, opts = {}) {
      const t0 = opts.start != null ? opts.start : 60 * U.rnd(7 * 60, 20 * 60);
      let from, to;
      if (opts.from) { from = S.findIndex((s) => s.nl === opts.from); to = S.findIndex((s) => s.nl === opts.to); }
      else {
        const pool = level.task === "landmark" ? S.map((s, k) => k).filter((k) => S[k].landmark) : S.map((_, k) => k);
        do { from = U.rnd(0, LAST); to = U.pick(pool); } while (Math.abs(to - from) < 2);
      }
      const dir = to > from ? 1 : -1;
      const plats = platformsAt(from);
      const R = { t0, time: t0, from, to, dir, plats, phase: "perron", events: [], player: { x: 120, y: 56, at: null, path: null }, walkAfter: opts.walk || 0 };
      R.target = { stop: to };
      // a vehicle on every platform; yours comes after 2½–4 minutes
      R.vehs = plats.map((p) => {
        const mine = p.dir === dir;
        const arrive = t0 + (mine ? U.rnd(150, 230) : U.rnd(60, 320));
        return { plat: p, ...vehicleFor(p), arrive, depart: arrive + 45, mine };
      });
      R.task = level.task === "landmark" && S[to].landmark ? { kind: "landmark", lm: S[to].landmark } : { kind: "stop" };
      return R;
    }

    const vehHere = (R) => { const p = R.player; if (p.path || !p.at) return null; return R.vehs.find((v) => `p${v.plat.n}` === p.at && R.time >= v.arrive && R.time < v.depart); };
    function getOn(G) {
      const R = G.round; if (!R || !R.running || R.phase !== "perron") return;
      const v = vehHere(R); if (!v) return;
      R.phase = "board"; R.on = v;
      G.announce([piece("dezeMetroNaar"), stopP(v.to)]);
    }
    function getOff(G) {
      const R = G.round; if (!R || !R.running) return;
      if (R.phase === "board") { R.phase = "perron"; R.on = null; return; }
      if (R.phase !== "ride") return;
      if (R.ride.state !== "dwell") { G.toast("De deuren zijn dicht · The doors are closed."); return; }
      const si = R.ride.order[R.ride.k];
      const ok = si === R.to;
      G.finish({ ok, title: ok ? "Goed uitgestapt! · Right stop!" : "Verkeerde halte · Wrong stop",
        text: ok ? `Je bent bij ${S[si].nl} · You got off at ${S[si].en}.` : `Je stapte uit bij ${S[si].nl}. ${needText(R)}`,
        arrive: R.time + 60 * R.walkAfter, retry: R.time + 8 * 60 });
    }
    const needText = (R) => `Je moest uitstappen bij ${S[R.to].nl} · You needed to get off at ${S[R.to].en}.`;

    function startRide(G, R, level) {
      const order = [];
      for (let k = R.from; k >= 0 && k <= LAST; k += R.dir) order.push(k);
      R.ride = { order, k: 0, state: "moving", until: R.time + TRAVEL, said: {} };
      R.phase = "ride";
      // things you hear that are not about your stop
      const extras = U.shuffle(D.extras);
      for (let i = 0; i < level.distractors; i++) {
        const leg = U.rnd(0, Math.max(0, order.length - 2));
        R.events.push({ at: R.time + leg * (TRAVEL + DWELL) + U.rnd(35, 60), ann: () => [A.p(extras[i % extras.length], F)] });
      }
      drawRide(G, R);
      G.refreshGo();
      announceNext(G, R);
    }
    function announceNext(G, R) {
      const si = R.ride.order[R.ride.k + 1];
      if (si == null) return;
      const ps = [piece("volgendeHalte"), stopP(S[si].nl, S[si].en)];
      if (S[si].train) ps.push(piece("overstappenTrein"));
      G.announce(ps);
    }

    function tick(G, R, dg) {
      const level = G.level;
      if (R.phase === "perron" || R.phase === "board") {
        G.step(R.player, WALK * dg, WALK);
        for (const v of R.vehs) {
          if (R.on === v && !v.warned && R.time >= v.depart - 12) { v.warned = true; G.announce([piece("deurenSluiten")]); }
          if (R.time >= v.depart && !v.gone) {
            v.gone = true;
            if (R.on === v) {
              if (v.mine) return startRide(G, R, level);
              return G.finish({ ok: false, title: "Verkeerde richting · Wrong direction",
                text: `Deze ${VEH} (${v.line}) gaat naar ${v.to}. Je moest richting ${towards(R.dir)} gaan · You needed to go towards ${towards(R.dir)}.`,
                retry: R.time + 8 * 60 });
            }
            if (v.mine) return G.finish({ ok: false, title: `${VEH === "metro" ? "Metro" : "Tram"} gemist · Missed it`,
              text: `Je ${VEH} (${v.line} naar ${v.to}) vertrok van perron ${v.plat.n} · Your ${D.vehicle.en} left from platform ${v.plat.n}.`, retry: R.time + 8 * 60 });
          }
        }
        const here = vehHere(R);
        if (R.phase === "board") G.setAction({ label: "Uitstappen · Get off", icon: "directions_walk", onClick: () => getOff(G) });
        else G.setAction(here ? { label: `Instappen · Get on (${here.line} ${here.to})`, icon: meta.icon, onClick: () => getOn(G) } : { label: "Instappen · Get on", icon: meta.icon, disabled: true });
        return;
      }
      // riding
      const ride = R.ride;
      if (R.time >= ride.until) {
        if (ride.state === "moving") {
          ride.k++; ride.state = "dwell"; ride.until = R.time + DWELL;
          if (ride.k === ride.order.length - 1 && R.on.to === S[ride.order[ride.k]].nl) G.announce([piece("eindhalte")]);
        } else {
          if (ride.order[ride.k] === R.to) return G.finish({ ok: false, title: "Halte gemist · Missed your stop", text: needText(R), retry: R.time + 8 * 60 });
          if (ride.k === ride.order.length - 1) return G.finish({ ok: false, title: "Eindhalte · Last stop", text: needText(R), retry: R.time + 8 * 60 });
          ride.state = "moving"; ride.until = R.time + TRAVEL;
          announceNext(G, R);
        }
      }
      G.setAction({ label: "Uitstappen · Get off", icon: "directions_walk", onClick: () => getOff(G), disabled: ride.state !== "dwell" });
    }

    /* ---------------- rendering ---------------- */
    function render(G, R, level) {
      const goal = S[R.to];
      const lines = D.lines ? "20, 21 of 22" : D.line, linesEn = D.lines ? "20, 21 or 22" : D.line;
      if (R.task.kind === "landmark") G.setTicket({ label: "Waar ga je heen? · Where to?", icon: meta.icon, nl: `Je wilt naar ${R.task.lm.nl}.`, en: `You want to go to ${R.task.lm.en}. Which stop is that? Take ${D.vehicle.en} ${linesEn}.` });
      else G.setTicket({ label: `Jouw ${VEH} · Your ${D.vehicle.en}`, icon: meta.icon, nl: `Neem ${VEH} ${lines} naar ${goal.nl}.`, en: `Take ${D.vehicle.en} ${linesEn} to ${goal.en}. You are at ${S[R.from].en}.` });
      if (R.phase === "ride") return renderRide(G, R, level);
      // board: line map + departures
      const rows = R.vehs.slice().sort((a, b) => a.arrive - b.arrive).filter((v) => !v.gone).map((v) => {
        const m = Math.max(0, Math.ceil((v.arrive - R.time) / 60));
        return { cells: [{ t: v.line, badge: true }, { t: v.to, nl: true }, String(v.plat.n), { t: R.time >= v.arrive ? "nu" : `${m} min`, nl: true, hot: R.time >= v.arrive }] };
      });
      G.setBoard({ title: "Vertrek · Departures", head: ["Lijn", "Richting", "Perron", "Over"], rows,
        line: { name: `${VEH === "metro" ? "Metro" : "Tram"} ${D.lines ? "20 · 21 · 22" : D.line}`, stops: S.map((s, k) => ({ nl: s.nl, here: k === R.from, goal: level.id === 1 && k === R.to })) },
        note: level.id === 1 ? "Your stop is marked on the line. Which end is it closer to? That's your richting." : "Richting = the last stop in that direction." });
      gVeh.replaceChildren();
      R.vehs.forEach((v) => {
        if (R.time < v.arrive - 8 || R.time > v.depart + 10) return;
        const y = platY(v.plat.n - 1) - 50;
        const inT = Math.min(1, (R.time - (v.arrive - 8)) / 8), outT = R.time > v.depart ? (R.time - v.depart) / 10 : 0;
        const x = 200 + (1 - inT) * 700 - outT * 800;
        const g = U.svgEl("g", { class: `st-veh st-veh--${id}${R.on === v ? " is-on" : ""}`, transform: `translate(${x} ${y})` }, gVeh);
        U.svgEl("rect", { width: 720, height: 30, rx: 12, class: "st-veh__body" }, g);
        U.svgEl("rect", { x: 8, y: 4, width: 170, height: 22, rx: 5, class: "st-bus__sign" }, g);
        U.svgText(g, 16, 21, `${v.line}  ${v.to}`, "st-bus__text st-bus__text--sm");
      });
      if (R.phase === "board" && R.on) { R.player.x = 560; R.player.y = platY(R.on.plat.n - 1) - 35; }
      G.placePlayer(gPlayer, R.player);
    }
    function renderRide(G, R, level) {
      const ride = R.ride, xs = ride.xs;
      const k = ride.k, frac = ride.state === "moving" ? 1 - Math.max(0, ride.until - R.time) / TRAVEL : 0;
      const x = ride.state === "moving" && k + 1 < xs.length ? xs[k] + (xs[k + 1] - xs[k]) * frac : xs[k];
      gVeh.replaceChildren();
      const g = U.svgEl("g", { class: `st-veh st-veh--${id} is-on`, transform: `translate(${x - 60} 186)` }, gVeh);
      U.svgEl("rect", { width: 120, height: 48, rx: 16, class: "st-veh__body" }, g);
      U.svgEl("circle", { cx: 60, cy: 24, r: 11, class: "st-player__body" }, g);
      const next = ride.state === "moving" ? ride.order[k + 1] : ride.order[k];
      const scr = level.screen
        ? { big: S[next].nl, small: ride.state === "moving" ? "Volgende halte · Next stop" : "Deuren open · Doors open" }
        : { big: "— —", small: "Het scherm doet het niet · The screen is not working. Listen!" };
      G.setBoard({ title: `In de ${VEH} · In the ${D.vehicle.en}`, screen: scr, head: [], rows: [], note: ride.state === "dwell" ? "The doors are open: tap Uitstappen to get off here." : "" });
    }

    function goButtons(R) {
      if (!R || R.phase === "ride") return [];
      return [{ label: "Loop naar perron · Walk to platform", buttons: R.plats.map((p) => ({ key: `p${p.n}`, label: `${p.n} · ${p.label}`, aria: `Perron ${p.n}, ${p.label}` })) }];
    }
    function pathTo(R, key) {
      const k = Number(key.slice(1)) - 1, y = platY(k), p = R.player, pts = [];
      if (p.at && p.at !== key) pts.push([120, p.y]);
      else if (!p.at) pts.push([120, Math.max(p.y, 56)]);
      pts.push([120, y], [U.rnd(480, 640), y]);
      return pts;
    }

    const lmRows = S.filter((s) => s.landmark).map((s) => `<li><span lang="nl">${s.landmark.nl}</span> <span class="en">(${s.landmark.en})</span>: halte <b lang="nl">${s.nl}</b></li>`).join("");
    return {
      id, icon: meta.icon, chime: "metro", nl: meta.nl, en: meta.en, place: D.name,
      intro: meta.intro, levels: D.levels, gate: { 3: "station-3" },
      draw: (G) => G.round && drawStation(G, G.round), redrawEachRound: true,
      newRound, tick, render, goButtons, pathTo,
      help: `<h2 class="title-large"><span lang="nl">Woorden in de ${VEH}</span> <span class="en title-medium">· Words in the ${D.vehicle.en}</span></h2>
        <p class="body-large"><b lang="nl">volgende halte</b> = next stop · <b lang="nl">richting</b> = direction (the last stop) · <b lang="nl">perron</b> = platform ·
          <b lang="nl">instappen</b> = to get on · <b lang="nl">uitstappen</b> = to get off · <b lang="nl">de deuren sluiten</b> = the doors are closing ·
          <b lang="nl">eindhalte</b> = last stop · <b lang="nl">overstappen</b> = to change (trains) · <b lang="nl">uitchecken</b> = to check out.</p>
        <p class="body-large">${meta.line}: ${S.map((s) => `<span lang="nl">${s.nl}</span>`).join(" – ")}.</p>
        <p class="body-large"><b>Waar is dat? · Where is that?</b></p>
        <ul class="body-large st-lm">${lmRows}</ul>`,
    };
  }

  const L = OT.DATA.locations;
  OT.scenes.metro = makeScene("metro", L.metro, { icon: "subway", nl: "Metro", en: "Metro", line: "Metro 52 (Noord/Zuidlijn)",
    intro: "Amsterdam, metro 52. Pick the right direction, then listen for your stop and get off in time." });
  OT.scenes.tram = makeScene("tram", L.tram, { icon: "tram", nl: "Tram", en: "Tram", line: "Trams 20, 21 and 22 (Uithoflijn; on weekdays 20 and 21 continue to Nieuwegein-Zuid / IJsselstein-Zuid)",
    intro: "Utrecht, the tram to the Science Park (lines 20, 21 and 22). Pick the right direction, then listen for your stop and get off in time." });
})();
