/* /debug — force points, milestones and lessons (this browser only). Not linked anywhere. */
(() => {
  "use strict";
  const root = document.querySelector(".debug");
  if (!root || !window.LeerNL || !window.LeerNL.points) return;
  const P = window.LeerNL.points, progress = window.LeerNL.progress;
  const LESSONS = JSON.parse(root.dataset.lessons || "[]");
  const $ = (s) => root.querySelector(s);
  const icon = (n) => `<svg class="icon" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${n}"/></svg>`;
  const fmt = (n) => Number(n).toLocaleString("nl-NL");
  const save = (fn) => { const s = P.state(); fn(s); P.write(s); window.LeerNL.refreshPoints(); render(); };

  function render() {
    const s = P.state(), t = P.total(s), done = progress.all();
    const earned = Object.values(s.awarded).reduce((a, ex) => a + Object.values(ex).reduce((x, y) => x + (Number(y) || 0), 0), 0);
    $(".dbg-total").innerHTML = `<b class="headline-small">${fmt(t)}</b> punten — debug ${s.debug >= 0 ? "+" : ""}${fmt(s.debug)} · ${fmt(earned)} correct answers saved · ${Object.keys(done).length} lessons done (${s.legacy.length} counted as fully correct: finished before points existed)`;

    const ul = $(".dbg-milestones"); ul.replaceChildren();
    P.milestones.forEach((m) => {
      const forced = !!s.forced[m.id], byPts = P.reached(m, s, t), before = (s.seen || []).includes(m.id);
      const li = document.createElement("li"); li.className = "dbg-item" + (byPts || forced || before ? " is-open" : "");
      li.innerHTML = `<span class="dbg-item__icon">${icon(byPts || forced || before ? "lock_open" : "lock")}</span>
        <span class="dbg-item__text"><b>${m.nl}</b> <span class="en">· ${m.en} — ${m.estimated ? "≈ " : ""}${fmt(m.points)}${m.theme ? ` (Thema ${m.theme}, ${Math.round(m.share * 100)}%${m.estimated ? ", estimated" : ""})` : m.track ? ` (track ${m.track} only)` : ""} · ${m.kind} <code>${m.id}</code></span>
        <span class="label-medium dbg-state">${byPts ? "open door punten · open by points" : forced ? "geforceerd · forced" : before ? "eerder gehaald · reached before (stays open)" : "op slot · locked"}</span></span>`;
      const b = document.createElement("button"); b.type = "button";
      b.className = `btn ${forced ? "btn--filled" : "btn--tonal"} btn--sm state-layer`;
      b.textContent = forced ? "Niet forceren · Unforce" : "Forceer · Force";
      b.addEventListener("click", () => save((st) => { if (st.forced[m.id]) delete st.forced[m.id]; else st.forced[m.id] = true; }));
      li.append(b); ul.append(li);
    });

    const ll = $(".dbg-lessons"); ll.replaceChildren();
    LESSONS.forEach((l) => {
      const isDone = !!done[l.id];
      const li = document.createElement("li"); li.className = "dbg-item" + (isDone ? " is-open" : "");
      const ex = s.awarded[l.id] ? Object.values(s.awarded[l.id]).reduce((a, b) => a + b, 0) : 0;
      li.innerHTML = `<span class="dbg-item__icon">${icon(isDone ? "check_circle" : "school")}</span>
        <span class="dbg-item__text"><b>${l.theme} · ${l.number}</b> ${l.nl} <span class="en">· <code>${l.id}</code> · ${ex} correct saved${s.legacy.includes(l.id) ? " · legacy" : ""}</span></span>`;
      const b = document.createElement("button"); b.type = "button";
      b.className = `btn ${isDone ? "btn--text" : "btn--tonal"} btn--sm state-layer`;
      b.textContent = isDone ? "Niet klaar · Not done" : "Klaar · Done";
      b.addEventListener("click", () => { progress.set(l.id, !isDone); render(); });
      li.append(b); ll.append(li);
    });
  }

  root.querySelectorAll("[data-add]").forEach((b) => b.addEventListener("click", () => save((s) => { s.debug = (Number(s.debug) || 0) + Number(b.dataset.add); })));
  $("[data-debug-reset]").addEventListener("click", () => save((s) => { s.debug = 0; }));
  // clearing earned points also forgets what was reached before, so things lock again
  $("[data-clear-awarded]").addEventListener("click", () => save((s) => { s.awarded = {}; s.legacy = []; s.seen = []; }));
  $("[data-clear-seen]").addEventListener("click", () => save((s) => { s.seen = []; }));
  $("[data-force-all]").addEventListener("click", () => save((s) => { P.milestones.forEach((m) => { s.forced[m.id] = true; }); }));
  $("[data-force-none]").addEventListener("click", () => save((s) => { s.forced = {}; }));
  $("[data-lessons-all]").addEventListener("click", () => { progress.set(LESSONS.map((l) => l.id), true); render(); });
  $("[data-lessons-none]").addEventListener("click", () => { progress.clear(); render(); });
  render();
})();
