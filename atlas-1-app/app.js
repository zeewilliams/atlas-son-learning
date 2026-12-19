/* Atlas — app screens: start, test, report. Plain JavaScript, no build step. */
(function () {
  "use strict";
  const E = window.AtlasEngine, V = window.AtlasVoice;
  const SUBJ = E.SUBJECTS;
  const app = document.getElementById("app");
  const dlg = document.getElementById("dialog");
  const LEVEL = { K: "Kindergarten level", "1": "Grade 1 level", "2": "Grade 2 level" };
  const LENGTHS = [[10, "Quick", "10 questions"], [20, "Standard", "20 questions"], [34, "Full", "34 questions"]];

  /* ---------- storage (never required; private windows may block it) ---------- */
  const store = {
    get(k, d) { try { const v = localStorage.getItem("atlas." + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem("atlas." + k, JSON.stringify(v)); } catch (e) {} }
  };
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const settings = Object.assign({ test: "math", grade: "K", length: 20, voice: true }, store.get("settings", {}));
  delete settings.emma; delete settings.voiceId; delete settings.v;   // from older versions
  const saved = {};   // subject -> "saving" | "saved", for the offline note
  const data = {};
  let session = null, selected = null, maskOn = false;

  function saveSettings() { store.set("settings", settings); }

  async function load(test) {
    if (data[test]) return data[test];
    const r = await fetch(`data/${test}.json`);
    if (!r.ok) throw new Error("Could not load " + test);
    const j = await r.json();
    data[test] = j.items;
    return j.items;
  }

  function header(right) {
    const t = session ? SUBJ[session.test].title : "Practice Test";
    return `<header class="topbar"><div class="brand"><b>Atlas</b><span>${esc(t)}</span></div>${right ? `<div class="topright">${right}</div>` : ""}</header>`;
  }

  /* ================================================================ START */
  function renderStart() {
    session = null;
    V.stop();
    const hist = store.get("history", []);
    const subj = Object.keys(SUBJ).map(k => {
      const n = data[k] ? data[k].length.toLocaleString() + " questions" : "&nbsp;";
      return `<button class="pick" data-test="${k}" aria-pressed="${settings.test === k}"><b>${SUBJ[k].label}</b><span>${n}</span></button>`;
    }).join("");
    const grades = ["K", "1", "2"].map(k => [k, E.GRADES[k]]).map(([k, n]) => `<button class="pick" data-grade="${k}" aria-pressed="${settings.grade === k}"><b>${k === "K" ? "K" : k}</b><span>${n}</span></button>`).join("");
    const lens = LENGTHS.map(([n, a, b]) => `<button class="pick" data-len="${n}" aria-pressed="${settings.length === n}"><b>${a}</b><span>${b}</span></button>`).join("");
    const histHtml = hist.length ? `<h2>Past results</h2><ul class="hist">${hist.slice(0, 10).map(h => `<li><b>${esc(SUBJ[h.test] ? SUBJ[h.test].label : h.test)}</b><span>${esc(new Date(h.date).toLocaleDateString())}</span><span>${h.scaled ? esc(h.scaled) + " · " + esc(h.pct) + "th percentile" : esc(LEVEL[h.level] || "")}</span><span>${esc(h.right)}/${esc(h.n)} correct</span></li>`).join("")}</ul><div class="row"><button class="btn ghost" id="clear">Clear past results</button></div>` : "";

    app.innerHTML = `${header()}
    <section class="card">
      <h1>Choose a test</h1>
      <p class="lead">The test gets harder after a right answer and easier after a wrong one. At the end, a grown-up gets a report with every missed question and how to teach it.</p>
      <h2>Subject</h2><div class="grid4" id="subj">${subj}</div>
      <h2>Grade</h2><p class="small">Sets the starting level and which grade the score is compared with.</p><div class="seg" id="grade">${grades}</div>
      <h2>Length</h2><div class="seg" id="len">${lens}</div>
      <h2>Voice</h2>
      <label class="toggle"><input type="checkbox" id="voice" ${settings.voice ? "checked" : ""}> Read each question aloud</label>
      <p class="small" id="voiceStatus" aria-live="polite"></p>
      <div class="row"><button class="btn ghost" id="sample">Hear the voice</button></div>
      <div class="row"><button class="btn" id="start">Start test</button></div>
      ${histHtml}
    </section>
    <p class="sig">for Zee Brysen</p>`;

    app.querySelector("#subj").onclick = e => { const b = e.target.closest("[data-test]"); if (!b) return; settings.test = b.dataset.test; saveSettings(); renderStart(); saveAudio(settings.test); };
    app.querySelector("#grade").onclick = e => { const b = e.target.closest("[data-grade]"); if (!b) return; settings.grade = b.dataset.grade; saveSettings(); renderStart(); };
    app.querySelector("#len").onclick = e => { const b = e.target.closest("[data-len]"); if (!b) return; settings.length = +b.dataset.len; saveSettings(); renderStart(); };
    app.querySelector("#voice").onchange = e => { settings.voice = e.target.checked; saveSettings(); };
    app.querySelector("#sample").onclick = () => { V.unlock(); V.speak("Hi! Listen to each question, then choose your answer.", "_sample"); };
    app.querySelector("#start").onclick = startTest;
    updateVoiceUI();
    const clear = app.querySelector("#clear");
    if (clear) clear.onclick = () => confirmBox("Clear all past results on this device?", "Clear", () => { store.set("history", []); renderStart(); });
  }

  function updateVoiceUI() {
    const st = document.getElementById("voiceStatus");
    if (!st) return;
    const name = SUBJ[settings.test].label;
    let text = `${V.voiceName}, a British voice, reads the questions.`;
    if (V.index === null && V._ready) text = "The device's built-in voice reads the questions.";
    else if (saved[settings.test] === "saved") text += ` ${name} audio is saved for offline use.`;
    else if (saved[settings.test]) text += ` Saving ${name} audio for offline use… ${saved[settings.test]}`;
    st.textContent = text;
  }

  /* Download the chosen subject's recordings in the background (about 13 MB). */
  async function saveAudio(test) {
    if (saved[test] || !data[test]) return;
    saved[test] = "0%";
    updateVoiceUI();
    const n = await V.prefetch(data[test].map(it => it.id), (d, total) => { saved[test] = Math.round(d / total * 100) + "%"; updateVoiceUI(); });
    saved[test] = n ? "saved" : "";
    updateVoiceUI();
  }

  /* ================================================================ TEST */
  async function startTest() {
    V.unlock();
    const btn = document.getElementById("start");
    if (btn) { btn.disabled = true; btn.textContent = "Loading…"; }
    let items;
    try { items = await load(settings.test); }
    catch (e) { if (btn) { btn.disabled = false; btn.textContent = "Start test"; } alertBox("Couldn't load the questions. Check your connection and try again."); return; }
    const seen = new Set(store.get("seen." + settings.test, []));
    session = E.createSession(items, { test: settings.test, grade: settings.grade, length: settings.length, seen });
    V.enabled = settings.voice;
    E.nextItem(session);
    showQuestion();
  }

  function showQuestion() {
    selected = null; maskOn = false;
    renderTest();
    const it = session.current;
    if (settings.voice || it.audioRequired) setTimeout(() => { if (session && session.current === it) V.speak(it.audio, it.id); }, 300);
  }

  function renderTest() {
    const it = session.current, n = session.history.length + 1;
    const last = n >= session.length;
    const passage = it.passage ? (() => { const [t, ...rest] = it.passage.split("\n\n"); return `<div class="passage"><b>${esc(t)}</b>${esc(rest.join("\n\n"))}</div>`; })() : "";
    const prob = it.problem ? `<div class="prob ${it.problem.includes("\n") ? "table" : ""}">${esc(it.problem)}</div>` : "";
    const pic = it.image ? (it.image.kind === "svg" ? `<div class="pic">${it.image.data}</div>` : `<div class="pic emoji" aria-hidden="true">${esc(it.image.data)}</div>`) : "";
    const big = it.choices.every(c => !/[a-z0-9]/i.test(c));
    const opts = it.choices.map((c, i) => `<button class="opt ${big ? "big" : ""}" data-i="${i}" aria-label="Choice ${i + 1}: ${esc(c)}"><span class="dot"></span><span class="txt">${esc(c)}</span></button>`).join("");
    const icon = d => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">${d}</svg>`;
    app.innerHTML = `${header(`${n} of ${session.length}<br><button class="exit" id="exit">Exit test</button>`)}
    <div class="stage"><div class="qcol">
      <div class="player"><button class="play" id="play" aria-label="Listen to the question">▶</button><div class="scrub"><i id="bar"></i></div><span class="time" id="time">0:00</span><span class="spk" aria-hidden="true">🔊</span></div>
      ${passage}<p class="stem">${esc(it.stem)}</p>${prob}${pic}
      <div class="options" id="opts">${opts}${maskOn ? '<div class="mask" id="mask">Answer mask — drag</div>' : ""}</div>
      <div class="navrow"><button class="btn" id="next" disabled>${last ? "FINISH" : "NEXT"}</button></div>
    </div>
    <div class="rail" aria-label="Tools">
      <button disabled title="Reference (not used in this grade)">${icon('<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8M8 11h8M8 15h5"/>')}</button>
      <button disabled title="Accessibility">${icon('<circle cx="12" cy="4" r="2"/><path d="M5 8l7 2 7-2M12 10v5l-3 6M12 15l3 6"/>')}</button>
      <button disabled title="Calculator (not used in this grade)">${icon('<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M8 6h8M8 11h2M14 11h2M8 15h2M14 15h2M8 19h2M14 19h2"/>')}</button>
      <button id="maskBtn" class="${maskOn ? "on" : ""}" title="Answer mask" aria-pressed="${maskOn}">${icon('<rect x="3" y="9" width="18" height="6" rx="1"/>')}Mask</button>
    </div></div>`;

    V.onProgress = (f, total) => {
      const bar = document.getElementById("bar"), t = document.getElementById("time");
      if (bar) bar.style.width = Math.round(f * 100) + "%";
      if (t) { const fmt = s => { s = Math.round(s); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`; }; t.textContent = total ? `${fmt(f * total)} / ${fmt(total)}` : "0:00"; }
    };
    document.getElementById("play").onclick = () => { V.unlock(); V.speak(it.audio, it.id); };
    document.getElementById("exit").onclick = () => confirmBox("Exit this test? Answers so far will not be scored.", "Exit", renderStart);
    document.getElementById("opts").onclick = e => { const b = e.target.closest(".opt"); if (b) choose(+b.dataset.i); };
    document.getElementById("next").onclick = next;
    document.getElementById("maskBtn").onclick = () => { maskOn = !maskOn; const keep = selected; renderTest(); if (keep != null) choose(keep); };
    if (maskOn) dragMask(document.getElementById("mask"));
  }

  function choose(i) {
    selected = i;
    document.querySelectorAll(".opt").forEach((b, k) => b.classList.toggle("sel", k === i));
    const nb = document.getElementById("next");
    if (nb) nb.disabled = false;
  }

  function next() {
    if (selected == null || !session) return;
    V.stop();
    E.answer(session, session.current.choices[selected]);
    if (E.done(session) || !E.nextItem(session)) return renderResults();
    showQuestion();
    window.scrollTo({ top: 0 });
  }

  function dragMask(m) {
    let drag = false, off = 0;
    const y = e => (e.touches ? e.touches[0].clientY : e.clientY);
    const down = e => { drag = true; off = y(e) - m.getBoundingClientRect().top; e.preventDefault(); };
    const move = e => {
      if (!drag) return;
      const box = m.parentElement.getBoundingClientRect();
      m.style.top = Math.max(-8, Math.min(box.height - 30, y(e) - off - box.top)) + "px";
      e.preventDefault();
    };
    const up = () => { drag = false; };
    m.addEventListener("mousedown", down); m.addEventListener("touchstart", down, { passive: false });
    addEventListener("mousemove", move); addEventListener("touchmove", move, { passive: false });
    addEventListener("mouseup", up); addEventListener("touchend", up);
  }

  document.addEventListener("keydown", e => {
    if (!session || !session.current || dlg.hidden === false) return;
    const k = e.key.toLowerCase();
    const idx = "1234".indexOf(k) >= 0 ? "1234".indexOf(k) : "abcd".indexOf(k);
    if (idx >= 0 && !e.metaKey && !e.ctrlKey) { choose(idx); e.preventDefault(); }
    else if (k === "enter" && selected != null) { next(); e.preventDefault(); }
  });

  /* ================================================================ REPORT */
  function renderResults() {
    V.stop();
    const r = E.results(session);
    const s = session;
    const test = s.test, gradeName = E.GRADES[s.grade];
    // remember what was asked so the next test prefers new questions
    let seen = store.get("seen." + test, []);
    s.history.forEach(h => seen.push(h.item.id));
    seen = [...new Set(seen)];
    if (seen.length > 0.85 * data[test].length) seen = s.history.map(h => h.item.id);
    store.set("seen." + test, seen);
    const hist = store.get("history", []);
    hist.unshift({ test, grade: s.grade, date: new Date().toISOString(), scaled: r.scaled || null, pct: r.percentile || null, level: r.level, right: r.right, n: r.n });
    store.set("history", hist.slice(0, 50));

    let top;
    if (SUBJ[test].scaled) {
      const band = r.percentile >= 60 ? ["above", `Above typical for ${gradeName}`] : r.percentile >= 25 ? ["typical", `Typical for ${gradeName}`] : ["below", `Below typical for ${gradeName}`];
      const toGo = Math.max(0, 1000 - r.scaled);
      top = `<div class="big">${r.scaled}</div>
        <div class="sub">Practice scaled score (scale ${r.range[0]}–${r.range[1]})</div>
        <div class="pct">Percentile rank: ${r.percentile}</div>
        <div class="sub">compared with ${gradeName.toLowerCase()} students</div>
        <span class="badge ${band[0]}">${band[1]}</span>
        <div class="goal">${toGo ? `${toGo} points to 1,000` : "1,000 reached!"}<div class="track"><i style="width:${Math.min(100, Math.round((r.scaled - r.range[0]) / (1000 - r.range[0]) * 100))}%"></i></div></div>`;
    } else {
      const order = { K: 0, "1": 1, "2": 2 };
      const cmp = order[r.level] - order[s.grade];
      const band = cmp > 0 ? ["above", `Above ${gradeName} level`] : cmp === 0 ? ["typical", `At ${gradeName} level`] : ["below", `Below ${gradeName} level`];
      top = `<div class="big">${LEVEL[r.level]}</div>
        <div class="sub">Estimated level from this practice test</div>
        <div class="pct">${Math.round(r.acc * 100)}% correct</div>
        <span class="badge ${band[0]}">${band[1]}</span>`;
    }
    const strands = r.strands.map(x => `<tr><td>${esc(x.name)}</td><td>${x.pct}% (${x.right}/${x.total})</td><td><span class="st ${x.status}"><i></i>${x.status[0].toUpperCase() + x.status.slice(1)}</span></td></tr>`).join("");
    const supNames = { "math:data-and-measurement": "graphs, data, and measurement (math)", "literacy:informational-text": "reading nonfiction passages", "literacy:science-vocabulary": "science vocabulary", "literacy:social-studies-vocabulary": "social studies vocabulary" };
    const also = !SUBJ[test].scaled && r.supports.length ? `<p class="small">Also practiced: ${esc(r.supports.map(t => supNames[t] || t).join(", "))}.</p>` : "";
    const missed = r.missed.length ? r.missed.map(missCard).join("") : `<p class="lead">No questions missed. Try the Full test or the next grade up to find new things to learn.</p>`;

    app.innerHTML = `${header(esc(new Date().toLocaleDateString()))}
    <section class="score">${top}
      <div class="pct" style="font-size:17px">${r.right} of ${r.n} correct</div>
      <p class="note">Practice estimate for learning only — not an official Star or FAST score.</p>
    </section>
    <h2 class="sec">Results by strand</h2>
    <table class="strands"><thead><tr><th>Strand</th><th>Score</th><th>Status</th></tr></thead><tbody>${strands}</tbody></table>
    <p class="legend">Secure 80–100% · Developing 60–79% · Beginning 0–59%</p>
    ${also}
    <h2 class="sec">${r.missed.length ? "What to teach next" : "Great work"}</h2>
    ${missed}
    <div class="row"><button class="btn" id="again">Take another test</button><button class="btn ghost" id="print">Print report</button></div>
    <p class="sig">Atlas · for Zee Brysen</p>`;
    document.getElementById("again").onclick = renderStart;
    document.getElementById("print").onclick = () => { try { window.print(); } catch (e) {} };
    window.scrollTo({ top: 0 });
  }

  function missCard(h) {
    const it = h.item, rs = it.resources || {};
    const title = it.passage ? it.passage.split("\n\n")[0] : "";
    const q = (title ? `From “${title}”: ` : "") + it.stem + (it.problem ? "\n" + it.problem : "");
    const pic = it.image ? (it.image.kind === "svg" ? `<div class="pic">${it.image.data}</div>` : `<div class="pic emoji" aria-hidden="true">${esc(it.image.data)}</div>`) : "";
    const links = [["Khan Academy", rs.khan], ["YouTube", rs.youtube], ["PBS LearningMedia", rs.pbs]].filter(x => x[1])
      .map(([n, u]) => `<a href="${esc(u)}" target="_blank" rel="noopener">${n}</a>`).join("");
    return `<div class="miss"><div class="q">${esc(q)}</div>${pic}
      <div class="meta">${esc(it.category)} · ${esc(rs.label || it.skill)}</div>
      <div class="ans">Chose: <span class="no">${esc(h.choice)}</span> &nbsp; Correct: <span class="yes">${esc(it.answer)}</span></div>
      ${it.explain ? `<div class="why">${esc(it.explain)}</div>` : ""}
      <div class="links">${links}</div></div>`;
  }

  /* ================================================================ dialogs */
  function confirmBox(text, okLabel, onOk) {
    dlg.innerHTML = `<div class="box" role="dialog" aria-modal="true"><p>${esc(text)}</p><div class="row" style="margin:0"><button class="btn" id="dOk">${esc(okLabel)}</button><button class="btn ghost" id="dNo">Cancel</button></div></div>`;
    dlg.hidden = false;
    document.getElementById("dOk").onclick = () => { dlg.hidden = true; onOk(); };
    document.getElementById("dNo").onclick = () => { dlg.hidden = true; };
    document.getElementById("dNo").focus();
  }
  function alertBox(text) {
    dlg.innerHTML = `<div class="box" role="alertdialog"><p>${esc(text)}</p><button class="btn" id="dOk">OK</button></div>`;
    dlg.hidden = false;
    document.getElementById("dOk").onclick = () => { dlg.hidden = true; };
  }

  /* ================================================================ boot */
  renderStart();
  V.init().then(updateVoiceUI);
  (async () => {
    for (const k of [settings.test, ...Object.keys(SUBJ).filter(k => k !== settings.test)]) {
      try {
        await load(k);
        const span = document.querySelector(`[data-test="${k}"] span`);
        if (span) span.textContent = data[k].length.toLocaleString() + " questions";
        if (k === settings.test) saveAudio(k);
      } catch (e) {}
    }
  })();
})();
