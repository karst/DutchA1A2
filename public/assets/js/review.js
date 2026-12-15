/* /debug › Controleren: recordings Claude flagged (tools/audio/review.py → data/audio-review.json).
   Listen to the take and a control sample of the same set and voice, then mark it Goed (fine) or Opnieuw (redo).
   Marks are kept in this browser (localStorage "leernl-review", debug only — not part of the .leernl file) until they
   are exported as a text file for Claude (`review.py apply`), which stores them for good in audio-review.json.
   Redo marks also appear as a set in the Opnamestudio (studio.js reads the same storage + the "leernl-review" event). */
(() => {
  "use strict";
  const root = document.querySelector(".review");
  if (!root) return;
  const DATA = JSON.parse(root.dataset.review || "{}");
  const ITEMS = DATA.items || [], REASONS = DATA.reasons || {};
  const KEY = "leernl-review";
  const toast = (t) => (window.LeerNL && window.LeerNL.toast ? window.LeerNL.toast(t) : null);
  const icon = (n) => `<svg class="icon" aria-hidden="true"><use href="${(window.LEERNL_ICONS || "/assets/icons/icons.svg")}#${n}"/></svg>`;
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

  function loadMarks() { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } }
  function saveMarks(m) {
    try { localStorage.setItem(KEY, JSON.stringify(m)); } catch (e) { /* storage full or blocked */ }
    window.dispatchEvent(new CustomEvent("leernl-review"));
  }
  let marks = loadMarks();
  // a local mark only counts for the file it was made on (a re-recorded file gets a new hash)
  const localMark = (it) => (marks[it.path] && marks[it.path].hash === it.hash ? marks[it.path].mark : null);
  const effective = (it) => {
    const m = localMark(it);
    if (m) return m === "ok" ? "ok" : "redo";
    return it.status === "check" ? "check" : it.status === "redo" ? "redo" : "ok";
  };
  // a mark that still has to go to Claude: differs from what the server file says
  const pendingOf = (it) => {
    const m = localMark(it); if (!m) return false;
    return !((m === "ok" && (it.status === "ok-user")) || (m === "redo" && it.status === "redo"));
  };

  let filter = "check";
  let player = null, playingBtn = null;
  function play(btn, path, hash) {
    if (player) { player.pause(); player = null; }
    if (playingBtn) playingBtn.classList.remove("is-playing");
    if (playingBtn === btn) { playingBtn = null; return; }
    player = new Audio(`/audio/${path}?h=${hash || ""}`);
    playingBtn = btn; btn.classList.add("is-playing");
    player.addEventListener("ended", () => { btn.classList.remove("is-playing"); if (playingBtn === btn) playingBtn = null; });
    player.play().catch(() => { btn.classList.remove("is-playing"); toast("Kan niet afspelen · Can't play this file."); });
  }

  const list = root.querySelector(".review-list");
  function render() {
    const counts = { check: 0, redo: 0, ok: 0 };
    ITEMS.forEach((it) => counts[effective(it)]++);
    root.querySelectorAll(".review-filter .studio-seg__btn").forEach((b) => {
      b.setAttribute("aria-checked", String(b.dataset.filter === filter));
      b.querySelector(".review-n").textContent = counts[b.dataset.filter];
    });
    const tabCount = document.querySelector(".review-tab-count"); if (tabCount) tabCount.textContent = counts.check;
    const pend = ITEMS.filter(pendingOf).length;
    root.querySelector(".review-pending").textContent = pend ? `(${pend})` : "";
    root.querySelector(".review-export").disabled = !pend;
    root.querySelector(".review-note").textContent = pend
      ? `${pend} beoordeling${pend === 1 ? "" : "en"} nog niet naar Claude gestuurd · ${pend} mark${pend === 1 ? "" : "s"} not sent to Claude yet — export and send the file.`
      : DATA.updated ? `Gemeten · Measured: ${DATA.updated}. Alles verstuurd · Everything sent.` : "";
    const shown = ITEMS.filter((it) => effective(it) === filter);
    if (!shown.length) {
      list.innerHTML = `<li class="review-empty body-large">${filter === "check" ? "Niets meer te controleren · Nothing left to check. 🎉" : "Leeg · Empty."}</li>`;
      return;
    }
    list.innerHTML = shown.map((it) => {
      const eff = effective(it), lm = localMark(it);
      const voice = it.variant === "accent" ? "ACCENT" : "DUTCH";
      const reasons = (it.reasons || []).map((r) => {
        const t = REASONS[r] || { nl: r, en: r };
        const extra = (r === "loud" || r === "soft") && it.dloud ? ` (${it.dloud > 0 ? "+" : ""}${it.dloud} dB)` : "";
        return `<span class="review-reason label-medium">${esc(t.nl)}${extra} <span class="en">· ${esc(t.en)}</span></span>`;
      }).join("");
      const who = lm ? (pendingOf(it) ? "jouw markering, nog niet verstuurd · your mark, not sent yet" : "jouw markering · your mark")
        : it.status === "ok-claude" ? `Claude vond hem goed · Claude found it fine${it.note ? ` — ${esc(it.note)}` : ""}`
        : it.status === "ok-user" ? "door jou goedgekeurd · you marked it fine" : it.status === "redo" ? "opnieuw opnemen · to re-record" : "";
      return `<li class="card review-item is-${eff}" data-path="${esc(it.path)}">
        <div class="review-item__head">
          <p class="review-item__text title-large" lang="nl">${esc(it.text)}</p>
          <p class="review-item__meta body-small">${esc(it.title.split(" · ")[0])} · <b class="review-voice review-voice--${it.variant}">${voice}</b> · <code>${esc(it.path)}</code></p>
        </div>
        ${reasons ? `<div class="review-reasons">${reasons}</div>` : ""}
        <div class="review-play">
          <button type="button" class="review-btn review-btn--take review-btn--${it.variant} state-layer" data-play="take">${icon("play_arrow")}<span><span class="label-large">Deze opname</span><span class="label-small review-btn__en">This take</span></span></button>
          ${it.control ? `<button type="button" class="review-btn review-btn--control state-layer" data-play="control">${icon("play_arrow")}<span><span class="label-large">Controle</span><span class="review-btn__text label-small" lang="nl">${esc(it.control.text)}</span></span></button>` : `<span class="body-small review-noctrl">Geen controle in deze set · No control sample in this set</span>`}
        </div>
        <div class="review-actions">
          <button type="button" class="review-mark review-mark--ok state-layer" data-mark="ok" aria-pressed="${eff === "ok"}">${icon("check")} Goed · Fine</button>
          <button type="button" class="review-mark review-mark--redo state-layer" data-mark="redo" aria-pressed="${eff === "redo"}">${icon("mic")} Opnieuw · Redo</button>
          ${eff === "redo" ? `<a class="btn btn--text btn--sm state-layer" href="#studio" data-to-studio>${icon("arrow_forward")} Naar de studio · To the studio</a>` : ""}
          ${who ? `<span class="review-who body-small">${who}</span>` : ""}
        </div>
      </li>`;
    }).join("");
  }

  list.addEventListener("click", (e) => {
    const li = e.target.closest(".review-item"); if (!li) return;
    const it = ITEMS.find((x) => x.path === li.dataset.path); if (!it) return;
    const p = e.target.closest("[data-play]");
    if (p) { const c = p.dataset.play === "control" ? it.control : it; play(p, c.path, p.dataset.play === "control" ? "" : it.hash); return; }
    const m = e.target.closest("[data-mark]");
    if (m) {
      const cur = localMark(it);
      if (cur === m.dataset.mark) delete marks[it.path];                     // tap again = undo
      else marks[it.path] = { mark: m.dataset.mark, hash: it.hash, at: Date.now() };
      saveMarks(marks); render();
      if (marks[it.path]) toast(m.dataset.mark === "ok" ? "Goedgekeurd · Marked fine" : "Staat in de studio bij “Opnieuw” · Added to the studio's Redo set");
    }
  });
  root.querySelectorAll(".review-filter .studio-seg__btn").forEach((b) => b.addEventListener("click", () => { filter = b.dataset.filter; render(); }));

  // Export: a plain text file Claude reads with `review.py apply` (one mark per line, tab separated).
  // also put in the studio's zip export (studio.js → beoordeling.txt), so recordings and marks travel together
  function exportText() {
    const pend = ITEMS.filter(pendingOf);
    if (!pend.length) return null;
    const now = new Date(), pad = (n) => String(n).padStart(2, "0");
    const stamp = `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}-${pad(now.getHours())}${pad(now.getMinutes())}`;
    const rows = pend.map((it) => {
      const m = localMark(it);
      return `${m === "ok" ? "OK" : "OPNIEUW"}\t${it.path}\t${it.text}\t${m === "ok" ? "handmatig goedgekeurd · marked fine manually" : "opnieuw opnemen · re-record"}`;
    });
    const txt = [
      "LEERNL · BEOORDELING OPNAMES · REVIEW OF RECORDINGS",
      `Gemaakt · Created: ${now.toLocaleString("nl-NL")} · ${location.origin}`,
      "Stuur dit bestand naar Claude · Send this file to Claude (tools/audio/review.py apply <file>).",
      "OK = handmatig goedgekeurd (marked fine manually) · OPNIEUW = opnieuw opnemen (re-record)",
      "",
      ...rows, "",
    ].join("\n");
    return { txt, count: pend.length, stamp };
  }
  root.querySelector(".review-export").addEventListener("click", () => {
    const ex = exportText(); if (!ex) return;
    const { txt, stamp } = ex;
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([txt], { type: "text/plain;charset=utf-8" }));
    a.download = `leernl-beoordeling-${stamp}.txt`;
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  });
  window.addEventListener("storage", (e) => { if (e.key === KEY) { marks = loadMarks(); render(); } });

  // For the studio: every line to re-record (server "redo" + local redo marks on the current file).
  window.LeerNLReview = {
    exportText,
    redo: () => ITEMS.filter((it) => effective(it) === "redo").map((it) => ({ group: it.group, variant: it.variant, slug: it.slug, text: it.text, path: it.path })),
  };
  render();
  window.dispatchEvent(new CustomEvent("leernl-review"));
})();
