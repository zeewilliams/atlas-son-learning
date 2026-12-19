/* Atlas voice
   Every question is recorded ahead of time in one natural voice (Isabella, a
   British voice). The recordings live in audio/: index.json says where each
   question's sentences are, and pNNN-*.mp3 files hold many short clips each.
   Playing a recording works the same on iPad, phone and computer.
   Fallback: the device's built-in voice, only if a recording can't be loaded. */
(function () {
  "use strict";
  const PACKS_IN_MEMORY = 8;

  // A tiny silent WAV, played inside a tap so phones allow later playback.
  const SILENT = (() => {
    const n = 800, b = new ArrayBuffer(44 + n * 2), d = new DataView(b);
    const w = (o, s) => [...s].forEach((c, i) => d.setUint8(o + i, c.charCodeAt(0)));
    w(0, "RIFF"); d.setUint32(4, 36 + n * 2, true); w(8, "WAVE"); w(12, "fmt ");
    d.setUint32(16, 16, true); d.setUint16(20, 1, true); d.setUint16(22, 1, true);
    d.setUint32(24, 16000, true); d.setUint32(28, 32000, true); d.setUint16(32, 2, true);
    d.setUint16(34, 16, true); w(36, "data"); d.setUint32(40, n * 2, true);
    return URL.createObjectURL(new Blob([b], { type: "audio/wav" }));
  })();

  const V = {
    enabled: true,
    rate: 0.9,              // device voice only
    index: null,            // audio/index.json
    voiceName: "Isabella",
    player: null,
    onProgress: null,       // (fraction 0..1, totalSeconds)
    _packs: new Map(),      // pack number -> Promise<ArrayBuffer>
    _url: null,
    _token: 0,
    _timer: null,
    _ready: null,

    /* Load the list of recordings. Resolves true if recordings are available. */
    init() {
      if (!this._ready) this._ready = fetch("audio/index.json")
        .then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(j => { this.index = j; this.voiceName = j.voice || this.voiceName; return true; })
        .catch(e => { console.warn("Recordings unavailable; using the device voice.", e); return false; });
      return this._ready;
    },

    has(id) { return !!(this.index && this.index.items[id]); },

    /* Call inside a tap (the Start button). Phones only let a page play sound
       later if it played something during a tap. */
    unlock() {
      try {
        if (!this.player) { this.player = new Audio(); this.player.preload = "auto"; this.player.setAttribute("playsinline", ""); }
        this.player.src = SILENT;
        const p = this.player.play();
        if (p && p.catch) p.catch(() => {});
      } catch (e) {}
      try { if ("speechSynthesis" in window) speechSynthesis.getVoices(); } catch (e) {}
    },

    stop() {
      this._token++;
      try { if ("speechSynthesis" in window) speechSynthesis.cancel(); } catch (e) {}
      if (this.player) {
        try { this.player.pause(); } catch (e) {}
        this.player.onended = this.player.ontimeupdate = this.player.onerror = null;
      }
      clearInterval(this._timer); this._timer = null;
      this._progress(0, 0);
    },

    _progress(f, total) { if (this.onProgress) this.onProgress(f, total); },

    /* Read a question: its recording if there is one, otherwise the device voice. */
    async speak(text, id) {
      this.stop();
      const token = this._token;
      await this.init();
      if (token !== this._token) return;
      if (id && this.has(id)) {
        try { await this._playRecording(id, token); return; }
        catch (e) { console.warn("Recording failed; using the device voice.", id, e); }
        if (token !== this._token) return;
      }
      if (text) this._speakDevice(text);
    },

    /* Fetch one pack of clips (the offline cache keeps it after the first time). */
    _pack(i) {
      if (this._packs.has(i)) {
        const p = this._packs.get(i);
        this._packs.delete(i); this._packs.set(i, p);   // most recent last
        return p;
      }
      const p = fetch("audio/" + this.index.packs[i]).then(r => {
        if (!r.ok) throw new Error("pack " + i + ": " + r.status);
        return r.arrayBuffer();
      });
      p.catch(() => this._packs.delete(i));
      this._packs.set(i, p);
      while (this._packs.size > PACKS_IN_MEMORY) this._packs.delete(this._packs.keys().next().value);
      return p;
    },

    packsFor(ids) {
      const s = new Set();
      if (this.index) for (const id of ids) for (const [p] of (this.index.items[id] || [])) s.add(p);
      return [...s];
    },

    /* Download packs in the background so they are ready (and saved offline). */
    async prefetch(ids, onStep) {
      if (!(await this.init())) return 0;
      const list = this.packsFor(ids);
      let done = 0;
      for (const p of list) {
        try {
          const r = await fetch("audio/" + this.index.packs[p]);
          if (r.ok) await r.arrayBuffer();
        } catch (e) {}
        done++;
        if (onStep) onStep(done, list.length);
      }
      return list.length;
    },

    async _playRecording(id, token) {
      const refs = this.index.items[id];
      const parts = await Promise.all(refs.map(([p, off, len]) => this._pack(p).then(b => b.slice(off, off + len))));
      if (token !== this._token) return;
      if (this._url) URL.revokeObjectURL(this._url);
      this._url = URL.createObjectURL(new Blob(parts, { type: "audio/mpeg" }));
      if (!this.player) { this.player = new Audio(); this.player.setAttribute("playsinline", ""); }
      const a = this.player;
      await new Promise((resolve, reject) => {
        const done = () => { a.onended = a.ontimeupdate = a.onerror = null; resolve(); };
        a.onended = () => { if (token === this._token) this._progress(1, a.duration || 0); done(); };
        a.onerror = () => { a.onended = a.ontimeupdate = a.onerror = null; reject(new Error("audio error")); };
        a.ontimeupdate = () => { if (token === this._token && a.duration) this._progress(Math.min(1, a.currentTime / a.duration), a.duration); };
        a.src = this._url;
        const p = a.play();
        // A refused play (the page wasn't tapped yet) is not an error: the ▶ button still works.
        if (p && p.catch) p.catch(err => { if (err && err.name === "NotAllowedError") done(); else { a.onended = a.ontimeupdate = a.onerror = null; reject(err); } });
      });
    },

    browserVoice() {
      if (!("speechSynthesis" in window)) return null;
      const vs = speechSynthesis.getVoices();
      const tests = [
        v => /en-GB/i.test(v.lang) && /(enhanced|premium|natural|neural|online)/i.test(v.name),
        v => /en-GB/i.test(v.lang) && /(female|serena|kate|martha|stephanie|libby|sonia|google uk english female)/i.test(v.name),
        v => /en-GB/i.test(v.lang),
        v => /^en/i.test(v.lang)
      ];
      for (const t of tests) { const m = vs.find(t); if (m) return m; }
      return vs[0] || null;
    },

    _speakDevice(text) {
      if (!("speechSynthesis" in window)) return;
      const u = new SpeechSynthesisUtterance(text);
      const v = this.browserVoice();
      if (v) { u.voice = v; u.lang = v.lang; } else { u.lang = "en-GB"; }
      u.rate = this.rate;
      const secs = Math.max(1.5, text.split(/\s+/).length / (2.6 * this.rate));
      u.onstart = () => {
        const start = performance.now();
        clearInterval(this._timer);
        this._timer = setInterval(() => {
          const f = Math.min(1, (performance.now() - start) / (secs * 1000));
          this._progress(f, secs);
          if (f >= 1) { clearInterval(this._timer); this._timer = null; }
        }, 100);
      };
      u.onend = () => { clearInterval(this._timer); this._progress(1, secs); };
      speechSynthesis.speak(u);
    }
  };
  if ("speechSynthesis" in window) {
    speechSynthesis.getVoices();
    speechSynthesis.onvoiceschanged = () => speechSynthesis.getVoices();
  }
  V.SILENT = SILENT;          // lets tests tell the unlock sound apart
  window.AtlasVoice = V;
})();
