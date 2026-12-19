/* Atlas adaptive engine
   Elo-style ability estimate (0-100), strand rotation, no repeats,
   scaled score + percentile for Math and Reading, grade-level estimate
   for Science and Social Studies. Works in the browser and in Node. */
(function (root) {
  "use strict";

  const SUBJECTS = {
    math:           { label: "Math",           title: "Math",                scaled: true },
    reading:        { label: "Reading",        title: "Early Literacy",      scaled: true },
    science:        { label: "Science",        title: "Science",             scaled: false },
    social_studies: { label: "Social Studies", title: "Social Studies",      scaled: false }
  };

  const GRADES = { K: "Kindergarten", "1": "1st grade", "2": "2nd grade" };
  const START = { K: 30, "1": 50, "2": 65 };   // typical ability for each grade
  const K_FACTOR = 6;                          // Elo step size
  const GUESS = 0.25;                          // four choices: a guess is right 1 time in 4

  // Ability -> practice scaled score. Anchored so each grade's typical ability
  // lands on that grade's typical score. Calibrated against real reports
  // (Math 847 ~ 96th and Reading 770 ~ 74th percentile in kindergarten).
  const ANCHORS = {
    math:    [[0, 600], [30, 700], [50, 800], [65, 880], [100, 1150]],
    reading: [[0, 300], [30, 690], [50, 800], [65, 880], [100, 1100]]
  };
  const NORMS = {   // typical (50th percentile) score and spread for each grade
    math:    { K: 700, "1": 800, "2": 880, sd: 73 },
    reading: { K: 690, "1": 800, "2": 880, sd: 110 }
  };

  function interp(points, x) {
    for (let i = 1; i < points.length; i++) {
      const [x0, y0] = points[i - 1], [x1, y1] = points[i];
      if (x <= x1) return y0 + (y1 - y0) * (x - x0) / (x1 - x0);
    }
    return points[points.length - 1][1];
  }

  function phi(z) {  // standard normal CDF
    const t = 1 / (1 + 0.2316419 * Math.abs(z));
    const d = 0.3989423 * Math.exp(-z * z / 2);
    const p = d * t * (0.3193815 + t * (-0.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274))));
    return z > 0 ? 1 - p : p;
  }

  function scaledScore(test, ability) {
    return Math.round(interp(ANCHORS[test], Math.max(0, Math.min(100, ability))));
  }

  function percentile(test, scaled, grade) {
    const n = NORMS[test];
    const p = Math.round(phi((scaled - n[grade]) / n.sd) * 100);
    return Math.max(1, Math.min(99, p));
  }

  function levelFor(ability) {
    if (ability < 40) return "K";
    if (ability < 70) return "1";
    return "2";
  }

  function shuffle(a, rng) {
    a = a.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(rng() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function passageKey(it) {
    return it.passage ? it.passage.split("\n\n")[0] : null;
  }

  function createSession(items, opts) {
    const rng = opts.rng || Math.random;
    const byCat = {};
    items.forEach(it => (byCat[it.category] = byCat[it.category] || []).push(it));
    return {
      test: opts.test,
      grade: opts.grade || "K",
      length: opts.length || 20,
      ability: START[opts.grade || "K"],
      byCat,
      cats: shuffle(Object.keys(byCat), rng),
      catIdx: 0,
      used: new Set(),
      usedPassages: new Set(),
      seen: opts.seen || new Set(),
      rng,
      history: [],      // {item, choice, correct, abilityBefore}
      current: null
    };
  }

  // Choose the next question: next strand in rotation, closest difficulty,
  // never repeated this session, unseen-before preferred, one question per passage.
  function nextItem(s) {
    const ok = it => !s.used.has(it.id) && !(passageKey(it) && s.usedPassages.has(passageKey(it)));
    for (let t = 0; t < s.cats.length; t++) {
      const cat = s.cats[s.catIdx % s.cats.length];
      s.catIdx++;
      const pool = s.byCat[cat].filter(ok);
      if (!pool.length) continue;
      // Prefer questions never seen before; among them take everything within
      // 8 points of the current level, or at least the 8 closest, for variety.
      const fresh = pool.filter(it => !s.seen.has(it.id));
      const base = (fresh.length >= 4 ? fresh : pool)
        .map(it => [Math.abs(it.difficulty - s.ability) + s.rng() * 0.5, it])
        .sort((a, b) => a[0] - b[0]);
      const near = base.filter(([d]) => d <= 8.5);
      const c = (near.length >= 8 ? near : base.slice(0, 8)).map(x => x[1]);
      return take(s, c[Math.floor(s.rng() * c.length)]);
    }
    const any = [].concat(...Object.values(s.byCat)).filter(it => !s.used.has(it.id));
    return any.length ? take(s, any[Math.floor(s.rng() * any.length)]) : null;
  }

  function take(s, it) {
    s.used.add(it.id);
    const pk = passageKey(it);
    if (pk) s.usedPassages.add(pk);
    s.current = it;
    return it;
  }

  function answer(s, choice) {
    const it = s.current;
    const correct = choice === it.answer;
    const before = s.ability;
    // Chance of a right answer, allowing for a 1-in-4 lucky guess.
    const expected = GUESS + (1 - GUESS) / (1 + Math.pow(10, (it.difficulty - s.ability) / 25));
    // Big steps early (find the level fast), settling to K_FACTOR by question 10.
    const step = Math.max(K_FACTOR, 16 - s.history.length);
    s.ability = Math.max(0, Math.min(100, s.ability + step * ((correct ? 1 : 0) - expected)));
    s.history.push({ item: it, choice, correct, abilityBefore: before });
    s.current = null;
    return correct;
  }

  function done(s) { return s.history.length >= s.length; }

  function results(s) {
    const n = s.history.length;
    const right = s.history.filter(h => h.correct).length;
    const acc = n ? right / n : 0;
    // Final ability: the Elo estimate, nudged by overall accuracy so a low
    // percent correct can never produce a high score.
    const fa = Math.max(0, Math.min(100, s.ability + 10 * (acc - 0.625)));
    const subj = SUBJECTS[s.test];
    const out = { test: s.test, grade: s.grade, n, right, acc, ability: fa, level: levelFor(fa) };
    if (subj.scaled) {
      out.scaled = scaledScore(s.test, fa);
      out.percentile = percentile(s.test, out.scaled, s.grade);
      out.range = s.test === "math" ? [600, 1400] : [200, 1100];
    }
    const cats = {};
    s.history.forEach(h => {
      const c = cats[h.item.category] = cats[h.item.category] || { total: 0, right: 0 };
      c.total++; if (h.correct) c.right++;
    });
    out.strands = Object.entries(cats).map(([name, c]) => {
      const pct = Math.round(c.right / c.total * 100);
      return { name, pct, right: c.right, total: c.total, status: pct >= 80 ? "secure" : pct >= 60 ? "developing" : "beginning" };
    }).sort((a, b) => a.pct - b.pct);
    out.missed = s.history.filter(h => !h.correct);
    const sup = {};
    s.history.forEach(h => (h.item.supports || []).forEach(t => (sup[t] = (sup[t] || 0) + 1)));
    out.supports = Object.entries(sup).sort((a, b) => b[1] - a[1]).map(([t]) => t);
    return out;
  }

  const api = { SUBJECTS, GRADES, START, createSession, nextItem, answer, done, results, scaledScore, percentile, levelFor };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.AtlasEngine = api;
})(typeof window !== "undefined" ? window : this);
