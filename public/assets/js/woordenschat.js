/* ==========================================================================
   Woordenschat · import the learner's own words (progress page, section 4).
   1) Duolingo username → /duome.php fetches duome.eu → parsed here (learned words only)
   2) fallback: a pasted list, or a saved duome page (.html)
   Words are kept on this device only (LeerNLWords.store) and in the .leernl file.
   ========================================================================== */
(() => {
  "use strict";
  const box = document.querySelector(".ws");
  const W = window.LeerNLWords;
  if (!box || !W) return;
  const api = window.LeerNL || { toast: () => {}, sfx: () => {} };
  const $ = (s) => box.querySelector(s);
  const make = (tag, cls, text) => { const el = document.createElement(tag); if (cls) el.className = cls; if (text != null) el.textContent = text; return el; };
  const ICON = (n) => `<svg class="icon" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${n}"/></svg>`;
  const changed = () => { paint(); if (window.LeerNLVoortgang && window.LeerNLVoortgang.refreshHere) window.LeerNLVoortgang.refreshHere(); };

  function line(icon, nl, en) {
    const li = make("li", "vg-line");
    li.innerHTML = ICON(icon);
    const t = make("span"); t.append(make("span", "body-large", nl), make("span", "body-medium en", en)); li.append(t);
    return li;
  }
  function paint() {
    const s = W.store.read(), ul = $(".ws-here");
    ul.replaceChildren();
    if (s.duome) {
      const d = new Date(s.duome.at);
      ul.append(line("star", `${s.duome.words.length} woorden van Duolingo (${s.duome.user})`, `${s.duome.words.length} Duolingo words · fetched ${isNaN(d) ? "" : d.toLocaleDateString()}`));
    }
    if (s.manual.length) ul.append(line("menu_book", `${s.manual.length} woorden uit je eigen lijst`, `${s.manual.length} words from your own list`));
    if (!s.duome && !s.manual.length) ul.append(line("menu_book", "Nog geen eigen woorden", "No imported words yet"));
    $(".ws-clear").hidden = !s.duome && !s.manual.length;
    if (s.duome && !$(".ws-user").value) $(".ws-user").value = s.duome.user;
  }

  /* ---------- result card ---------- */
  function showResult(kind, words, desc = "", user = "") {
    const res = $(".ws-result"); res.hidden = false; res.replaceChildren();
    const card = make("div", "ws-card");
    const learned = words.length;
    const sample = words.slice(0, 14).map((w) => w.nl).join(", ");
    card.append(make("p", "title-medium", kind === "duome" ? `${learned} geleerde woorden gevonden · ${learned} learned words found` : `${learned} woorden gevonden · ${learned} words found`));
    if (desc) card.append(make("p", "body-medium en", desc));
    if (sample) { const p = make("p", "body-medium ws-sample"); p.lang = "nl"; p.textContent = sample + (learned > 14 ? " …" : ""); card.append(p); }
    if (!learned) { res.append(card); return; }
    const go = make("button", "btn btn--filled state-layer"); go.type = "button";
    go.innerHTML = `${ICON("check")} Toevoegen · Add to my words`;
    go.addEventListener("click", () => {
      const s = W.store.read();
      if (kind === "duome") s.duome = { user, at: Date.now(), words: words.map((w) => [w.nl, W.cleanEn(w.en), w.skill]) };
      else s.manual = W.merge({ manual: s.manual }, { manual: words.map((w) => [w.nl, w.en]) }).manual;
      W.store.write(s);
      api.sfx("correct"); api.toast("Toegevoegd · Added");
      res.hidden = true; res.replaceChildren(); changed();
    });
    card.append(go);
    res.append(card);
  }
  function showError(nl, en) {
    const res = $(".ws-result"); res.hidden = false; res.replaceChildren();
    const card = make("div", "ws-card ws-card--error");
    card.append(make("p", "title-medium", nl), make("p", "body-medium en", en));
    res.append(card);
    $(".ws-manual").open = true;
  }

  /* ---------- 1) duome ---------- */
  $(".ws-duome").addEventListener("submit", async (e) => {
    e.preventDefault();
    const user = $(".ws-user").value.trim();
    if (!/^[A-Za-z0-9_.\-]{1,40}$/.test(user)) return showError("Die naam klopt niet.", "Use your Duolingo username (letters, numbers, _ . -), not your display name or email.");
    const btn = $(".ws-fetch"); btn.disabled = true;
    const res = $(".ws-result"); res.hidden = false; res.replaceChildren(make("p", "body-medium", "Ophalen… · Fetching from duome.eu…"));
    try {
      const r = await fetch("/duome.php?user=" + encodeURIComponent(user), { headers: { Accept: "application/json" } });
      const d = await r.json().catch(() => ({ ok: false, error: "unreachable" }));
      if (!d.ok) {
        if (d.error === "nouser") return showError("Niet gevonden op duome.", `duome.eu doesn't know "${user}" yet. Open duome.eu/${user} once in your browser (it then fetches your profile from Duolingo), and try again.`);
        if (d.error === "blocked") return showError("duome.eu weigert het verzoek.", "duome.eu doesn't let this site fetch the page right now. Use the paste box below instead.");
        return showError("duome.eu is niet bereikbaar.", "Couldn't reach duome.eu. Try again later, or use the paste box below.");
      }
      const prof = W.parseProfile(d.profile || "");
      if (prof.course && !/dutch/i.test(prof.course.learning)) return showError("Dit is geen Nederlands.", `This profile is learning ${prof.course.learning}. Switch your Duolingo course to Dutch, update your duome page, and try again.`);
      const all = W.parseWords(d.words || "");
      if (!all.length) return showError("Geen woorden gevonden.", "duome.eu returned no word list. Make sure your Duolingo profile is public, open your duome page once, and try again — or paste the list below.");
      const learned = all.filter((w) => w.learned);
      showResult("duome", learned, `Of the ${all.length} words in the course, ${learned.length} are marked as learned on duome.eu.`, prof.user || d.user || user);
    } catch {
      showError("Er ging iets mis.", "Something went wrong while fetching. Try again, or use the paste box below.");
    } finally { btn.disabled = false; }
  });

  /* ---------- 2) paste / saved page ---------- */
  $(".ws-add-list").addEventListener("click", () => {
    const rows = W.parseList($(".ws-paste").value);
    if (!rows.length) return showError("Geen woorden gevonden.", "Put one Dutch word on each line, optionally followed by \" - \" and the English.");
    showResult("list", rows.map(([nl, en]) => ({ nl, en: en ? W.cleanEn(en, 4) : "" })));
  });
  const file = $(".ws-page-file");
  $(".ws-pick-page").addEventListener("click", () => file.click());
  file.addEventListener("change", async () => {
    const f = file.files && file.files[0]; file.value = "";
    if (!f) return;
    const html = await f.text();
    const all = W.parseWords(html), prof = W.parseProfile(html);
    if (!all.length) return showError("Geen woordenlijst in deze pagina.", "Open the Words tab on your duome page before saving it, then save the page (\"Webpage, complete\" or \"HTML only\").");
    const learned = all.filter((w) => w.learned);
    showResult("duome", learned, `Of the ${all.length} words in the course, ${learned.length} are marked as learned.`, prof.user || "");
  });

  /* ---------- clear (two taps) ---------- */
  let armed = 0;
  $(".ws-clear").addEventListener("click", (e) => {
    const b = e.currentTarget;
    if (Date.now() - armed > 4000) { armed = Date.now(); b.classList.add("is-armed"); b.lastChild.textContent = " Zeker? Tik nog eens · Sure? Tap again"; return; }
    armed = 0; b.classList.remove("is-armed"); b.lastChild.textContent = " Woorden wissen · Remove imported words";
    W.store.clear(); api.toast("Eigen woorden gewist · Imported words removed"); changed();
  });

  paint();
  window.LeerNLWoordenschat = { paint, showResult };   // test hook
})();
