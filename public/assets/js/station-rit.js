/* ==========================================================================
   Op tijd! · Rides: Amsterdam metro (52, 51, 53, 54), Utrecht tram (20, 21, 22),
   Groningen bus 3 and the IC5 train (the last two in journeys).
   1) On the platform/stop: pick the right side (richting) and the right vehicle — lines that share a
      platform split further on (51/53/54 in Amsterdam, 20/21 in Nieuwegein). On board you hear
      "Deze metro gaat naar …"; wrong one? Get off before "De deuren sluiten".
   2) The ride: listen for "Volgende halte: …" and tap "Uitstappen" at your stop.
      In the bus press STOP in time, or it drives past (other passengers sometimes press it too).
   Stop names and their order are real; drawings and timings are simplified.
   ========================================================================== */
(() => {
  "use strict";
  const OT = window.OpTijd;
  if (!OT) return;
  const { U, A } = OT;

  function makeScene(id, D, meta) {
    const F = D.folder, P = D.pieces, ST = D.stops, LINES = D.lines;
    const KIND = D.kind;                         // metro | tram | bus | trein
    const piece = (k, comma = false) => A.p(P[k], F, comma);
    const stopP = (name) => A.word(name, (ST[name] || {}).en || name, F);
    const VEH = D.vehicle.nl, VEH_EN = D.vehicle.en;
    const TRAVEL = KIND === "bus" ? 70 : 85, DWELL = KIND === "trein" ? 70 : 60, WALK = 7;
    const idx = (L, name) => L.stops.indexOf(name);
    const endOf = (L, dir) => L.ends[dir > 0 ? 1 : 0];
    // A line goes on past the end of our list when its real end station is further away.
    const goesOn = (L, k, dir) => (dir > 0 ? k < L.stops.length - 1 || L.ends[1] !== L.stops[L.stops.length - 1] : k > 0 || L.ends[0] !== L.stops[0]);
    const reaches = (L, from, to, dir) => { const a = idx(L, from), b = idx(L, to); return a >= 0 && b >= 0 && Math.sign(b - a) === dir; };
    const api = () => window.LeerNL || {};
    let gVeh, gPlayer;

    /* ---------------- platforms: one per track and direction ---------------- */
    function platformsAt(stop) {
      const groups = new Map();
      for (const L of LINES) {
        const k = idx(L, stop); if (k < 0) continue;
        for (const dir of [1, -1]) {
          if (!goesOn(L, k, dir)) continue;
          const key = `${L.track}|${dir}`;
          if (!groups.has(key)) groups.set(key, { dir, lines: [] });
          groups.get(key).lines.push(L);
        }
      }
      const named = (D.namedAt || []).includes(stop);              // a bus station: every stop (halte) has its letter
      const list = named ? [...groups.values()].sort((a, b) => (a.lines[0].track < b.lines[0].track ? -1 : 1)) : U.shuffle([...groups.values()]);
      return list.map((g, k) => {
        const ends = [...new Set(g.lines.map((L) => endOf(L, g.dir)))];
        const nrs = [...new Set(g.lines.map((L) => L.nr))];
        const real = (D.perrons || {})[stop];                       // real platform names where we know them (tram B1/B3/B4, H1/H2)
        const name = real ? real[String(g.dir)] : named ? g.lines[0].track : String(k + 1);
        return { ...g, n: k + 1, name, label: `${nrs.join(" · ")}  richting ${ends.join(" / ")}` };
      });
    }
    const Y0 = 150, GAP = 108;
    const platY = (k) => Y0 + k * GAP;

    function drawStation(G, R) {
      const map = G.map; map.replaceChildren();
      const h = Math.max(470, Y0 + R.plats.length * GAP + 40);
      map.setAttribute("viewBox", `0 0 1000 ${h}`);
      const named = (D.namedAt || []).includes(R.from);
      const title = KIND === "metro" ? "Metrostation" : named ? "Busstation" : "Halte";
      const where = named ? `${D.name} ${R.from}` : R.from;
      map.setAttribute("aria-label", `${title} ${where}`);
      U.svgEl("rect", { x: 8, y: 18, width: 984, height: 76, rx: 28, class: "st-hall" }, map);
      U.svgText(map, 500, 64, `${title} ${where}`, "st-hall__label", { "text-anchor": "middle" });
      U.svgEl("line", { x1: 120, y1: 94, x2: 120, y2: platY(R.plats.length - 1), class: "st-tunnel" }, map);
      R.plats.forEach((p, k) => {
        const y = platY(k);
        U.svgEl("rect", { x: 160, y: y - 52, width: 830, height: 34, rx: 10, class: "st-lane" }, map);
        if (KIND !== "bus") [-42, -28].forEach((d) => U.svgEl("line", { x1: 165, y1: y + d, x2: 985, y2: y + d, class: "st-rail" }, map));
        U.svgEl("rect", { x: 70, y: y - 14, width: 920, height: 40, rx: 16, class: "st-island" }, map);
        U.svgText(map, 90, y + 12, p.name.length > 3 ? p.name.split("/")[0] : p.name, "st-island__label");
        const sign = U.svgEl("g", { class: "st-psign" }, map);
        U.svgEl("rect", { x: 330, y: y - 10, width: Math.min(640, Math.max(260, 14 + p.label.length * 9.6)), height: 32, rx: 8 }, sign);
        U.svgText(sign, 342, y + 12, p.label, "st-psign__text");
        const r = U.svgEl("rect", { x: 60, y: y - 56, width: 935, height: 86, class: "st-hit", "data-spot": `p${k + 1}` }, map);
        r.addEventListener("click", () => (G.round && G.round.player.at === `p${k + 1}` && !G.round.player.path && vehHere(G.round) ? getOn(G) : G.walkTo(`p${k + 1}`)));
      });
      gVeh = U.svgEl("g", { class: "st-vehicles" }, map);
      gPlayer = G.drawPlayer(map);
    }

    function drawAboard(G, R) {
      const map = G.map; map.replaceChildren();
      map.setAttribute("viewBox", "0 0 1000 300");
      U.svgEl("rect", { x: 8, y: 18, width: 984, height: 60, rx: 24, class: "st-hall" }, map);
      U.svgText(map, 500, 56, `${meta.nl} ${R.on.line.nr} · richting ${R.on.to}`, "st-hall__label", { "text-anchor": "middle" });
      U.svgText(map, 500, 170, `Je zit in de ${VEH} in ${R.from}. Druk op Start.`, "st-zone__label", { "text-anchor": "middle" });
    }
    function drawRide(G, R) {
      const map = G.map; map.replaceChildren();
      map.setAttribute("viewBox", "0 0 1000 600");
      map.setAttribute("aria-label", `In de ${VEH} · In the ${VEH_EN}`);
      const order = R.ride.order;
      const shown = Math.min(order.length, R.ride.ti + 2);       // up to one stop after yours
      const x0 = 130, x1 = 930, step = (x1 - x0) / Math.max(1, shown - 1);
      R.ride.xs = order.map((_, k) => x0 + Math.min(k, shown - 1) * step);
      U.svgEl("rect", { x: 8, y: 18, width: 984, height: 60, rx: 24, class: "st-hall" }, map);
      U.svgText(map, 500, 56, `${meta.nl} ${R.on.line.nr} · richting ${R.on.to}`, "st-hall__label", { "text-anchor": "middle" });
      U.svgEl("line", { x1: x0, y1: 210, x2: x1, y2: 210, class: "st-line" }, map);
      const small = shown > 11;
      order.slice(0, shown).forEach((name, k) => {
        const x = R.ride.xs[k];
        U.svgEl("circle", { cx: x, cy: 210, r: small ? 9 : 12, class: `st-stop${k === 0 ? " is-from" : ""}` }, map);
        const t = U.svgText(map, x + 8, 250, name, `st-stop__label${small ? " st-stop__label--sm" : ""}`, { "text-anchor": "end", transform: `rotate(-55 ${x + 8} 250)` });
        t.setAttribute("lang", "nl");
      });
      gVeh = U.svgEl("g", { class: "st-vehicles" }, map);
    }

    /* ---------------- round ---------------- */
    function pickTrip(level) {
      const landmark = level.task === "landmark";
      for (let n = 0; n < 500; n++) {
        const L = U.pick(LINES);
        const a = U.rnd(0, L.stops.length - 1), b = U.rnd(0, L.stops.length - 1);
        if (Math.abs(a - b) < 2 || Math.abs(a - b) > 6) continue;
        if (landmark && !(ST[L.stops[b]] || {}).landmark) continue;
        return { from: L.stops[a], to: L.stops[b], dir: Math.sign(b - a) };
      }
      return null;
    }
    function newRound(G, level, opts = {}) {
      const t0 = opts.start != null ? opts.start : 60 * U.rnd(7 * 60, 20 * 60);
      let trip;
      if (opts.from) {
        const L = LINES.find((x) => idx(x, opts.from) >= 0 && idx(x, opts.to) >= 0);
        trip = { from: opts.from, to: opts.to, dir: Math.sign(idx(L, opts.to) - idx(L, opts.from)) };
      } else trip = pickTrip(level);
      const R = { t0, time: t0, ...trip, phase: "perron", events: [], player: { x: 120, y: 56, at: null, path: null }, walkAfter: opts.walk || 0 };
      R.target = { stop: trip.to };
      R.valid = (L, dir) => dir === R.dir && reaches(L, R.from, R.to, dir);
      R.task = level.task === "landmark" && (ST[trip.to] || {}).landmark ? { kind: "landmark", lm: ST[trip.to].landmark } : { kind: "stop" };
      if (opts.aboard) {                                    // journeys: you are already in the train
        const L = LINES.find((x) => x.nr === opts.line && R.valid(x, R.dir)) || LINES.find((x) => R.valid(x, R.dir));
        R.plats = []; R.vehs = [];
        R.on = { line: L, dir: R.dir, to: endOf(L, R.dir), mine: true };
        R.aboard = true;
        R.events.push({ at: t0 + 1, apply: () => startRide(G, R, level) });
        return R;
      }
      R.plats = platformsAt(trip.from);
      // vehicles come every few minutes; lines that share a platform take turns
      const gap = KIND === "bus" ? [7, 11] : [3, 6];
      R.vehs = [];
      R.plats.forEach((p) => {
        let t = t0 + U.rnd(60, 200);
        const list = [];
        for (let k = 0; k < 4; k++) {
          const L = U.pick(p.lines);
          list.push({ plat: p, line: L, dir: p.dir, to: endOf(L, p.dir), arrive: t, depart: t + 45 });
          t += 60 * U.rnd(gap[0], gap[1]);
        }
        const ok = (v) => R.valid(v.line, v.dir);
        if (p.lines.some((L) => R.valid(L, p.dir)) && !ok(list[0]) && !ok(list[1])) {
          const L = U.pick(p.lines.filter((x) => R.valid(x, p.dir)));
          Object.assign(list[1], { line: L, to: endOf(L, p.dir) });
        }
        list.forEach((v) => { v.mine = ok(v); });
        R.vehs.push(...list);
      });
      // you've missed it when the second vehicle that would have taken you has left
      const mineTimes = R.vehs.filter((v) => v.mine).map((v) => v.depart).sort((a, b) => a - b);
      R.lastChance = mineTimes[Math.min(1, mineTimes.length - 1)];
      return R;
    }

    const vehHere = (R) => { const p = R.player; if (p.path || !p.at) return null; return R.vehs.find((v) => `p${v.plat.n}` === p.at && R.time >= v.arrive && R.time < v.depart && !v.gone); };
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
      const name = R.ride.order[R.ride.k];
      const ok = name === R.to;
      G.finish({ ok, title: ok ? "Goed uitgestapt! · Right stop!" : "Verkeerde halte · Wrong stop",
        text: ok ? `Je bent bij ${name} · You got off at ${(ST[name] || {}).en || name}.` : `Je stapte uit bij ${name}. ${needText(R)}`,
        arrive: R.time + 60 * R.walkAfter, retry: R.time + 8 * 60 });
    }
    function pressStop(G) {
      const R = G.round; if (!R || !R.running || R.phase !== "ride") return;
      if (R.ride.state !== "moving" || R.ride.until - R.time < 8) return;
      if (!R.ride.req) { R.ride.req = "you"; if (api().sfx) api().sfx("tap"); }
    }
    const needText = (R) => `Je moest uitstappen bij ${R.to} · You needed to get off at ${(ST[R.to] || {}).en || R.to}.`;

    function startRide(G, R, level) {
      const L = R.on.line, a = idx(L, R.from), order = [];
      for (let k = a; k >= 0 && k < L.stops.length; k += R.on.dir) order.push(L.stops[k]);
      const segs = order.slice(1).map((_, k) => {
        const i = R.on.dir > 0 ? a + k : a - k - 1;
        return L.minutes ? L.minutes[i] * 60 : TRAVEL;
      });
      R.ride = { order, segs, ti: Math.max(0, order.indexOf(R.to)), k: 0, state: "moving", until: R.time + segs[0], req: null };
      R.phase = "ride";
      R.boost = Math.max(1, segs[0] / 90);
      planSegment(R);
      const extras = U.shuffle(D.extras || []);
      for (let i = 0; i < Math.min(level.distractors, extras.length); i++) {
        const leg = U.rnd(0, Math.max(0, Math.min(order.length - 2, R.ride.ti - 1)));
        const at = R.time + segs.slice(0, leg).reduce((s, x) => s + x + DWELL, 0) + Math.min(segs[leg] * 0.5, 40);
        R.events.push({ at, ann: () => [A.p(extras[i], F)] });
      }
      drawRide(G, R);
      G.refreshGo();
      announceNext(G, R);
    }
    // bus: will somebody else press STOP before the next stop?
    function planSegment(R) {
      if (KIND !== "bus") return;
      const next = R.ride.order[R.ride.k + 1];
      const p = next === R.to ? 0.2 : 0.4;
      R.ride.other = Math.random() < p ? R.time + R.ride.segs[R.ride.k] * U.rnd(30, 75) / 100 : null;
    }
    function announceNext(G, R) {
      const name = R.ride.order[R.ride.k + 1];
      if (name == null) return;
      const ps = [piece("volgendeHalte"), stopP(name)];
      if ((ST[name] || {}).train && KIND !== "trein" && P.overstappenTrein) ps.push(piece("overstappenTrein"));
      G.announce(ps);
    }
    function leaveStop(G, R) {
      const ride = R.ride;
      ride.state = "moving"; ride.until = R.time + ride.segs[ride.k]; ride.req = null;
      R.boost = Math.max(1, ride.segs[ride.k] / 90);
      planSegment(R);
      announceNext(G, R);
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
              const why = v.dir !== R.dir ? "Je moest de andere kant op · You needed the other direction."
                : `Lijn ${v.line.nr} komt niet bij ${R.to} · Line ${v.line.nr} doesn't go to ${R.to}.`;
              return G.finish({ ok: false, title: `Verkeerde ${VEH} · Wrong ${VEH_EN}`, text: `Deze ${VEH} (${v.line.nr}) gaat naar ${v.to}. ${why}`, retry: R.time + 8 * 60 });
            }
          }
        }
        if (R.phase === "perron" && R.time >= R.lastChance) {
          const v = R.vehs.find((x) => x.mine);
          return G.finish({ ok: false, title: `${meta.nl} gemist · Missed it`,
            text: `Je ${VEH} (${v.line.nr} naar ${v.to}) vertrok van perron ${v.plat.name} · Your ${VEH_EN} left from platform ${v.plat.name}.`, retry: R.time + 8 * 60 });
        }
        const here = vehHere(R);
        if (R.phase === "board") G.setAction({ label: "Uitstappen · Get off", icon: "directions_walk", onClick: () => getOff(G) });
        else G.setAction(here ? { label: `Instappen · Get on (${here.line.nr} ${here.to})`, icon: meta.icon, onClick: () => getOn(G) } : { label: "Instappen · Get on", icon: meta.icon, disabled: true });
        return;
      }
      if (R.phase !== "ride") return;
      const ride = R.ride;
      if (KIND === "bus" && ride.state === "moving" && ride.other && !ride.req && R.time >= ride.other) ride.req = "other";
      if (R.time >= ride.until) {
        if (ride.state === "moving") {
          ride.k++;
          const name = ride.order[ride.k], last = ride.k === ride.order.length - 1;
          if (KIND === "bus" && !ride.req && !last) {
            // nobody pressed STOP: the bus drives past
            if (name === R.to) return G.finish({ ok: false, title: "De bus reed door · The bus drove past", text: `Niemand drukte op STOP bij ${name}. ${needText(R)}`, retry: R.time + 10 * 60 });
            leaveStop(G, R);
          } else {
            ride.state = "dwell"; ride.until = R.time + DWELL; R.boost = 1;
            if (last && R.on.to === name) G.announce([piece("eindhalte")]);
          }
        } else {
          const name = ride.order[ride.k];
          if (name === R.to) return G.finish({ ok: false, title: "Halte gemist · Missed your stop", text: needText(R), retry: R.time + 8 * 60 });
          if (ride.k === ride.order.length - 1) return G.finish({ ok: false, title: "Eindhalte · Last stop", text: needText(R), retry: R.time + 8 * 60 });
          leaveStop(G, R);
        }
      }
      if (KIND === "bus" && ride.state === "moving") {
        G.setAction({ label: ride.req ? "STOP · aangevraagd" : "STOP", icon: "pan_tool", onClick: () => pressStop(G), disabled: !!ride.req || ride.until - R.time < 8 });
      } else G.setAction({ label: "Uitstappen · Get off", icon: "directions_walk", onClick: () => getOff(G), disabled: ride.state !== "dwell" });
    }

    /* ---------------- rendering ---------------- */
    function render(G, R, level) {
      const goal = R.to, goalEn = (ST[goal] || {}).en || goal;
      const valid = [...new Set(LINES.filter((L) => R.valid(L, R.dir)).map((L) => L.nr))];
      const nl = valid.length > 1 ? `${valid.slice(0, -1).join(", ")} of ${valid[valid.length - 1]}` : valid[0];
      const en = valid.join(" or ");
      const at = (ST[R.from] || {}).en || R.from;
      if (R.aboard) G.setTicket({ label: `Jouw ${VEH} · Your ${VEH_EN}`, icon: meta.icon, nl: `Je zit in de ${R.on.line.nr} naar ${R.on.to}. Stap uit in ${goal}.`,
        en: `You're on the ${R.on.line.nr} to ${(ST[R.on.to] || {}).en || R.on.to}. Get off at ${goalEn}.` });
      else if (R.task.kind === "landmark") G.setTicket({ label: "Waar ga je heen? · Where to?", icon: meta.icon, nl: `Je wilt naar ${R.task.lm.nl}.`, en: `You want to go to ${R.task.lm.en}. Which stop is that? You are at ${at}.` });
      else G.setTicket({ label: `Jouw ${VEH} · Your ${VEH_EN}`, icon: meta.icon, nl: `Neem ${VEH} ${nl} naar ${goal}.`, en: `Take ${VEH_EN} ${en} to ${goalEn}. You are at ${at}.` });
      if (R.phase === "ride") return renderRide(G, R, level);
      if (R.aboard) return;
      const rows = R.vehs.filter((v) => !v.gone && v.arrive - R.time < 15 * 60).sort((a, b) => a.arrive - b.arrive).slice(0, 8).map((v) => {
        const m = Math.max(0, Math.ceil((v.arrive - R.time) / 60));
        return { cells: [{ t: v.line.nr, badge: true }, { t: v.to, nl: true }, v.plat.name, { t: R.time >= v.arrive ? "nu" : `${m} min`, nl: true, hot: R.time >= v.arrive }] };
      });
      const L = LINES.find((x) => R.valid(x, R.dir)) || LINES[0];
      G.setBoard({ title: "Vertrek · Departures", head: ["Lijn", "Richting", "Perron", "Over"], rows,
        line: { name: `${meta.nl} ${L.nr} (${L.ends[0]} – ${L.ends[1]})`, stops: L.stops.map((s) => ({ nl: s, here: s === R.from, goal: level.id === 1 && s === R.to })) },
        note: level.id === 1 ? "Your stop is marked on the line. Check the direction (richting) — and the number, when lines share a platform." : "Richting = the last stop in that direction. Lines that share a platform can split further on." });
      gVeh.replaceChildren();
      R.vehs.forEach((v) => {
        if (R.time < v.arrive - 8 || R.time > v.depart + 10) return;
        const y = platY(v.plat.n - 1) - 50;
        const inT = Math.min(1, (R.time - (v.arrive - 8)) / 8), outT = R.time > v.depart ? (R.time - v.depart) / 10 : 0;
        const x = 200 + (1 - inT) * 700 - outT * 800;
        const g = U.svgEl("g", { class: `st-veh st-veh--${id}${R.on === v ? " is-on" : ""}`, transform: `translate(${x} ${y})` }, gVeh);
        U.svgEl("rect", { width: KIND === "bus" ? 260 : 720, height: 30, rx: 12, class: "st-veh__body" }, g);
        U.svgEl("rect", { x: 8, y: 4, width: 220, height: 22, rx: 5, class: "st-bus__sign" }, g);
        U.svgText(g, 16, 21, `${v.line.nr}  ${v.to}`, "st-bus__text st-bus__text--sm");
      });
      if (R.phase === "board" && R.on) { R.player.x = 560; R.player.y = platY(R.on.plat.n - 1) - 35; }
      G.placePlayer(gPlayer, R.player);
    }
    function renderRide(G, R, level) {
      const ride = R.ride, xs = ride.xs;
      const k = ride.k, frac = ride.state === "moving" ? 1 - Math.max(0, ride.until - R.time) / ride.segs[k] : 0;
      const x = ride.state === "moving" && k + 1 < xs.length ? xs[k] + (xs[k + 1] - xs[k]) * frac : xs[Math.min(k, xs.length - 1)];
      gVeh.replaceChildren();
      const g = U.svgEl("g", { class: `st-veh st-veh--${id} is-on`, transform: `translate(${x - 60} 186)` }, gVeh);
      U.svgEl("rect", { width: 120, height: 48, rx: 16, class: "st-veh__body" }, g);
      U.svgEl("circle", { cx: 60, cy: 24, r: 11, class: "st-player__body" }, g);
      const next = ride.state === "moving" ? ride.order[k + 1] : ride.order[k];
      const small = ride.state === "moving" ? (KIND === "trein" ? "Volgende station · Next station" : "Volgende halte · Next stop") : "Deuren open · Doors open";
      const scr = level.screen ? { big: next, small } : { big: "— —", small: "Het scherm doet het niet · The screen is not working. Listen!" };
      if (KIND === "bus") scr.lamp = ride.state === "moving" && ride.req ? "STOPT · Stopping" : "";
      G.setBoard({ title: `In de ${VEH} · In the ${VEH_EN}`, screen: scr, head: [], rows: [],
        note: ride.state === "dwell" ? "The doors are open: tap Uitstappen to get off here."
          : KIND === "bus" ? "Want to get off at the next stop? Press STOP — otherwise the bus drives past." : "" });
    }

    function goButtons(R) {
      if (!R || R.phase === "ride" || R.aboard) return [];
      return [{ label: "Loop naar perron · Walk to platform", buttons: R.plats.map((p) => ({ key: `p${p.n}`, label: `${p.name} · ${p.label}`, aria: `Perron ${p.name}, ${p.label}` })) }];
    }
    function pathTo(R, key) {
      const k = Number(key.slice(1)) - 1, y = platY(k), p = R.player, pts = [];
      if (p.at && p.at !== key) pts.push([120, p.y]);
      else if (!p.at) pts.push([120, Math.max(p.y, 56)]);
      pts.push([120, y], [U.rnd(480, 640), y]);
      return pts;
    }

    const lm = Object.entries(ST).filter(([, s]) => s.landmark).map(([n, s]) => `<li><span lang="nl">${s.landmark.nl}</span> <span class="en">(${s.landmark.en})</span>: halte <b lang="nl">${n}</b></li>`).join("");
    const linesHtml = LINES.map((L) => `<li><b>${meta.nl} ${L.nr}</b> (${L.ends[0]} – ${L.ends[1]}): ${L.stops.map((s) => `<span lang="nl">${s}</span>`).join(" – ")}</li>`).join("");
    return {
      id, icon: meta.icon, chime: KIND === "trein" ? "train" : "metro", nl: meta.nl, en: meta.en, place: D.name,
      intro: meta.intro, levels: D.levels, gate: { 3: "station-3" }, hidden: meta.hidden,
      draw: (G) => G.round && (G.round.aboard ? drawAboard(G, G.round) : drawStation(G, G.round)), newRound, tick, render, goButtons, pathTo,
      help: `<h2 class="title-large"><span lang="nl">Woorden in de ${VEH}</span> <span class="en title-medium">· Words in the ${VEH_EN}</span></h2>
        <p class="body-large"><b lang="nl">${KIND === "trein" ? "volgende station" : "volgende halte"}</b> = next ${KIND === "trein" ? "station" : "stop"} · <b lang="nl">richting</b> = direction (the last stop) · <b lang="nl">perron</b> = platform ·
          <b lang="nl">instappen</b> = to get on · <b lang="nl">uitstappen</b> = to get off · <b lang="nl">de deuren sluiten</b> = the doors are closing ·
          <b lang="nl">eindhalte</b> = last stop · <b lang="nl">overstappen</b> = to change · <b lang="nl">uitchecken</b> = to check out${KIND === "bus" ? ' · <b lang="nl">stopknop</b> = stop button' : ""}.</p>
        ${meta.note ? `<p class="body-large">${meta.note}</p>` : ""}
        <ul class="body-large st-lm">${linesHtml}</ul>
        ${lm ? `<p class="body-large"><b>Waar is dat? · Where is that?</b></p><ul class="body-large st-lm">${lm}</ul>` : ""}`,
    };
  }

  const L = OT.DATA.locations;
  OT.scenes.metro = makeScene("metro", L.metro, { icon: "subway", nl: "Metro", en: "Metro",
    note: "Metros 51, 53 and 54 leave Centraal Station from the same platform and split after Spaklerweg — read the number and the end station on the front. (Line 51 is shown as far as Zuid.)",
    intro: "Amsterdam metro. Pick the right platform and the right metro, then listen for your stop and get off in time." });
  OT.scenes.tram = makeScene("tram", L.tram, { icon: "tram", nl: "Tram", en: "Tram",
    note: "Trams 20, 21 and 22 share the line to P+R Science Park (on weekdays). Going south, 20 and 21 split at Nieuwegein City: 20 goes to Nieuwegein-Zuid, 21 to IJsselstein-Zuid (shown as far as Nieuwegein City).",
    intro: "Utrecht tram: Science Park, Centraal Station and Nieuwegein. Pick the right side and the right tram, then listen for your stop." });
  OT.scenes.busrit = makeScene("busrit", L.busrit, { icon: "directions_bus", nl: "Bus", en: "Bus", hidden: true,
    note: "Press <b>STOP</b> (de stopknop) after you hear your stop, or the bus drives past. Sometimes another passenger has pressed it already.",
    intro: "Groningen, bus 3. Stand on the right side of the street, then press STOP before your stop." });
  OT.scenes.treinrit = makeScene("treinrit", L.treinrit, { icon: "train", nl: "Trein", en: "Train", hidden: true,
    note: "Real NS line numbers and stop order (2027 timetable); the times between stations are estimates.",
    intro: "In the train. Listen for 'Volgende station' and get off at the right station." });
  if (L.bushdw) OT.scenes.bushdw = makeScene("bushdw", L.bushdw, { icon: "directions_bus", nl: "Bus", en: "Bus", hidden: true,
    note: "Bus 247, the Walibi Express, runs from Harderwijk bus station to Walibi Holland on days the park is open. The other stop letters are the real ones (9292); 247's letter and times are estimates. Careful: bus 147 goes via Biddinghuizen, but not past the park.",
    intro: "Harderwijk bus station. Find the right bus stop, get on the right bus and listen for your stop." });
  if (L.busdbs) OT.scenes.busdbs = makeScene("busdbs", L.busdbs, { icon: "directions_bus", nl: "Bus", en: "Bus", hidden: true,
    note: "Buses 531, 136 and 330 run from 's-Hertogenbosch Centraal Station to the Efteling (stops and times of 531 from 9292). Careful: 140 and 532 also say Tilburg CS, but they don't stop at the Efteling.",
    intro: "The bus station at 's-Hertogenbosch. Find the right bus stop, get on the right bus and press STOP in time." });
})();
