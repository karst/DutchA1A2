/* ==========================================================================
   Op tijd! · Reizen — random journeys. A scenario (amusement park, day out, job or gig, visiting a friend,
   holiday), a home stop on a line we have recordings for, a place and a direction (there, or back home)
   are picked at random. The route is planned over the real lines: the local network to a train station
   (tram in Utrecht, metro in Amsterdam, bus 3 in Groningen, buses in Harderwijk and 's-Hertogenbosch),
   the trains (NS line numbers and stop order of the 2027 timetable, at most one change) and back again.
   ========================================================================== */
(() => {
  "use strict";
  const OT = window.OpTijd;
  if (!OT || !OT.DATA.reizen) return;
  const { U } = OT;
  const LOC = OT.DATA.locations, RZ = OT.DATA.reizen;
  const RAIL = LOC.treinrit.lines;
  const NET = { tram: LOC.tram, metro: LOC.metro, busrit: LOC.busrit, bushdw: LOC.bushdw, busdbs: LOC.busdbs };
  const VEH = { tram: ["tram", "tram"], metro: ["metro", "metro"], busrit: ["bus", "bus"], bushdw: ["bus", "bus"], busdbs: ["bus", "bus"] };
  const KIND_NL = { tram: "tramhalte", metro: "metrostation", busrit: "bushalte" };
  const KIND_EN = { tram: "tram stop", metro: "metro station", busrit: "bus stop" };
  const sum = (a) => a.reduce((x, y) => x + y, 0);
  const t = (h, m = 0) => 60 * (60 * h + m);
  const at = (a, b) => 60 * U.rnd(a, b);           // a random moment between minute a and b of the day

  /* ---------------- planning ---------------- */
  // a ride on one local line from a to b (all lines that do it, the fastest time)
  function local(net, a, b) {
    if (a === b) return null;
    const ok = NET[net].lines.map((L) => {
      const i = L.stops.indexOf(a), j = L.stops.indexOf(b);
      if (i < 0 || j < 0) return null;
      const lo = Math.min(i, j), hi = Math.max(i, j);
      return { L, min: L.minutes ? sum(L.minutes.slice(lo, hi)) : 2 * (hi - lo) };
    }).filter(Boolean);
    if (!ok.length) return null;
    return { net, from: a, to: b, min: Math.min(...ok.map((o) => o.min)), lines: [...new Set(ok.map((o) => o.L.nr))].sort((a, b) => parseInt(a, 10) - parseInt(b, 10)) };
  }
  function rideMin(L, a, b) {
    const i = L.stops.indexOf(a), j = L.stops.indexOf(b);
    return i < 0 || j < 0 || i === j ? null : sum(L.minutes.slice(Math.min(i, j), Math.max(i, j)));
  }
  function direct(A, B) {
    const o = RAIL.map((L) => ({ L, m: rideMin(L, A, B) })).filter((x) => x.m != null);
    if (!o.length) return null;
    const best = Math.min(...o.map((x) => x.m));
    return { from: A, to: B, min: best, prefer: o.filter((x) => x.m <= best + 4).map((x) => x.L.nr), rail: o.map((x) => x.L.nr) };
  }
  const STATIONS = [...new Set(RAIL.flatMap((L) => L.stops))];
  function railPlan(A, B) {
    if (A === B) return { segs: [], min: 0 };
    const d = direct(A, B);
    let best = d ? { segs: [d], min: d.min } : null;
    for (const C of STATIONS) {
      if (C === A || C === B) continue;
      const a = direct(A, C), b = direct(C, B);
      if (!a || !b) continue;
      const m = a.min + 7 + b.min;
      if (!best || m < best.min) best = { segs: [a, b], min: m };
    }
    return best;
  }
  // where a stop meets the trains. `out`: from the stop to the station (true) or from the station to the stop (false)
  function sides(net, stop, walkEnd, out) {
    return RZ.hubs.filter((h) => h.net === net).map((h) => {
      const ride = h.stop === stop ? null : out ? local(net, stop, h.stop) : local(net, h.stop, stop);
      if (h.stop !== stop && !ride) return null;
      return { station: h.station, walk: h.walk, local: ride, endWalk: walkEnd, city: net };
    }).filter(Boolean);
  }
  function placeSides(p, out) {
    if (p.flight) return [{ station: "Schiphol Airport", walk: 0, flight: p.flight, landed: out }];
    if (p.net) return sides(p.net, p.stop, p.walk, out);
    if (p.bus) return out ? [] : [{ station: p.station, walk: 4, bus: p.bus, endWalk: p.walk }];
    return [{ station: p.station, walk: p.walk, endWalk: p.walk, local: null }];
  }
  // the best route from side options S to side options E (minutes in total)
  function plan(S, E, sameNet) {
    let best = null;
    if (sameNet) { const r = local(sameNet.net, sameNet.from, sameNet.to); if (r) best = { direct: r, min: r.min }; }
    for (const s of S) for (const e of E) {
      const rail = railPlan(s.station, e.station);
      if (!rail) continue;
      if (!rail.segs.length && !s.local && !e.local && !e.bus && !e.flight) continue;
      let m = (s.local ? s.local.min : 0) + (s.local || rail.segs.length ? s.walk : 0) + rail.min + (e.local || e.bus ? e.walk : 0) + (e.local ? e.local.min : 0);
      m += 5 * rail.segs.length;                                   // getting on a train takes time (buying, waiting)
      if (rail.segs.length && s.city && s.city === e.city) m += 15; // within one city you take the metro, not the train
      if (!best || m < best.min) best = { s, e, rail, min: m };
    }
    return best;
  }
  function legsOf(p) {
    if (p.direct) return [{ loc: p.direct.net, from: p.direct.from, to: p.direct.to, lines: p.direct.lines, walk: 0 }];
    const { s, e, rail } = p, legs = [];
    if (s.local) legs.push({ loc: s.local.net, from: s.local.from, to: s.local.to, lines: s.local.lines, walk: 0 });
    rail.segs.forEach((g, i) => {
      legs.push({ loc: "trein", station: g.from, dest: g.to, prefer: g.prefer, rail: g.rail, walk: i ? 0 : legs.length ? s.walk : 0, arriveOn: i > 0 });
      legs.push({ loc: "treinrit", from: g.from, to: g.to, line: g.prefer[0], walk: 0 });
    });
    if (e.local) legs.push({ loc: e.local.net, from: e.local.from, to: e.local.to, lines: e.local.lines, walk: legs.length ? (rail.segs.length ? e.walk : 2) : 0 });
    if (e.bus) legs.push({ loc: "bus", dest: e.bus, walk: e.walk });
    if (e.flight) legs.push({ loc: "schiphol", dest: e.flight, walk: 12 });
    return legs;
  }

  /* ---------------- texts ---------------- */
  const homeAt = (h) => ({
    nl: `Je woont in ${h.city}, bij ${h.net === "metro" ? "metrostation" : "de " + KIND_NL[h.net]} ${h.stop}.`,
    en: `You live in ${h.city}, near the ${h.stop} ${KIND_EN[h.net]}.`,
  });
  const vehLines = (leg) => `${VEH[leg.loc][0]} ${leg.lines.join(", ").replace(/, ([^,]*)$/, " of $1")}`;
  function legName(leg) {
    if (leg.loc === "trein") return leg.arriveOn ? `Overstappen: trein naar ${leg.dest}` : `Trein naar ${leg.dest}`;
    if (leg.loc === "treinrit") return `In de trein: uitstappen in ${leg.to}`;
    if (leg.loc === "schiphol") { const c = LOC.schiphol.destinations.find((x) => x.nl === leg.dest); return `Naar de gate · vlucht naar ${c ? c.nl : leg.dest}`; }
    if (leg.loc === "bus") return `Bus naar ${leg.dest}`;
    const v = vehLines(leg);
    return `${v[0].toUpperCase()}${v.slice(1)} naar ${leg.to}`;
  }
  const pickHome = (not) => {
    const groups = RZ.homes.filter((g) => !not || g.net !== not);
    const g = U.pick(groups.flatMap((x) => x.stops.map(() => x)));     // every stop equally likely
    return { net: g.net, city: g.city, stop: U.pick(g.stops) };
  };
  const flights = () => LOC.schiphol.destinations;
  const weighted = (list) => U.pick(list.flatMap((x) => Array(x.weight || 1).fill(x)));

  /* ---------------- one random journey ---------------- */
  function make(lv, want = {}) {
    for (let n = 0; n < 200; n++) {
      const sc = want.scenario ? RZ.scenarios.find((x) => x.id === want.scenario) : weighted(RZ.scenarios);
      const home = want.home || pickHome();
      const H = homeAt(home);
      let place, back = want.dir ? want.dir === "terug" : Math.random() < 0.4, story, title, start, tip = null, arrive;
      if (sc.id === "vakantie" || (sc.id === "vriend" && Math.random() < 0.4)) {
        const c = U.pick(flights());
        const name = U.pick(RZ.names);
        place = { flight: c.nl, nl: c.nl, en: c.en };
        if (sc.id === "vakantie") {
          title = back ? { nl: `Terug uit ${c.nl}`, en: `Back from ${c.en}` } : { nl: `Op vakantie naar ${c.nl}`, en: `On holiday to ${c.en}` };
          story = back ? { nl: `Je komt terug van vakantie in ${c.nl}. Je bent net geland op Schiphol. Nu ga je naar huis. ${H.nl}`, en: `You're back from a holiday in ${c.en}. You've just landed at Schiphol. Now you're going home. ${H.en}` }
            : { nl: `${H.nl} Vandaag ga je op vakantie naar ${c.nl}! Je vliegt vanaf Schiphol.`, en: `${H.en} Today you're going on holiday to ${c.en}! You fly from Schiphol.` };
        } else {
          title = back ? { nl: `Terug van ${name} uit ${c.nl}`, en: `Back from ${name} in ${c.en}` } : { nl: `Op bezoek bij ${name} in ${c.nl}`, en: `Visiting ${name} in ${c.en}` };
          story = back ? { nl: `Je was op bezoek bij ${name} in ${c.nl}. Je bent net geland op Schiphol. Nu ga je naar huis. ${H.nl}`, en: `You visited ${name} in ${c.en}. You've just landed at Schiphol. Now you're going home. ${H.en}` }
            : { nl: `${H.nl} Je gaat op bezoek bij ${name}, in ${c.nl}. Je vliegt vanaf Schiphol.`, en: `${H.en} You're visiting ${name} in ${c.en}. You fly from Schiphol.` };
        }
        start = back ? at(12 * 60, 20 * 60) : at(7 * 60, 14 * 60);
      } else if (sc.id === "vriend") {
        const f = pickHome(home.net), name = U.pick(RZ.names);
        place = { net: f.net, stop: f.stop, walk: 4, nl: name, en: name };
        const where = { nl: `${name} woont in ${f.city}, bij ${f.net === "metro" ? "metrostation" : "de " + KIND_NL[f.net]} ${f.stop}.`, en: `${name} lives in ${f.city}, near the ${f.stop} ${KIND_EN[f.net]}.` };
        title = back ? { nl: `Van ${name} naar huis`, en: `From ${name}'s place back home` } : { nl: `Op bezoek bij ${name}`, en: `Visiting ${name}` };
        story = back ? { nl: `Je bent op bezoek bij ${name} in ${f.city}, bij de halte ${f.stop}. Nu ga je weer naar huis. ${H.nl}`, en: `You're visiting ${name} in ${f.city}, near the ${f.stop} stop. Now you're going home again. ${H.en}` }
          : { nl: `${H.nl} Je gaat op bezoek bij ${name}. ${where.nl}`, en: `${H.en} You're visiting ${name}. ${where.en}` };
        start = back ? at(17 * 60, 21 * 60) : at(10 * 60, 15 * 60);
      } else {
        const pool = RZ.places.filter((p) => p.tag === sc.id && (!want.place || p.id === want.place));
        place = U.pick(pool);
        if (!place) continue;
        if (place.oneway) back = false;
        if (sc.id === "pretpark") {
          const [ch, cm] = place.close.split(":").map(Number);
          title = back ? { nl: `Van ${place.nl} naar huis`, en: `From ${place.en} back home` } : { nl: `Naar ${place.nl}`, en: `To ${place.en}` };
          story = back ? { nl: `Je bent in ${place.nl}. Het park gaat om ${place.close} dicht, dus je gaat naar huis. ${H.nl}`, en: `You're at ${place.en}. The park closes at ${place.close}, so you're going home. ${H.en}` }
            : { nl: `${H.nl} Vandaag ga je naar ${place.nl}!`, en: `${H.en} Today you're going to ${place.en}!` };
          start = back ? t(ch, cm) - at(5, 30) : at(8 * 60 + 30, 9 * 60 + 45);
        } else if (sc.id === "dagje") {
          title = back ? { nl: `Van ${place.nl} naar huis`, en: `From ${place.en} back home` } : { nl: `Een dagje naar ${place.nl}`, en: `A day out: ${place.en}` };
          story = back ? { nl: `Je hebt een leuke dag gehad bij ${place.nl}. Nu ga je naar huis. ${H.nl}`, en: `You've had a nice day at ${place.en}. Now you're going home. ${H.en}` }
            : { nl: `${H.nl} Je hebt een dag vrij en gaat naar ${place.nl}.`, en: `${H.en} You have a day off and you're going to ${place.en}.` };
          start = back ? at(16 * 60, 18 * 60) : at(9 * 60 + 30, 11 * 60 + 30);
        } else {
          title = back ? { nl: `Van ${place.nl} naar huis`, en: `From ${place.en} back home` } : { nl: `Werk: ${place.nl}`, en: `Work: ${place.en}` };
          story = back ? { nl: `Je werk bij ${place.nl} is klaar. Je gaat naar huis. ${H.nl}`, en: `Your work at ${place.en} is done. You're going home. ${H.en}` }
            : { nl: `${H.nl} ${place.job.nl}`, en: `${H.en} ${place.job.en}` };
          start = place.evening ? (back ? at(22 * 60 + 45, 23 * 60 + 10) : at(17 * 60, 18 * 60 + 30)) : back ? at(17 * 60, 18 * 60 + 15) : at(7 * 60 + 30, 8 * 60 + 45);
        }
        if (!back && place.tip) tip = place.tip;
      }
      // plan: from home to the place, or back
      const homeS = sides(home.net, home.stop, 0, !back);
      const placeS = placeSides(place, back);
      const same = place.net === home.net ? (back ? { net: home.net, from: place.stop, to: home.stop } : { net: home.net, from: home.stop, to: place.stop }) : null;
      const p = back ? plan(placeS, homeS, same) : plan(homeS, placeS, same);
      const maxMin = { werk: 130, dagje: 150 }[sc.id] || 240;
      if (!p || p.min > maxMin) continue;
      const legs = legsOf(p);
      if (legs.length < 2 && !want.any) continue;
      if (sc.id === "vriend" && !place.flight && !tip) {
        const last = legs[legs.length - 1], train = legs.find((l) => l.loc === "trein");
        if (train && last.lines) tip = { nl: `${place.nl} zegt: "Neem de trein naar ${legs.filter((l) => l.loc === "trein").pop().dest}. Daar neem je de ${vehLines(last)} naar ${last.to}."`,
          en: `${place.nl} says: "Take the train to ${legs.filter((l) => l.loc === "trein").pop().dest}. From there, take ${vehLines(last)} to ${last.to}."` };
      }
      const endWalk = back ? (p.direct ? 3 : 3) : p.direct ? place.walk || 3 : p.e.endWalk || place.walk || 3;
      arrive = back ? { nl: "Thuis!", en: "Home!" } : place.flight ? null : { nl: `Aangekomen bij ${place.nl}!`, en: `You've arrived at ${place.en}!` };
      return { id: `${sc.id}-${back ? "terug" : "heen"}`, scenario: sc, back, home, place, nl: title.nl, en: title.en, icon: sc.icon,
        story, tip, legs, endWalk, start, arrive, min: p.min };
    }
    return null;
  }

  OT.journey = { make, legName };
})();
