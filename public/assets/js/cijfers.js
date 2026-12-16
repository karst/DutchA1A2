/* Cijferlijst · Grades: fills in the best grade per SO / toets / examen and the weighted average
   (weights from data-weight: SO 1, toets 3, examen 5). Grades come from LeerNL.grades (app.js). */
(() => {
  "use strict";
  const root = document.getElementById("cijfers");
  const G = window.LeerNL && window.LeerNL.grades;
  if (!root || !G) return;
  const CLS = ["grade--darkred", "grade--red", "grade--orange", "grade--yellow", "grade--green", "grade--darkgreen"];
  const paintChip = (chip, g) => { chip.classList.remove(...CLS); if (g !== null) chip.classList.add(G.cls(g)); chip.textContent = g === null ? "—" : G.fmt(g); };

  function paint() { root.querySelectorAll("[data-level]").forEach(paintLevel); }
  function paintLevel(box) {
    let sum = 0, weights = 0, count = 0, low = 0;
    box.querySelectorAll("[data-test-id]").forEach((row) => {
      const best = G.best(row.dataset.testId);
      const g = best === null ? null : G.grade(best, Number(row.dataset.n), Number(row.dataset.pass));
      paintChip(row.querySelector(".cijfers-row__grade"), g);
      row.classList.toggle("is-taken", g !== null);
      const st = row.querySelector(".cijfers-row__state");
      if (st) st.textContent = g === null ? "· nog niet gemaakt · not taken yet" : g < 5.5 ? "· onvoldoende — opnieuw? · below 5.5 — redo it?" : "";
      if (g !== null) { const w = Number(row.dataset.weight) || 1; sum += g * w; weights += w; count++; if (g < 5.5) low++; }
    });
    const avgEl = box.querySelector("[data-avg]"), nl = box.querySelector("[data-avg-nl]"), en = box.querySelector("[data-avg-en]");
    if (!weights) { paintChip(avgEl, null); return; }
    const avg = Math.round((sum / weights) * 10) / 10;
    paintChip(avgEl, avg);
    nl.textContent = avg >= 5.5 ? "Voldoende gemiddeld!" : "Gemiddeld nog onvoldoende";
    en.textContent = `${count} ${count === 1 ? "grade" : "grades"} — ${avg >= 5.5 ? "your average is a pass" : "your average is below 5.5: redo a SO or toets to raise it"}`
      + (low && avg >= 5.5 ? `. ${low} below 5.5 — you can still redo ${low === 1 ? "it" : "them"}.` : ".");
  }
  paint();
  window.addEventListener("storage", paint);
})();
