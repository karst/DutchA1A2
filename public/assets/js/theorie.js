/* ==========================================================================
   Theorie · CBR car theory (B) practice. CONCEPT — rules checked against RVV 1990,
   to be reviewed. Every question is generated at random:
   - Voorrang: random junctions (equal roads, priority road, unpaved road, exit,
     tram, zebra, priority vehicle). Routes are computed as geometry to find who
     crosses whom; the rules are applied in legal order; only situations with
     exactly one correct order are kept.
   - Rule questions with random values (speeds, distances, alcohol, overtaking,
     lines, signs …).
   Nothing is saved.
   ========================================================================== */
(() => {
  "use strict";
  const root = document.querySelector(".theorie");
  if (!root) return;
  const DATA = JSON.parse(root.dataset.theorie);
  const api = window.LeerNL || { sfx: () => {}, toast: () => {} };
  const $ = (s, el = root) => el.querySelector(s);
  const make = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const pick = (a) => a[Math.floor(Math.random() * a.length)];
  const shuffle = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const ICON = (n, cls = "icon") => `<svg class="${cls}" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${n}"/></svg>`;
  let lang = "nl";
  // Compare with another place (Tennessee, Ontario, UK, Ireland, NSW, New Zealand) — off by default
  let cmp = "";
  const CMP = () => (cmp && DATA.compare && DATA.compare[cmp]) || null;
  const T = (o) => (o == null ? "" : typeof o === "string" ? o : o[lang]);
  const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
  const nlNum = (x) => String(x).replace(".", ",");

  /* ======================= traffic signs (own drawings) ======================= */
  const SIGN = {
    voorrangsweg: `<rect x="18" y="18" width="64" height="64" transform="rotate(45 50 50)" fill="#fff" stroke="#222" stroke-width="2"/><rect x="30" y="30" width="40" height="40" transform="rotate(45 50 50)" fill="#f2c200"/>`,
    eindeVoorrangsweg: `<rect x="18" y="18" width="64" height="64" transform="rotate(45 50 50)" fill="#fff" stroke="#222" stroke-width="2"/><rect x="30" y="30" width="40" height="40" transform="rotate(45 50 50)" fill="#f2c200"/><line x1="24" y1="76" x2="76" y2="24" stroke="#222" stroke-width="9"/>`,
    voorrangskruispunt: `<path d="M50 8 L94 86 H6 Z" fill="#fff" stroke="#d0021b" stroke-width="9" stroke-linejoin="round"/><rect x="45" y="34" width="10" height="44" fill="#222"/><rect x="30" y="52" width="40" height="5" fill="#222"/>`,
    voorrangVerlenen: `<path d="M6 14 H94 L50 92 Z" fill="#fff" stroke="#d0021b" stroke-width="9" stroke-linejoin="round"/>`,
    stop: `<path d="M31 6 H69 L94 31 V69 L69 94 H31 L6 69 V31 Z" fill="#d0021b" stroke="#fff" stroke-width="3"/><text x="50" y="59" text-anchor="middle" font-size="25" font-weight="800" fill="#fff" font-family="Arial, sans-serif">STOP</text>`,
    gesloten: `<circle cx="50" cy="50" r="42" fill="#fff" stroke="#d0021b" stroke-width="11"/>`,
    eenrichting: `<circle cx="50" cy="50" r="45" fill="#d0021b"/><rect x="18" y="42" width="64" height="16" fill="#fff"/>`,
    parkeerverbod: `<circle cx="50" cy="50" r="42" fill="#1f5fb8" stroke="#d0021b" stroke-width="10"/><line x1="22" y1="22" x2="78" y2="78" stroke="#d0021b" stroke-width="10"/>`,
    stilstaanverbod: `<circle cx="50" cy="50" r="42" fill="#1f5fb8" stroke="#d0021b" stroke-width="10"/><line x1="22" y1="22" x2="78" y2="78" stroke="#d0021b" stroke-width="10"/><line x1="78" y1="22" x2="22" y2="78" stroke="#d0021b" stroke-width="10"/>`,
    snelheid30: `<circle cx="50" cy="50" r="42" fill="#fff" stroke="#d0021b" stroke-width="10"/><text x="50" y="62" text-anchor="middle" font-size="34" font-weight="800" fill="#222" font-family="Arial, sans-serif">30</text>`,
    fietspad: `<circle cx="50" cy="50" r="45" fill="#1f5fb8"/><g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><circle cx="30" cy="62" r="12"/><circle cx="70" cy="62" r="12"/><path d="M30 62 L44 40 H62 L70 62 M44 40 L52 62 L62 40 M40 34 H50"/></g>`,
    oversteekplaats: `<rect x="5" y="5" width="90" height="90" rx="8" fill="#1f5fb8"/><path d="M50 14 L88 84 H12 Z" fill="#fff"/><g fill="#222"><rect x="24" y="74" width="8" height="6"/><rect x="38" y="74" width="8" height="6"/><rect x="52" y="74" width="8" height="6"/><rect x="66" y="74" width="8" height="6"/><circle cx="52" cy="36" r="5"/></g><path d="M52 42 L48 58 L42 70 M48 58 L56 70 M50 48 L58 54 M50 48 L42 52" stroke="#222" stroke-width="4" fill="none" stroke-linecap="round"/>`,
  };
  const signSvg = (id, size = 72) => `<svg class="th-sign" viewBox="0 0 100 100" width="${size}" height="${size}" role="img" aria-label="${T(DATA.signs[id])}">${SIGN[id]}</svg>`;

  /* ======================= priority engine ======================= */
  // Arms clockwise: 0 = N, 1 = E, 2 = S, 3 = W. "Jij" always comes from S (bottom of the picture).
  const R = 34, W_ = 12, EDGE = 150;
  const exitArm = (a, dir) => (dir === "right" ? (a + 3) % 4 : dir === "left" ? (a + 1) % 4 : (a + 2) % 4);
  const isRightOf = (a, b) => b === (a + 3) % 4;     // is arm b to the right of a driver coming from arm a?
  const opposite = (a, b) => (a + 2) % 4 === b;
  const IN = [[-W_, -R], [R, -W_], [W_, R], [-R, W_]];     // entry point per arm (right-hand lane, at the junction edge)
  const OUT = [[W_, -R], [R, W_], [-W_, R], [-R, -W_]];    // exit point per arm
  function route(a, dir) {
    const p0 = IN[a], p2 = OUT[exitArm(a, dir)];
    const ctrl = a % 2 === 0 ? [p0[0], p2[1]] : [p2[0], p0[1]];
    if (dir === "straight") return [p0, p2];
    const pts = [];
    for (let i = 0; i <= 14; i++) { const t = i / 14, u = 1 - t; pts.push([u * u * p0[0] + 2 * u * t * ctrl[0] + t * t * p2[0], u * u * p0[1] + 2 * u * t * ctrl[1] + t * t * p2[1]]); }
    return pts;
  }
  function segX(p, q, r, s) {
    const d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0]);
    if (Math.abs(d) < 1e-9) return false;
    const t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d;
    const u = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d;
    return t > 0.02 && t < 0.98 && u > 0.02 && u < 0.98;
  }
  function conflict(A, B) {
    if (A.kind === "ped" && B.kind === "ped") return false;
    if (A.kind === "ped" || B.kind === "ped") {
      const P = A.kind === "ped" ? A : B, V = A.kind === "ped" ? B : A;
      return V.arm === P.arm || exitArm(V.arm, V.dir) === P.arm;
    }
    if (exitArm(A.arm, A.dir) === exitArm(B.arm, B.dir)) return true;         // both want the same road
    const ra = route(A.arm, A.dir), rb = route(B.arm, B.dir);
    for (let i = 0; i < ra.length - 1; i++) for (let j = 0; j < rb.length - 1; j++) if (segX(ra[i], ra[i + 1], rb[j], rb[j + 1])) return true;
    return false;
  }
  // Does A have to give way to B? Returns { yes, why } with the rule that decides (signs before rules).
  function yieldRule(sc, A, B) {
    if (B.kind === "nood" && A.kind !== "nood") return { yes: true, why: "nood" };
    if (A.kind === "nood") return { yes: false, why: "nood" };
    if (B.kind === "ped") return { yes: true, why: "ped" };
    if (A.kind === "ped") return { yes: false, why: "ped" };
    const ra = sc.rank[A.arm], rb = sc.rank[B.arm];
    if (ra !== rb) return { yes: ra < rb, why: ra < rb ? sc.lowWhy[A.arm] : sc.lowWhy[B.arm] };
    if (B.kind === "tram" && A.kind !== "tram") return { yes: true, why: "tram" };
    if (A.kind === "tram" && B.kind !== "tram") return { yes: false, why: "tram" };
    if (opposite(A.arm, B.arm)) {
      if (A.dir === "left" && B.dir !== "left") return { yes: true, why: "left" };
      if (B.dir === "left" && A.dir !== "left") return { yes: false, why: "left" };
      return { yes: null, why: "none" };
    }
    return { yes: isRightOf(A.arm, B.arm), why: "right" };
  }

  const TYPES = {
    jij: { nl: "jij", en: "you", the: { nl: "jij", en: "you" }, obj: { nl: "jou", en: "you" } },
    fiets: { nl: "fietser", en: "cyclist", the: { nl: "de fietser", en: "the cyclist" } },
    brom: { nl: "bromfietser", en: "moped rider", the: { nl: "de bromfietser", en: "the moped rider" } },
    vracht: { nl: "vrachtauto", en: "lorry", the: { nl: "de vrachtauto", en: "the lorry" } },
    bestel: { nl: "bestelauto", en: "van", the: { nl: "de bestelauto", en: "the van" } },
    auto: { nl: "rode auto", en: "red car", the: { nl: "de rode auto", en: "the red car" } },
    tram: { nl: "tram", en: "tram", the: { nl: "de tram", en: "the tram" } },
    ped: { nl: "voetganger", en: "pedestrian", the: { nl: "de voetganger", en: "the pedestrian" } },
    nood: { nl: "ambulance", en: "ambulance", the: { nl: "de ambulance", en: "the ambulance" } },
  };
  const DIRS = { left: { nl: "linksaf", en: "turns left" }, right: { nl: "rechtsaf", en: "turns right" }, straight: { nl: "rechtdoor", en: "goes straight on" } };
  const SIDE_NL = ["bovenkant", "rechterkant", "onderkant", "linkerkant"], ARM_EN = ["top", "right", "bottom", "left"];

  function newScenario() {
    for (let attempt = 0; attempt < 400; attempt++) {
      const layout = pick(["equal", "equal", "priority", "priority", "unpaved", "exit"]);
      const sc = { layout, rank: [1, 1, 1, 1], lowWhy: ["", "", "", ""], unpaved: -1, exit: -1, axis: null, sign: null, rails: null, zebra: -1 };
      if (layout === "priority") {
        sc.axis = pick(["NS", "EW"]); sc.sign = pick(["haai", "haai", "stop"]);
        sc.rank = sc.axis === "NS" ? [2, 0, 2, 0] : [0, 2, 0, 2];
        sc.rank.forEach((r, i) => { if (r === 0) sc.lowWhy[i] = sc.sign === "stop" ? "stop" : "haai"; });
      } else if (layout === "unpaved") {
        sc.unpaved = pick([0, 1, 2, 3]); sc.rank[sc.unpaved] = 0.5; sc.lowWhy[sc.unpaved] = "unpaved";
      } else if (layout === "exit") {
        sc.exit = pick([0, 1, 3, 2]); sc.rank[sc.exit] = -1; sc.lowWhy[sc.exit] = "exit";
      }
      // road users: jij from S + 1–3 others, each on its own arm
      const arms = shuffle([0, 1, 3]).slice(0, pick([1, 2, 2, 3]));
      const typePool = shuffle(["fiets", "brom", "vracht", "bestel", "auto"]);
      const users = [{ id: "jij", kind: "car", type: "jij", arm: 2, dir: pick(["left", "right", "straight", "straight"]) }];
      if (sc.exit === 2) users[0].dir = pick(["left", "right"]);
      const canTram = layout === "equal" && Math.random() < 0.3;
      let tramArm = -1;
      arms.forEach((a, i) => {
        let type = typePool[i], kind = "car", dir = pick(["left", "right", "straight"]);
        if (a === sc.exit) dir = pick(["left", "right"]);
        if (canTram && tramArm < 0 && a !== 2) { type = "tram"; kind = "tram"; dir = "straight"; tramArm = a; }
        users.push({ id: type, kind, type, arm: a, dir });
      });
      if (tramArm >= 0) sc.rails = tramArm % 2 === 0 ? "NS" : "EW";
      if (sc.rails === "NS") continue;                      // jij is never on the rails (S arm)
      if (Math.random() < 0.15) { const n = users.find((u) => u.id !== "jij" && u.kind === "car"); if (n) { n.kind = "nood"; n.type = "nood"; n.id = "nood"; } }
      if (layout !== "exit" && Math.random() < 0.25) {
        const z = pick([0, 1, 3].filter((a) => !(sc.rails && (sc.rails === "EW" ? a % 2 === 1 : a % 2 === 0))));
        if (z != null) { sc.zebra = z; users.push({ id: "ped", kind: "ped", type: "ped", arm: z, dir: "straight" }); }
      }
      // no two opposite left-turners (they pass in front of each other, no priority question)
      const lefts = users.filter((u) => u.kind !== "ped" && u.dir === "left");
      if (lefts.some((a) => lefts.some((b) => a !== b && opposite(a.arm, b.arm)))) continue;
      // conflicts + rules → "goes before" edges
      const edges = []; let bad = false;
      for (const A of users) for (const B of users) {
        if (A === B || !conflict(A, B)) continue;
        const r = yieldRule(sc, A, B);
        if (r.yes === null) { bad = true; break; }
        if (r.yes) edges.push({ first: B, then: A, why: r.why });
      }
      if (bad) continue;
      // everyone must be involved, and there must be exactly one order
      if (users.some((u) => !edges.some((e) => e.first === u || e.then === u))) continue;
      const order = [], left = new Set(users);
      let unique = true;
      while (left.size) {
        const free = [...left].filter((u) => !edges.some((e) => e.then === u && left.has(e.first)));
        if (free.length !== 1) { unique = false; break; }
        order.push(free[0]); left.delete(free[0]);
      }
      if (!unique) continue;
      sc.users = users; sc.edges = edges; sc.order = order;
      return sc;
    }
    return null;
  }

  // Why does A wait for B? (Dutch + English, "jij" grammar handled)
  function reason(e) {
    const A = e.then, B = e.first;
    const a = TYPES[A.type].the, b = TYPES[B.type].the;
    const aObj = TYPES[A.type].obj || a, bObj = TYPES[B.type].obj || b;   // "jou", not "jij", as object   // "voor jou", not "voor jij"
    const isJ = A.type === "jij";
    const An = cap(a.nl), Ae = cap(a.en);
    const txt = {
      nood: { nl: `${cap(b.nl)} gaat voor iedereen: een voorrangsvoertuig met blauw zwaailicht en sirene laat je altijd voorgaan.`, en: `${cap(b.en)} goes before everyone: always let a priority vehicle with blue light and siren go first.` },
      ped: { nl: `${An} laat ${b.nl} op het zebrapad voorgaan.`, en: `${Ae} ${isJ ? "let" : "lets"} ${b.en} on the zebra crossing go first.` },
      haai: { nl: `${An} staat voor haaientanden en een voorrangsbord: ${isJ ? "jij verleent" : "die verleent"} voorrang aan het verkeer op de voorrangsweg, dus ook aan ${bObj.nl}.`, en: `${Ae} ${isJ ? "have" : "has"} shark's teeth and a give-way sign: give way to traffic on the priority road, including ${b.en}.` },
      stop: { nl: `${An} staat bij een stopbord: stoppen en voorrang verlenen aan het verkeer op de kruisende weg, dus ook aan ${bObj.nl}.`, en: `${Ae} ${isJ ? "are" : "is"} at a stop sign: stop and give way to traffic on the crossing road, including ${b.en}.` },
      unpaved: { nl: `${An} komt van een onverharde weg en verleent voorrang aan ${bObj.nl} op de verharde weg.`, en: `${Ae} ${isJ ? "come" : "comes"} from an unpaved road and ${isJ ? "give" : "gives"} way to ${b.en} on the paved road.` },
      exit: { nl: `${An} komt uit een uitrit — dat is een bijzondere manoeuvre — en laat al het andere verkeer voorgaan, ook ${bObj.nl}.`, en: `${Ae} ${isJ ? "are" : "is"} coming out of an exit (a special manoeuvre) and ${isJ ? "let" : "lets"} all other traffic go first, including ${b.en}.` },
      tram: { nl: `Iedereen verleent voorrang aan de tram, dus ook ${a.nl}.`, en: `Everyone gives way to the tram, ${isJ ? "you" : a.en} included.` },
      left: { nl: `${An} slaat linksaf en laat tegemoetkomend verkeer — ${bObj.nl} — voorgaan.`, en: `${Ae} ${isJ ? "are turning" : "is turning"} left and ${isJ ? "let" : "lets"} oncoming traffic — ${b.en} — go first.` },
      right: { nl: `${cap(b.nl)} komt van rechts voor ${aObj.nl} en de wegen zijn gelijkwaardig: rechts gaat voor.`, en: `${cap(b.en)} ${b.en === "you" ? "come" : "comes"} from ${isJ ? "your right" : "the right of " + aObj.en} and the roads are equal: right goes first.` },
    };
    return txt[e.why];
  }

  /* ---------- drawing a junction ---------- */
  const ROUTE_COL = { jij: "var(--md-sys-color-primary)", fiets: "#2e7d32", brom: "#7b1fa2", vracht: "#6d4c41", bestel: "#37637a", auto: "#c62828", tram: "#a37b00", nood: "#1e63ff" };
  function vehicleSvg(u) {
    const col = { jij: "var(--md-sys-color-primary)", fiets: "#2e7d32", brom: "#7b1fa2", vracht: "#6d4c41", bestel: "#37637a", auto: "#c62828", tram: "#f2c200", nood: "#fff" }[u.type];
    if (u.type === "fiets" || u.type === "brom") return `<rect x="-5" y="-15" width="10" height="30" rx="5" fill="${col}"/><circle cx="0" cy="-2" r="6" fill="${col}" stroke="#fff" stroke-width="2"/>`;
    if (u.type === "tram") return `<rect x="-11" y="-40" width="22" height="80" rx="8" fill="${col}" stroke="#333" stroke-width="2"/><rect x="-8" y="-36" width="16" height="10" rx="3" fill="#333" opacity=".5"/>`;
    if (u.type === "vracht") return `<rect x="-11" y="-26" width="22" height="52" rx="4" fill="${col}"/><rect x="-10" y="-26" width="20" height="12" rx="3" fill="#8d6e63"/>`;
    if (u.type === "nood") return `<rect x="-11" y="-22" width="22" height="44" rx="5" fill="#fff" stroke="#c62828" stroke-width="3"/><rect x="-9" y="-6" width="18" height="5" fill="#c62828"/><circle cx="-5" cy="-16" r="3.5" fill="#1e63ff"/><circle cx="5" cy="-16" r="3.5" fill="#1e63ff"/>`;
    return `<rect x="-10" y="-19" width="20" height="38" rx="6" fill="${col}"/><rect x="-7" y="-12" width="14" height="8" rx="2" fill="#fff" opacity=".55"/>`;
  }
  function junctionSvg(sc, showLabels = true) {
    const g = [];
    const roadCol = "var(--th-road)", gravel = "var(--th-gravel)";
    g.push(`<rect x="-150" y="-150" width="300" height="300" fill="var(--th-grass)"/>`);
    // arms
    const armRect = (a) => [[-R, -EDGE, 2 * R, EDGE - R], [R, -R, EDGE - R, 2 * R], [-R, R, 2 * R, EDGE - R], [-EDGE, -R, EDGE - R, 2 * R]][a];
    for (let a = 0; a < 4; a++) {
      const [x, y, w, h] = armRect(a);
      const fill = a === sc.unpaved ? gravel : roadCol;
      if (a === sc.exit) {
        g.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${roadCol}"/>`);
        // pavement running across the exit = it's an exit, not a junction
        const pv = [[-R, -R - 14, 2 * R, 14], [R, -R, 14, 2 * R], [-R, R, 2 * R, 14], [-R - 14, -R, 14, 2 * R]][a];
        g.push(`<rect x="${pv[0]}" y="${pv[1]}" width="${pv[2]}" height="${pv[3]}" fill="var(--th-pavement)"/>`);
      } else g.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}"/>`);
      if (a === sc.unpaved) for (let i = 0; i < 26; i++) {
        const px = x + Math.random() * w, py = y + Math.random() * h;
        g.push(`<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="1.6" fill="#7a6a4f" opacity=".6"/>`);
      }
    }
    g.push(`<rect x="${-R}" y="${-R}" width="${2 * R}" height="${2 * R}" fill="${roadCol}"/>`);
    // centre lines
    for (let a = 0; a < 4; a++) {
      if (a === sc.unpaved || a === sc.exit) continue;
      const [x1, y1, x2, y2] = [[0, -EDGE, 0, -R - 4], [R + 4, 0, EDGE, 0], [0, R + 4, 0, EDGE], [-EDGE, 0, -R - 4, 0]][a];
      g.push(`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#fff" stroke-width="2" stroke-dasharray="9 9" opacity=".8"/>`);
    }
    // tram rails
    if (sc.rails) {
      const r = sc.rails === "EW";
      for (const d of [-W_ - 4, -W_ + 4, W_ - 4, W_ + 4]) g.push(r ? `<line x1="-150" y1="${d}" x2="150" y2="${d}" stroke="#555" stroke-width="2"/>` : `<line x1="${d}" y1="-150" x2="${d}" y2="150" stroke="#555" stroke-width="2"/>`);
    }
    // zebra
    if (sc.zebra >= 0) {
      const z = sc.zebra;
      for (let i = -R + 4; i < R; i += 10) {
        const r = z === 0 ? [i, -R - 30, 6, 22] : z === 2 ? [i, R + 8, 6, 22] : z === 1 ? [R + 8, i, 22, 6] : [-R - 30, i, 22, 6];
        g.push(`<rect x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}" fill="#fff"/>`);
      }
    }
    // shark's teeth + signs on the low arms
    if (sc.layout === "priority") {
      for (let a = 0; a < 4; a++) {
        if (sc.rank[a] !== 0) continue;
        const pts = [];
        for (let i = 0; i < 4; i++) {
          const o = 4 + i * 7;
          pts.push(a === 1 ? `M${R + 2} ${-o + 3} l8 -3 l-8 -3` : a === 3 ? `M${-R - 2} ${o - 3} l-8 3 l8 3` : a === 0 ? `M${-o + 3} ${-R - 2} l-3 -8 l-3 8` : `M${o - 3} ${R + 2} l3 8 l3 -8`);
        }
        g.push(`<path d="${pts.join(" ")}" fill="#fff"/>`);
        const sp = [[-R - 26, -R - 46], [R + 26, -R - 26], [R + 26, R + 46], [-R - 46, R + 26]][a];
        g.push(`<g transform="translate(${sp[0] - 13} ${sp[1] - 13}) scale(.26)">${sc.sign === "stop" ? SIGN.stop : SIGN.voorrangVerlenen}</g>`);
      }
      for (let a = 0; a < 4; a++) if (sc.rank[a] === 2) {
        const sp = [[-R - 26, -R - 46], [R + 46, -R - 26], [R + 26, R + 46], [-R - 46, R + 26]][a];
        g.push(`<g transform="translate(${sp[0] - 13} ${sp[1] - 13}) scale(.26)">${SIGN.voorrangskruispunt}</g>`);
      }
    }
    // routes: one colour per road user (same as the vehicle), white casing, smooth curve, own arrowhead
    const OUTDIR = [[0, -1], [1, 0], [0, 1], [-1, 0]];
    const routes = [];
    for (const u of sc.users) {
      if (u.kind === "ped") continue;
      const ea = exitArm(u.arm, u.dir), p0 = IN[u.arm], p2 = OUT[ea], o = OUTDIR[ea];
      const end = [p2[0] + o[0] * 34, p2[1] + o[1] * 34];
      const tip = [end[0] + o[0] * 12, end[1] + o[1] * 12];
      const ctrl = u.arm % 2 === 0 ? [p0[0], p2[1]] : [p2[0], p0[1]];
      const f = (p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`;
      const d = u.dir === "straight" ? `M${f(p0)} L${f(end)}` : `M${f(p0)} Q${f(ctrl)} ${f(p2)} L${f(end)}`;
      const n = [-o[1], o[0]];
      const head = `M${f(tip)} L${f([end[0] + n[0] * 7, end[1] + n[1] * 7])} L${f([end[0] - n[0] * 7, end[1] - n[1] * 7])} Z`;
      routes.push({ d, head, col: ROUTE_COL[u.type] });
    }
    routes.forEach((r) => g.push(`<path d="${r.d}" class="th-route-casing"/><path d="${r.head}" class="th-head-casing"/>`));
    routes.forEach((r) => g.push(`<path d="${r.d}" class="th-route" stroke="${r.col}"/><path d="${r.head}" fill="${r.col}" class="th-route-head"/>`));
    for (const u of sc.users) {
      if (u.kind === "ped") {
        const z = u.arm, p = z === 0 ? [-R - 8, -R - 19] : z === 2 ? [R + 8, R + 19] : z === 1 ? [R + 19, -R - 8] : [-R - 19, R + 8];
        g.push(`<g transform="translate(${p[0]} ${p[1]})"><circle r="7" fill="#ff8f00" stroke="#fff" stroke-width="2"/><circle cy="-2" r="3" fill="#fff"/></g>`);
        if (showLabels) g.push(`<text x="${p[0]}" y="${p[1] - 12}" text-anchor="middle" class="th-label">${TYPES.ped[lang]}</text>`);
        continue;
      }
      const p = IN[u.arm], back = u.type === "tram" ? 50 : 30;
      const pos = [p[0] + [0, 1, 0, -1][u.arm] * back, p[1] + [-1, 0, 1, 0][u.arm] * back];
      const rot = [180, 270, 0, 90][u.arm];
      g.push(`<g transform="translate(${pos[0]} ${pos[1]}) rotate(${rot})">${vehicleSvg(u)}</g>`);
      if (showLabels) {
        const lx = pos[0] + [1, 0, -1, 0][u.arm] * (u.arm % 2 ? 0 : 0) + [-26, 0, 28, 0][u.arm], ly = pos[1] + [0, 28, 0, -28][u.arm];
        g.push(`<text x="${lx}" y="${ly}" text-anchor="middle" class="th-label${u.type === "jij" ? " is-you" : ""}">${u.type === "jij" ? (lang === "nl" ? "JIJ" : "YOU") : TYPES[u.type][lang]}</text>`);
      }
    }
    return `<svg class="th-junction" viewBox="-150 -150 300 300" role="img" aria-label="${lang === "nl" ? "Kruispunt" : "Junction"}">${g.join("")}</svg>`;
  }
  function describe(sc) {
    const layoutTxt = {
      equal: { nl: "Een kruispunt van gelijkwaardige wegen.", en: "A junction of equal roads." },
      priority: { nl: `Een voorrangskruispunt: de weg ${sc.axis === "NS" ? "van onder naar boven" : "van links naar rechts"} is de voorrangsweg; de zijwegen hebben ${sc.sign === "stop" ? "een stopbord" : "haaientanden en een voorrangsbord"}.`,
        en: `A priority junction: the road ${sc.axis === "NS" ? "from bottom to top" : "from left to right"} is the priority road; the side roads have ${sc.sign === "stop" ? "a stop sign" : "shark's teeth and a give-way sign"}.` },
      unpaved: { nl: `De weg aan de ${SIDE_NL[sc.unpaved]} is onverhard (zand/grind).`, en: `The road at the ${ARM_EN[sc.unpaved]} is unpaved (sand/gravel).` },
      exit: { nl: sc.exit === 2 ? "Jij komt uit een uitrit (het trottoir loopt door)." : `Aan de ${SIDE_NL[sc.exit]} is een uitrit (het trottoir loopt door).`,
        en: sc.exit === 2 ? "You are coming out of an exit (the pavement runs across)." : `On the ${ARM_EN[sc.exit]} side is an exit (the pavement runs across).` },
    }[sc.layout];
    const who = sc.users.filter((u) => u.kind !== "ped").map((u) => {
      const t = TYPES[u.type];
      return lang === "nl" ? `${u.type === "jij" ? "Jij gaat" : cap(t.the.nl) + " gaat"} ${DIRS[u.dir].nl}` : `${u.type === "jij" ? "You" : cap(t.the.en)} ${u.type === "jij" ? DIRS[u.dir].en.replace("turns", "turn").replace("goes", "go") : DIRS[u.dir].en}`;
    });
    const extra = [];
    if (sc.users.some((u) => u.kind === "ped")) extra.push(lang === "nl" ? "Een voetganger wil oversteken op het zebrapad." : "A pedestrian wants to cross at the zebra.");
    if (sc.users.some((u) => u.kind === "nood")) extra.push(lang === "nl" ? "De ambulance rijdt met blauw zwaailicht en sirene." : "The ambulance has its blue light and siren on.");
    return `${T(layoutTxt)} ${who.join(". ")}. ${extra.join(" ")}`.trim();
  }

  /* ---------- priority questions ---------- */
  function priorityQuestion(kindWanted) {
    const sc = newScenario();
    const nameOf = (u) => (u.type === "jij" ? (lang === "nl" ? "jij" : "you") : TYPES[u.type][lang]);
    const explain = () => {
      const lines = sc.order.flatMap((u) => sc.edges.filter((e) => e.then === u).map((e) => T(reason(e))));
      return [...new Set(lines)];
    };
    const options = sc.users;
    let kind = kindWanted || pick(["order", "order", "first", "yesno"]);
    const jijEdges = sc.edges.filter((e) => e.then.type === "jij" || e.first.type === "jij");
    if (kind === "yesno" && !jijEdges.length) kind = "order";
    if (kind === "yesno") {
      const e = pick(jijEdges);
      const other = e.then.type === "jij" ? e.first : e.then;
      const ans = e.then.type === "jij";
      return {
        topic: "voorrang", kind: "yesno", sc,
        q: () => (lang === "nl" ? `Moet jij voorrang verlenen aan ${TYPES[other.type].the.nl}?` : `Do you have to give way to ${TYPES[other.type].the.en}?`),
        answer: ans,
        explain: () => [T(reason(e))],
        visual: () => junctionSvg(sc), context: () => describe(sc),
      };
    }
    if (kind === "first") {
      return {
        topic: "voorrang", kind: "choice", sc,
        q: () => (lang === "nl" ? "Wie mag als eerste rijden (of lopen)?" : "Who may go first?"),
        options: () => shuffle(options).map((u) => ({ id: u.id, label: cap(nameOf(u)) })), answer: sc.order[0].id,
        explain: explain, visual: () => junctionSvg(sc), context: () => describe(sc),
      };
    }
    return {
      topic: "voorrang", kind: "order", sc,
      q: () => (lang === "nl" ? "In welke volgorde mogen ze gaan? Tik ze in de goede volgorde aan." : "In which order may they go? Tap them in the right order."),
      items: () => shuffle(options).map((u) => ({ id: u.id, label: cap(nameOf(u)) })), answer: sc.order.map((u) => u.id),
      explain: explain, visual: () => junctionSvg(sc), context: () => describe(sc),
    };
  }

  /* ======================= rule questions (random values) ======================= */
  const LOC = [
    { id: "kom", nl: "binnen de bebouwde kom", en: "in a built-up area", max: 50 },
    { id: "buiten", nl: "buiten de bebouwde kom (geen autoweg of autosnelweg)", en: "outside built-up areas (not an autoweg or motorway)", max: 80 },
    { id: "autoweg", nl: "op een autoweg", en: "on an 'autoweg' (expressway)", max: 100 },
    { id: "snelweg", nl: "op een autosnelweg", en: "on a motorway", max: 130 },
    { id: "erf", nl: "op een erf", en: "in a residential zone (erf)", max: 15 },
  ];
  const VEH = [
    { nl: "een personenauto", en: "a car", max: 999 },
    { nl: "een personenauto met aanhangwagen", en: "a car with a trailer", max: 90 },
    { nl: "een vrachtauto", en: "a lorry", max: 80 },
  ];
  const RULES = [
    function speed() {
      const l = pick(LOC), v = pick(VEH), ans = Math.min(l.max, v.max);
      const why = v.max < l.max
        ? { nl: `${cap(v.nl)} mag nergens harder dan ${v.max} km/u; ${l.nl} is de grens ${l.max} km/u. De laagste grens telt: ${ans} km/u.`, en: `${cap(v.en)} may never go faster than ${v.max} km/h; ${l.en} the limit is ${l.max} km/h. The lower limit counts: ${ans} km/h.` }
        : { nl: `${cap(l.nl)} is de maximumsnelheid ${l.max} km/u${l.id === "snelweg" ? " (als er geen borden staan; overdag geldt vaak 100 km/u via borden)" : ""}.`, en: `${cap(l.en)} the speed limit is ${l.max} km/h${l.id === "snelweg" ? " (if there are no signs; during the day signs often set 100 km/h)" : ""}.` };
      return { topic: "weg", kind: "fill", unit: "km/u",
        q: () => (lang === "nl" ? `Je rijdt met ${v.nl} ${l.nl}. Er staan geen borden. Hoe hard mag je maximaal?` : `You drive ${v.en} ${l.en}. There are no signs. What is your maximum speed?`),
        answer: ans, explain: () => [T(why)] };
    },
    function parkJunction() {
      const d = pick([2, 3, 4, 6, 8, 10]), ok = d > 5;
      return { topic: "bijzonder", kind: "yesno",
        q: () => (lang === "nl" ? `Je wilt je auto parkeren ${d} meter van een kruispunt. Er staan geen borden of strepen. Mag dat?` : `You want to park ${d} metres from a junction. No signs or lines. Is that allowed?`),
        answer: ok, explain: () => [lang === "nl" ? "Parkeren binnen 5 meter van een kruispunt is verboden." : "Parking within 5 metres of a junction is forbidden."] };
    },
    function stopCrossing() {
      const d = pick([2, 3, 4, 7, 9]);
      const why = pick(["uitstappen", "uitstappen", "voetganger", "file"]);
      const ok = why === "uitstappen" ? d > 5 : true;
      const Q = {
        uitstappen: { nl: `Je stopt ${d} meter vóór een zebrapad om iemand te laten uitstappen. Er steekt niemand over. Mag dat?`, en: `You stop ${d} metres before a zebra crossing to let someone out. Nobody is crossing. Is that allowed?` },
        voetganger: { nl: `Er steekt een voetganger over op het zebrapad. Je stopt ${d} meter ervóór en wacht. Mag dat?`, en: `A pedestrian is crossing at the zebra crossing. You stop ${d} metres before it and wait. Is that allowed?` },
        file: { nl: `Je staat in een file en moet stoppen, ${d} meter vóór een zebrapad. Mag dat?`, en: `You're in a traffic jam and have to stop, ${d} metres before a zebra crossing. Is that allowed?` },
      }[why];
      const W = {
        uitstappen: { nl: `Iemand laten uitstappen is stilstaan, en stilstaan is verboden op een oversteekplaats en binnen 5 meter ervóór. ${d} meter is ${ok ? "verder dan" : "binnen"} die 5 meter.`, en: `Letting someone out counts as 'stilstaan' (stopping), which is forbidden on a crossing and within 5 metres before it. ${d} metres is ${ok ? "beyond" : "within"} those 5 metres.` },
        voetganger: { nl: "Stoppen omdat het verkeer dat vraagt is geen 'stilstaan'. Een overstekende voetganger op het zebrapad moet je zelfs voor laten gaan.", en: "Stopping because traffic requires it is not 'stilstaan'. You even have to let a pedestrian on the zebra crossing go first." },
        file: { nl: "Stoppen omdat het verkeer dat vraagt (file, rood licht) is geen 'stilstaan' en mag dus. Blokkeer het zebrapad zelf niet: stop ervóór.", en: "Stopping because traffic requires it (a jam, a red light) is not 'stilstaan', so it's allowed. Don't block the zebra crossing itself: stop before it." },
      }[why];
      return { topic: "bijzonder", kind: "yesno", q: () => T(Q), answer: ok, explain: () => [T(W)] };
    },
    function busStop() {
      const d = pick([6, 8, 10, 15, 20]), ok = d > 12;
      return { topic: "bijzonder", kind: "yesno",
        q: () => (lang === "nl" ? `Je wilt parkeren ${d} meter van een bushaltebord. Er is geen markering. Mag dat?` : `You want to park ${d} metres from a bus stop sign. There's no marking. Is that allowed?`),
        answer: ok, explain: () => [lang === "nl" ? "Zonder markering mag je binnen 12 meter van het bushaltebord niet stilstaan, dus ook niet parkeren. Alleen kort in- of uitstappen mag." : "Without markings you may not stop within 12 metres of the bus stop sign, so you can't park there either. Only briefly letting people in or out is allowed."] };
    },
    function alcohol() {
      const y = pick([1, 2, 3, 4, 6, 7, 9]), p = pick([0.1, 0.3, 0.4, 0.6]);
      const limit = y < 5 ? 0.2 : 0.5, ok = p <= limit;
      return { topic: "wet", kind: "yesno",
        q: () => (lang === "nl" ? `Je hebt je eerste rijbewijs ${y} jaar geleden gehaald (toen je 20 was). Je hebt ${nlNum(p)} promille alcohol in je bloed. Mag je autorijden?` : `You got your first licence ${y} years ago (at 20). You have ${p} per mille alcohol in your blood. May you drive?`),
        answer: ok, explain: () => [lang === "nl" ? `${y < 5 ? "Je bent nog beginnend bestuurder (5 jaar): de grens is 0,2 promille." : "Je bent geen beginnend bestuurder meer: de grens is 0,5 promille."} ${nlNum(p)} is ${ok ? "niet meer dan" : "meer dan"} die grens.` : `${y < 5 ? "You're still a novice driver (5 years): the limit is 0.2." : "You're no longer a novice driver: the limit is 0.5."} ${p} is ${ok ? "not above" : "above"} that limit.`] };
    },
    function overtakeRight() {
      const S = pick([
        { nl: "een auto die links is voorgesorteerd om linksaf te slaan", en: "a car that has moved to the left to turn left", ok: true },
        { nl: "een tram", en: "a tram", ok: true },
        { nl: "auto's in een file op de linkerrijstrook", en: "cars in a traffic jam in the left lane", ok: true },
        { nl: "een auto die op de linkerrijstrook rijdt (geen file)", en: "a car driving in the left lane (no jam)", ok: false },
        { nl: "een vrachtauto die rechtdoor rijdt", en: "a lorry going straight on", ok: false },
        { nl: "een bromfietser op de rijbaan", en: "a moped rider on the carriageway", ok: false },
      ]);
      return { topic: "weg", kind: "yesno",
        q: () => (lang === "nl" ? `Je rijdt in een auto. Mag je ${S.nl} rechts inhalen?` : `You're driving a car. May you overtake ${S.en} on the right?`),
        answer: S.ok, explain: () => [lang === "nl" ? "Je haalt links in. Rechts inhalen mag alleen: een links voorgesorteerde bestuurder, een tram, en in een file." : "You overtake on the left. On the right only: a driver who has moved left to turn left, a tram, and in a traffic jam."] };
    },
    function lines() {
      const S = pick([
        { nl: "een gele onderbroken streep", en: "a broken yellow line", park: false, stop: true },
        { nl: "een gele doorgetrokken streep", en: "a solid yellow line", park: false, stop: false },
      ]);
      const askPark = Math.random() < 0.5;
      const ok = askPark ? S.park : S.stop;
      return { topic: "tekens", kind: "yesno",
        q: () => (lang === "nl" ? `Langs de stoeprand staat ${S.nl}. Mag je hier ${askPark ? "parkeren" : "even stilstaan om iemand te laten uitstappen"}?` : `There's ${S.en} along the kerb. May you ${askPark ? "park" : "stop briefly to let someone out"} here?`),
        answer: ok, explain: () => [lang === "nl" ? "Gele onderbroken streep: parkeren verboden (stilstaan mag). Gele doorgetrokken streep: stilstaan verboden (en dus ook parkeren). Stoppen voor het verkeer, zoals in een file, telt niet als stilstaan." : "Broken yellow line: no parking (stopping is allowed). Solid yellow line: no stopping (so no parking either). Stopping for traffic, as in a jam, doesn't count as 'stilstaan'."] };
    },
    function authority() {
      const L = [
        { nl: "de aanwijzing van een verkeersregelaar", en: "the instruction of a traffic controller" },
        { nl: "een verkeerslicht", en: "a traffic light" },
        { nl: "een verkeersbord of haaientanden", en: "a traffic sign or shark's teeth" },
        { nl: "de regel 'rechts gaat voor'", en: "the rule 'right goes first'" },
      ];
      const [i, j] = shuffle([0, 1, 2, 3]).slice(0, 2);
      const a = L[i], b = L[j], win = i < j ? a : b;
      return { topic: "voorrang", kind: "choice",
        q: () => (lang === "nl" ? `Ze zeggen iets anders. Wat gaat voor: ${a.nl} of ${b.nl}?` : `They say different things. Which comes first: ${a.en} or ${b.en}?`),
        options: () => [{ id: "a", label: cap(T(a)) }, { id: "b", label: cap(T(b)) }], answer: win === a ? "a" : "b",
        explain: () => [lang === "nl" ? "Volgorde: verkeersregelaar > verkeerslichten > verkeerstekens > verkeersregels." : "Order: traffic controller > traffic lights > traffic signs > traffic rules."] };
    },
    function sign() {
      const ids = Object.keys(SIGN);
      const id = pick(ids);
      const opts = shuffle([id, ...shuffle(ids.filter((x) => x !== id)).slice(0, 3)]);
      return { topic: "tekens", kind: "choice", visual: () => `<div class="th-sign-big">${signSvg(id, 140)}</div>`,
        q: () => (lang === "nl" ? "Wat betekent dit bord?" : "What does this sign mean?"),
        options: () => opts.map((x) => ({ id: x, label: T(DATA.signs[x]) })), answer: id,
        explain: () => [T(DATA.signs[id])] };
    },
    function numbers() {
      const F = pick([
        { nl: "Hoe diep moet het profiel van je banden minimaal zijn?", en: "What is the minimum tread depth of your tyres?", a: 1.6, unit: "mm", why: { nl: "Minstens 1,6 mm profiel.", en: "At least 1.6 mm tread." } },
        { nl: "Hoeveel passagiers mag je met rijbewijs B maximaal meenemen (naast jezelf)?", en: "How many passengers may you take at most with licence B (besides yourself)?", a: 8, unit: "", why: { nl: "Maximaal 8 zitplaatsen naast de bestuurder.", en: "At most 8 seats besides the driver." } },
        { nl: "Tot welke toegestane maximummassa mag je rijden met rijbewijs B?", en: "Up to what maximum authorised mass may you drive with licence B?", a: 3500, unit: "kg", why: { nl: "Tot en met 3500 kg.", en: "Up to 3,500 kg." } },
        { nl: "Hoe groot mag de afstand tussen twee voertuigen bij slepen maximaal zijn?", en: "What is the maximum gap between two vehicles when towing?", a: 5, unit: "m", why: { nl: "Bij slepen maximaal 5 meter tussen de voertuigen.", en: "Towing: at most 5 metres between the vehicles." } },
        { nl: "Onder welk zicht (in meters) mag je het mistachterlicht gebruiken?", en: "Below what visibility (in metres) may you use the rear fog light?", a: 50, unit: "m", why: { nl: "Alleen bij zicht minder dan 50 meter door mist of sneeuwval.", en: "Only when visibility is under 50 metres because of fog or snowfall." } },
        { nl: "Hoe hard mag je maximaal op een erf?", en: "What is the speed limit in a residential zone (erf)?", a: 15, unit: "km/u", why: { nl: "Op een erf maximaal 15 km/u.", en: "In an erf at most 15 km/h." } },
      ]);
      return { topic: "wet", kind: "fill", unit: F.unit, q: () => T(F), answer: F.a, explain: () => [T(F.why)] };
    },
  ];
  RULES.forEach((f, i) => { RULES[i] = () => Object.assign(f(), { rule: f.name }); });
  const ruleQuestion = () => pick(RULES)();

  /* ======================= question UI ======================= */
  function renderQuestion(box, Q, { exam = false, onAnswer } = {}) {
    box.replaceChildren();
    const card = make("div", "th-q card");
    if (Q.visual) { const v = make("div", "th-q__visual"); v.innerHTML = Q.visual(); card.append(v); }
    const body = make("div", "th-q__body");
    if (Q.context) body.append(make("p", "th-q__context body-medium", Q.context()));
    const q = make("p", "th-q__text title-medium", Q.q()); q.lang = lang;
    body.append(q);
    const ans = make("div", "th-q__answer");
    let given = Q.given ?? null;
    const done = (val) => {
      Q.given = val;
      if (exam) { onAnswer && onAnswer(val); return; }
      const ok = isRight(Q, val);
      api.sfx(ok ? "correct" : "wrong");
      showFeedback(body, Q, ok);
      onAnswer && onAnswer(val, ok);
    };
    if (Q.kind === "yesno" || Q.kind === "choice") {
      const opts = Q.kind === "yesno" ? [{ id: true, label: lang === "nl" ? "Ja" : "Yes" }, { id: false, label: lang === "nl" ? "Nee" : "No" }] : (Q._opts ||= Q.options());
      const row = make("div", "options th-options");
      opts.forEach((o) => {
        const b = make("button", "option state-layer", o.label); b.type = "button";
        if (exam && given === o.id) b.classList.add("is-selected");
        b.addEventListener("click", () => {
          if (!exam && Q.locked) return;
          if (exam) row.querySelectorAll(".option").forEach((x) => x.classList.toggle("is-selected", x === b));
          else { Q.locked = true; row.querySelectorAll(".option").forEach((x) => (x.disabled = true));
            const right = Q.kind === "yesno" ? Q.answer : Q.answer;
            row.querySelectorAll(".option").forEach((x, i) => { if (opts[i].id === right) x.classList.add("is-correct"); else if (x === b) x.classList.add("is-wrong"); }); }
          done(o.id);
        });
        row.append(b);
      });
      ans.append(row);
    } else if (Q.kind === "fill") {
      const row = make("div", "conj-row");
      const inp = make("input", "text-field conj-input"); inp.type = "text"; inp.inputMode = "decimal"; inp.autocomplete = "off";
      inp.setAttribute("aria-label", lang === "nl" ? "Antwoord" : "Answer");
      if (given != null) inp.value = given;
      const unit = make("span", "th-unit label-large", Q.unit || "");
      const go = make("button", "btn btn--tonal btn--sm state-layer"); go.type = "button"; go.innerHTML = `${ICON("check")} ${exam ? (lang === "nl" ? "Bewaar" : "Save") : "Check"}`;
      const submit = () => { if (!exam && Q.locked) return; if (!inp.value.trim()) return; if (!exam) { Q.locked = true; inp.disabled = true; go.hidden = true; } done(inp.value.trim()); };
      go.addEventListener("click", submit); inp.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); submit(); } });
      if (exam) inp.addEventListener("change", () => done(inp.value.trim()));
      row.append(inp, unit, go); ans.append(row);
    } else if (Q.kind === "order") {
      const items = (Q._items ||= Q.items());
      const rowA = make("div", "order-answer"), pool = make("div", "order-pool");
      const go = make("button", "btn btn--tonal btn--sm state-layer"); go.type = "button"; go.innerHTML = `${ICON("check")} ${exam ? (lang === "nl" ? "Bewaar volgorde" : "Save order") : "Check"}`;
      const pre = Array.isArray(given) ? given : [];
      const tileFor = (it) => { const t = make("button", "tile-word state-layer", it.label); t.type = "button"; t.dataset.id = it.id;
        t.addEventListener("click", () => { if (!exam && Q.locked) return; (t.parentElement === pool ? rowA : pool).append(t); go.disabled = pool.children.length > 0; numberTiles(); });
        return t; };
      const numberTiles = () => [...rowA.children].forEach((t, i) => t.setAttribute("data-n", i + 1));
      pre.forEach((id) => { const it = items.find((x) => x.id === id); if (it) rowA.append(tileFor(it)); });
      items.filter((it) => !pre.includes(it.id)).forEach((it) => pool.append(tileFor(it)));
      go.disabled = pool.children.length > 0; numberTiles();
      go.addEventListener("click", () => { if (!exam && Q.locked) return; const val = [...rowA.children].map((t) => t.dataset.id); if (!exam) { Q.locked = true; go.hidden = true; pool.hidden = true; } done(val); });
      ans.append(rowA, pool, make("div", "order-actions")); ans.lastChild.append(go);
    }
    body.append(ans);
    card.append(body); box.append(card);
  }
  function isRight(Q, val) {
    if (Q.kind === "fill") return Number(String(val).replace(",", ".").replace(/[^\d.]/g, "")) === Number(Q.answer);
    if (Q.kind === "order") return Array.isArray(val) && val.join() === Q.answer.join();
    return val === Q.answer;
  }
  function answerText(Q) {
    if (Q.kind === "yesno") return Q.answer ? (lang === "nl" ? "Ja" : "Yes") : (lang === "nl" ? "Nee" : "No");
    if (Q.kind === "fill") return `${lang === "nl" ? nlNum(Q.answer) : Q.answer} ${Q.unit || ""}`.trim();
    if (Q.kind === "order") return Q.answer.map((id) => (Q._items || Q.items()).find((x) => x.id === id).label).join(" → ");
    return (Q._opts || Q.options()).find((o) => o.id === Q.answer).label;
  }
  function tnNotes(Q) {
    const C = CMP();
    if (!C) return [];
    if (Q.sc) return [...new Set(Q.sc.edges.map((e) => e.why))].map((w) => C.why[w]).filter(Boolean).map(T);
    const r = Q.rule && C.rules[Q.rule];
    return r ? [T(r)] : [];
  }
  function tnBox(Q) {
    const notes = tnNotes(Q);
    if (!notes.length) return null;
    const box = make("div", "th-tn");
    box.append(make("b", "label-large", T(CMP().title)));
    notes.forEach((n) => box.append(make("span", "body-medium", n)));
    return box;
  }
  function showFeedback(body, Q, ok) {
    const fb = make("div", `feedback ${ok ? "feedback--right" : "feedback--wrong"}`);
    fb.innerHTML = ICON(ok ? "check_circle" : "cancel", "icon feedback__icon");
    const b = make("div", "feedback__body");
    b.append(make("b", "feedback__verdict", ok ? (lang === "nl" ? "Goed!" : "Right!") : (lang === "nl" ? "Helaas" : "Not quite")));
    if (!ok) b.append(make("span", "body-large", `${lang === "nl" ? "Goed is" : "Correct"}: ${answerText(Q)}`));
    Q.explain().forEach((line) => b.append(make("span", "body-medium th-why", line)));
    fb.append(b); body.append(fb);
    const t = tnBox(Q); if (t) body.append(t);
  }

  /* ======================= tabs + modes ======================= */
  const TABS = ["theorie", "voorrang", "oefenen", "examen"];
  const tabBtns = [...root.querySelectorAll(".spel-tab")];
  function showTab(name, remember = true) {
    tabBtns.forEach((b) => { const on = b.dataset.tab === name; b.setAttribute("aria-selected", String(on)); b.tabIndex = on ? 0 : -1; });
    TABS.forEach((t) => ($(`#panel-${t}`).hidden = t !== name));
    if (remember) { try { history.replaceState(null, "", `#${name}`); } catch {} }
  }
  tabBtns.forEach((b, i) => {
    b.addEventListener("click", () => showTab(b.dataset.tab));
    b.addEventListener("keydown", (e) => { const s = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (s) { e.preventDefault(); const n = tabBtns[(i + s + tabBtns.length) % tabBtns.length]; showTab(n.dataset.tab); n.focus(); } });
  });

  // language switch
  root.querySelectorAll(".th-lang__btn").forEach((b) => b.addEventListener("click", () => {
    lang = b.dataset.lang;
    root.querySelectorAll(".th-lang__btn").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    renderTheory(); rerenderPractice(); renderExam();
  }));

  const cmpSel = $(".th-cmp__select");
  if (cmpSel) cmpSel.addEventListener("change", () => {
    cmp = cmpSel.value;
    renderTheory(); rerenderPractice(); if (exam && exam.done) renderExam();
  });
  // option texts follow the page language (Dutch name · English name, or the other way round)
  const setTnLabel = () => {
    if (!cmpSel) return;
    [...cmpSel.options].forEach((o) => {
      const r = o.value && DATA.compare[o.value];
      if (!r) { o.textContent = lang === "nl" ? "— Niet vergelijken · No comparison —" : "— No comparison · Niet vergelijken —"; return; }
      const a = T(r.name), b = lang === "nl" ? r.name.en : r.name.nl;
      o.textContent = a === b ? a : `${a} · ${b}`;
    });
    cmpSel.previousElementSibling.textContent = lang === "nl" ? "Vergelijk met · Compare with" : "Compare with · Vergelijk met";
  };

  // Theory
  function renderTheory() {
    setTnLabel();
    const box = $(".th-theory"); box.replaceChildren();
    const ex = make("aside", "card info-card");
    ex.innerHTML = `<div class="info-card__icon" aria-hidden="true">${ICON("lightbulb")}</div>`;
    const exb = make("div", "info-card__body");
    exb.append(make("h2", "title-large", lang === "nl" ? "Het examen" : "The exam"), make("p", "body-large", T(DATA.exam)));
    ex.append(exb); box.append(ex);
    DATA.chapters.forEach((c, i) => {
      const d = make("details", "card th-chapter"); if (i === 3) d.open = true;
      const s = make("summary", "title-large"); s.textContent = `${i + 1}. ${T(c)}`; if (lang === "en") s.append(make("span", "en body-medium", ` · ${c.nl}`));
      d.append(s);
      const ul = make("ul", "th-points");
      c.points.forEach((p) => {
        const li = make("li", "body-large"); li.textContent = T(p);
        if (lang === "nl") { const tr = make("span", "en body-medium th-tr", p.en); li.append(tr); }
        ul.append(li);
      });
      d.append(ul);
      const C = CMP(), notes = C && C.chapters && C.chapters[c.id];
      if (notes && notes.length) {
        const box = make("div", "th-tn th-tn--chapter");
        box.append(make("b", "label-large", T(C.title)));
        const ul2 = make("ul", "th-points");
        notes.forEach((p) => ul2.append(make("li", "body-medium", T(p))));
        box.append(ul2, make("span", "body-small th-tn__note", T(C.note)));
        d.append(box);
      }
      if (c.signs) {
        const g = make("div", "th-signs");
        c.signs.forEach((id) => { const f = make("figure", "th-signs__item"); f.innerHTML = signSvg(id, 64); f.append(make("figcaption", "body-medium", T(DATA.signs[id]))); g.append(f); });
        d.append(g);
      }
      box.append(d);
    });
    const src = make("p", "th-sources body-medium en");
    src.textContent = (lang === "nl" ? "Bronnen: " : "Sources: ") + DATA.sources.join(" · ") + " — ";
    const more = make("a", null, lang === "nl" ? "alle bronnen" : "all sources"); more.href = "/bronnen.php";
    src.append(more);
    box.append(src);
  }

  // Practice (voorrang + mixed)
  const practice = {
    voorrang: { box: () => $(".th-prio"), make: () => priorityQuestion(), q: null, right: 0, total: 0 },
    oefenen: { box: () => $(".th-mix"), make: () => (Math.random() < 0.35 ? priorityQuestion() : ruleQuestion()), q: null, right: 0, total: 0 },
  };
  function nextPractice(name) {
    const P = practice[name];
    P.q = P.make();
    drawPractice(name);
  }
  function drawPractice(name) {
    const P = practice[name];
    renderQuestion(P.box(), P.q, { onAnswer: (val, ok) => { P.total++; if (ok) P.right++; score(name); } });
    score(name);
  }
  function score(name) { const P = practice[name]; $(`#panel-${name} .th-score`).textContent = `${P.right} / ${P.total} ${lang === "nl" ? "goed" : "right"}`; }
  function rerenderPractice() { Object.keys(practice).forEach((n) => { if (practice[n].q) { const q = practice[n].q; const locked = q.locked; q.locked = false; drawPractice(n);
    if (locked && q.given != null) { q.locked = true; const body = practice[n].box().querySelector(".th-q__body"); showFeedback(body, q, isRight(q, q.given)); practice[n].box().querySelectorAll("button, input").forEach((x) => { if (!x.closest(".feedback")) x.disabled = true; }); } } }); }
  root.querySelectorAll(".th-next").forEach((b) => b.addEventListener("click", () => nextPractice(b.dataset.mode)));

  // Exam
  let exam = null, timer = 0;
  function startExam() {
    const qs = [];
    for (let i = 0; i < DATA.exam.questions; i++) qs.push(i % 5 < 2 ? priorityQuestion() : ruleQuestion());
    exam = { qs: shuffle(qs), i: 0, end: Date.now() + DATA.exam.minutes * 60000, done: false };
    clearInterval(timer); timer = setInterval(tickExam, 500);
    renderExam();
  }
  function tickExam() {
    if (!exam || exam.done) return;
    const left = Math.max(0, exam.end - Date.now());
    const el = $(".th-exam__time"); if (el) el.textContent = `${Math.floor(left / 60000)}:${String(Math.floor(left / 1000) % 60).padStart(2, "0")}`;
    if (!left) finishExam();
  }
  function renderExam() {
    const box = $(".th-exam"); if (!box) return;
    box.replaceChildren();
    if (!exam) {
      const c = make("div", "card th-exam__intro");
      c.append(make("h2", "headline-small", lang === "nl" ? "Proefexamen" : "Mock exam"),
        make("p", "body-large", lang === "nl" ? `${DATA.exam.questions} vragen · ${DATA.exam.minutes} minuten · geslaagd bij ${DATA.exam.pass} goed. Elk examen is nieuw: alle situaties en getallen worden willekeurig gemaakt. Je kunt terug en antwoorden aanpassen tot je inlevert.` : `${DATA.exam.questions} questions · ${DATA.exam.minutes} minutes · pass with ${DATA.exam.pass} right. Every exam is new: all situations and numbers are generated at random. You can go back and change answers until you hand in.`));
      const b = make("button", "btn btn--filled state-layer"); b.type = "button"; b.innerHTML = `${ICON("play_arrow")} ${lang === "nl" ? "Start examen" : "Start exam"}`;
      b.addEventListener("click", startExam); c.append(b); box.append(c); return;
    }
    if (exam.done) return renderResult(box);
    const bar = make("div", "th-exam__bar");
    const answered = exam.qs.filter((q) => q.given != null && !(Array.isArray(q.given) && !q.given.length)).length;
    bar.append(make("b", "th-exam__time title-large", ""), make("span", "label-large", `${lang === "nl" ? "Vraag" : "Question"} ${exam.i + 1} / ${exam.qs.length} · ${answered} ${lang === "nl" ? "beantwoord" : "answered"}`));
    box.append(bar);
    const qb = make("div"); box.append(qb);
    renderQuestion(qb, exam.qs[exam.i], { exam: true, onAnswer: () => { const a = exam.qs.filter((q) => q.given != null).length; bar.lastChild.textContent = `${lang === "nl" ? "Vraag" : "Question"} ${exam.i + 1} / ${exam.qs.length} · ${a} ${lang === "nl" ? "beantwoord" : "answered"}`; } });
    const nav = make("div", "th-exam__nav");
    const prev = make("button", "btn btn--tonal state-layer"); prev.type = "button"; prev.innerHTML = `${ICON("arrow_back")} ${lang === "nl" ? "Vorige" : "Previous"}`; prev.disabled = exam.i === 0;
    const next = make("button", "btn btn--filled state-layer"); next.type = "button"; next.innerHTML = `${lang === "nl" ? "Volgende" : "Next"} ${ICON("arrow_forward")}`;
    const end = make("button", "btn btn--text state-layer"); end.type = "button"; end.innerHTML = `${ICON("task_alt")} ${lang === "nl" ? "Inleveren" : "Hand in"}`;
    if (exam.i === exam.qs.length - 1) next.hidden = true;
    prev.addEventListener("click", () => { exam.i--; renderExam(); tickExam(); });
    next.addEventListener("click", () => { exam.i++; renderExam(); tickExam(); });
    end.addEventListener("click", () => {
      const open = exam.qs.filter((q) => q.given == null).length;
      if (open && !end.classList.contains("is-armed")) { end.classList.add("is-armed"); end.innerHTML = `${ICON("task_alt")} ${lang === "nl" ? `${open} open — nog eens tikken` : `${open} unanswered — tap again`}`; return; }
      finishExam();
    });
    nav.append(prev, next, end); box.append(nav);
    tickExam();
  }
  function finishExam() {
    exam.done = true; clearInterval(timer);
    exam.right = exam.qs.filter((q) => q.given != null && isRight(q, q.given)).length;
    api.sfx(exam.right >= DATA.exam.pass ? "correct" : "wrong");
    renderExam();
  }
  function renderResult(box) {
    const ok = exam.right >= DATA.exam.pass;
    const c = make("div", `card th-exam__result ${ok ? "is-ok" : "is-miss"}`);
    c.append(make("h2", "headline-small", ok ? (lang === "nl" ? "Geslaagd!" : "Passed!") : (lang === "nl" ? "Gezakt" : "Not passed")),
      make("p", "body-large", `${exam.right} / ${exam.qs.length} ${lang === "nl" ? "goed" : "right"} — ${lang === "nl" ? "nodig" : "needed"}: ${DATA.exam.pass}`));
    const again = make("button", "btn btn--filled state-layer"); again.type = "button"; again.innerHTML = `${ICON("replay")} ${lang === "nl" ? "Nieuw examen" : "New exam"}`;
    again.addEventListener("click", startExam); c.append(again); box.append(c);
    const wrong = exam.qs.filter((q) => !(q.given != null && isRight(q, q.given)));
    if (wrong.length) box.append(make("h3", "title-large", lang === "nl" ? `Fout of niet beantwoord (${wrong.length})` : `Wrong or unanswered (${wrong.length})`));
    wrong.forEach((q) => {
      const d = make("details", "card th-review");
      const s = make("summary", "body-large", q.q()); d.append(s);
      if (q.visual) { const v = make("div", "th-q__visual"); v.innerHTML = q.visual(); d.append(v); }
      if (q.context) d.append(make("p", "body-medium th-q__context", q.context()));
      const yours = q.given == null ? "—" : q.kind === "yesno" ? (q.given ? (lang === "nl" ? "Ja" : "Yes") : (lang === "nl" ? "Nee" : "No")) : q.kind === "order" ? q.given.map((id) => (q._items || q.items()).find((x) => x.id === id).label).join(" → ") : q.kind === "choice" ? ((q._opts || q.options()).find((o) => o.id === q.given) || {}).label : q.given;
      d.append(make("p", "body-medium", `${lang === "nl" ? "Jouw antwoord" : "Your answer"}: ${yours}`), make("p", "body-large", `${lang === "nl" ? "Goed is" : "Correct"}: ${answerText(q)}`));
      q.explain().forEach((l) => d.append(make("p", "body-medium th-why", l)));
      const t = tnBox(q); if (t) d.append(t);
      box.append(d);
    });
  }

  // test hook (read-only)
  window.LeerNLTheorie = { describe, newScenario, yieldRule, conflict, priorityQuestion, ruleQuestion, RULES };

  /* ---------- boot ---------- */
  renderTheory();
  nextPractice("voorrang"); nextPractice("oefenen");
  renderExam();
  const h = location.hash.slice(1);
  showTab(TABS.includes(h) ? h : "theorie", false);
  window.addEventListener("hashchange", () => { const x = location.hash.slice(1); if (TABS.includes(x)) showTab(x, false); });
})();
