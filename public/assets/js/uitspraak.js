/* ==========================================================================
   Uitspraak tools: record yourself, spell your name, sound drill.
   Nothing is stored — recordings live only in this page's memory.
   ========================================================================== */
(() => {
  "use strict";
  const api = window.LeerNL || { rate: () => 1, toast: () => {}, stop: () => {} };
  const slug = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
  // File name for a slug: Windows can't check out nul.nl.mp3 etc. Keep in sync with audio_name() in layout.php.
  const AUDIO_RESERVED = { nul: "0" };
  const fileName = (s) => (/^(con|prn|aux|nul|com[1-9]|lpt[1-9])$/.test(s) ? AUDIO_RESERVED[s] || s + "_" : s);
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  // One player for this page's tools; follows the slow-mode setting.
  const player = new Audio();
  function playUrl(url) {
    return new Promise((resolve, reject) => {
      api.stop();
      player.pause();
      player.src = url;
      player.defaultPlaybackRate = player.playbackRate = api.rate();
      player.preservesPitch = true;
      player.onended = () => resolve(true);
      player.onerror = () => reject(new Error("missing"));
      player.play().catch(reject);
    });
  }

  /* ---------------- Record yourself ---------------- */
  const canRecord = window.isSecureContext && navigator.mediaDevices && window.MediaRecorder;
  let active = null; // { btn, recorder, stream, timer }

  document.querySelectorAll(".record-btn").forEach((btn) => {
    if (!canRecord) {
      btn.classList.add("is-unavailable");
      btn.title = "Opnemen werkt alleen via https · Recording needs a secure (https) connection";
    }
    btn.addEventListener("click", () => onRecord(btn));
  });

  async function onRecord(btn) {
    if (!canRecord) {
      api.toast("Opnemen werkt alleen via https · Recording only works over a secure (https) connection.");
      return;
    }
    if (active && active.btn === btn) { active.recorder.stop(); return; }
    if (active) active.recorder.stop();
    let stream;
    try {
      stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    } catch {
      api.toast("Geen microfoon · No microphone access.");
      return;
    }
    const chunks = [];
    const recorder = new MediaRecorder(stream);
    recorder.ondataavailable = (e) => e.data.size && chunks.push(e.data);
    recorder.onstop = async () => {
      stream.getTracks().forEach((t) => t.stop());
      clearTimeout(active && active.timer);
      btn.classList.remove("is-recording");
      active = null;
      const card = btn.closest(".pron-card");
      if (card.dataset.mine) URL.revokeObjectURL(card.dataset.mine);
      card.dataset.mine = URL.createObjectURL(new Blob(chunks, { type: recorder.mimeType }));
      addReplay(card, btn);
      await compare(card, btn);
    };
    recorder.start();
    btn.classList.add("is-recording");
    active = { btn, recorder, stream, timer: setTimeout(() => recorder.state === "recording" && recorder.stop(), 5000) };
  }

  function addReplay(card, btn) {
    if (card.querySelector(".compare-btn")) return;
    const replay = document.createElement("button");
    replay.type = "button";
    replay.className = "btn btn--tonal btn--sm state-layer compare-btn";
    replay.innerHTML = '<svg class="icon" aria-hidden="true"><use href="' + (window.LEERNL_ICONS || "/assets/icons/icons.svg") + '#face"/></svg> Jij · You → <svg class="icon" aria-hidden="true"><use href="' + (window.LEERNL_ICONS || "/assets/icons/icons.svg") + '#hearing"/></svg> NL';
    replay.addEventListener("click", () => compare(card, btn));
    card.append(replay);
  }

  async function compare(card, btn) {
    try {
      await playUrl(card.dataset.mine);
      await sleep(400);
      await playUrl(btn.dataset.compare);
    } catch {
      api.toast("Nederlandse opname komt nog · Dutch recording not recorded yet.");
    }
  }

  /* ---------------- Spell your name ---------------- */
  const spell = document.querySelector(".spell-tool");
  if (spell) {
    const letters = JSON.parse(spell.dataset.letters);
    const form = spell.querySelector("form");
    const input = spell.querySelector("input");
    const list = spell.querySelector(".spell-tool__letters");
    const stopBtn = spell.querySelector(".spell-tool__stop");
    let run = 0;

    const tokenize = (text) => {
      const t = text.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
      const out = [];
      for (let i = 0; i < t.length; i++) {
        if (t[i] === "i" && t[i + 1] === "j") { out.push("ij"); i++; continue; }
        if (letters[t[i]]) out.push(t[i]);
        else if (/[\s-]/.test(t[i]) && out.length && out[out.length - 1] !== " ") out.push(" ");
      }
      return out;
    };

    const render = (tokens) => {
      list.replaceChildren(...tokens.map((tk) => {
        const li = document.createElement("li");
        if (tk === " ") { li.className = "spell-gap"; li.setAttribute("aria-hidden", "true"); return li; }
        li.className = "spell-letter";
        li.innerHTML = `<b></b><span lang="nl"></span>`;
        li.querySelector("b").textContent = tk === "ij" ? "IJ" : tk.toUpperCase();
        li.querySelector("span").textContent = letters[tk];
        return li;
      }));
    };

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const me = ++run;
      const tokens = tokenize(input.value);
      render(tokens);
      if (!tokens.length) return;
      stopBtn.hidden = false;
      const items = [...list.children];
      for (let i = 0; i < tokens.length && me === run; i++) {
        if (tokens[i] === " ") { await sleep(500); continue; }
        items[i].classList.add("is-current");
        try {
          await playUrl(`/audio/letters/${fileName(slug(letters[tokens[i]]))}.nl.mp3`);
        } catch {
          api.toast("De letters zijn nog niet opgenomen · Letter recordings not recorded yet.");
          run++;
          stopBtn.hidden = true;
        }
        items[i].classList.remove("is-current");
        items[i].classList.add("is-done");
        await sleep(180);
      }
      if (me === run) stopBtn.hidden = true;
    });
    stopBtn.addEventListener("click", () => { run++; player.pause(); stopBtn.hidden = true; });
    render(tokenize(input.value));
  }

  /* ---------------- Sound drill ---------------- */
  const drill = document.querySelector(".drill");
  if (drill) {
    const pairs = JSON.parse(drill.dataset.pairs);
    const playBtn = drill.querySelector(".drill__play");
    const opts = drill.querySelector(".drill__options");
    const fb = drill.querySelector(".drill__feedback");
    const sound = drill.querySelector(".drill__sound");
    const scoreEl = drill.querySelector(".drill__score");
    const nextBtn = drill.querySelector(".drill__next");
    let right = 0, total = 0, current = null, last = -1;

    const play = () => playUrl(`/audio/klanken/${fileName(slug(current.word))}.nl.mp3`)
      .catch(() => api.toast("Deze woorden zijn nog niet opgenomen · These words are not recorded yet."));

    function next() {
      let i;
      do { i = Math.floor(Math.random() * pairs.length); } while (pairs.length > 1 && i === last);
      last = i;
      const p = pairs[i];
      const pick = Math.random() < 0.5 ? 0 : 1;
      current = { pair: p, word: pick ? p.b : p.a, index: pick };
      sound.textContent = `${p.sound}`;
      fb.textContent = "";
      const words = [p.a, p.b];
      opts.replaceChildren(...words.map((w, j) => {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "option state-layer";
        b.lang = "nl";
        b.textContent = w;
        b.addEventListener("click", () => {
          const ok = j === current.index;
          total++; if (ok) right++;
          api.sfx && api.sfx(ok ? "correct" : "wrong");
          b.classList.add("is-picked");
          b.insertAdjacentHTML("afterbegin", `<svg class="icon option__mark" aria-hidden="true"><use href="${window.LEERNL_ICONS || "/assets/icons/icons.svg"}#${ok ? "check" : "close"}"/></svg>`);
          [...opts.children].forEach((x, k) => {
            x.disabled = true;
            if (k === current.index) x.classList.add("is-correct");
            else if (k === j) x.classList.add("is-wrong");
          });
          scoreEl.textContent = `${right} / ${total} goed`;
          const en = p.en ? ` — ${p.a} = ${p.en[0]}, ${p.b} = ${p.en[1]}` : "";
          fb.textContent = (ok ? "Goed! · Right!" : `Het was "${current.word}" · It was "${current.word}"`) + en;
        });
        return b;
      }));
      play();
    }
    playBtn.addEventListener("click", () => current && play());
    nextBtn.addEventListener("click", next);
    // first item waits for a tap (browsers block autoplay before interaction)
    nextBtn.textContent = "";
    nextBtn.insertAdjacentHTML("beforeend", '<svg class="icon" aria-hidden="true"><use href="' + (window.LEERNL_ICONS || "/assets/icons/icons.svg") + '#play_arrow"/></svg> Start');
    nextBtn.addEventListener("click", () => {
      nextBtn.replaceChildren();
      nextBtn.insertAdjacentHTML("beforeend", '<svg class="icon" aria-hidden="true"><use href="' + (window.LEERNL_ICONS || "/assets/icons/icons.svg") + '#skip_next"/></svg> Volgende · Next');
    }, { once: true });
    opts.replaceChildren();
    sound.textContent = "";
  }
})();
