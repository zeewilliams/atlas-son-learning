"""Item builder + validator shared by all four banks."""
import random, re, hashlib, json

GRADE_BANDS = [(0, 39, "K"), (40, 69, "1"), (70, 100, "2")]


def grade_for(d):
    for lo, hi, g in GRADE_BANDS:
        if lo <= d <= hi:
            return g
    return "2"


def norm(s):
    return re.sub(r"\s+", " ", str(s).strip().lower())


def appears(choice, visible, visible_nostem=None):
    """Is this choice shown on screen (whole-word / whole-token match)?
    Trailing sentence punctuation is ignored. Pure-symbol choices (. ? !) are
    checked only against the passage/problem, since stems end in '?'."""
    c = norm(choice)
    c = re.sub(r"[.!?]+$", "", c).strip() if re.search(r"[a-z0-9]", c) else c
    if not c:
        return False
    if re.search(r"[a-z0-9]", c):
        pat = r"(?<![a-z0-9])" + re.escape(c) + r"(?![a-z0-9])"
        return re.search(pat, visible) is not None
    if re.fullmatch(r"[.?!,]", c):
        return c in (visible_nostem or "")
    return c in visible  # emoji / symbols


def exact(s):
    return re.sub(r"\s+", " ", str(s).strip())


_SING = {"inches": "inch", "centimeters": "centimeter", "feet": "foot", "years": "year", "grams": "gram",
         "dollars": "dollar", "days": "day", "blocks": "block", "hours": "hour", "seconds": "second", "weeks": "week", "cents": "cent"}


def singular(s):
    return re.sub(r"(?<![\d.,])1 (inches|centimeters|feet|years|grams|dollars|days|blocks|hours|seconds|weeks|cents)\b",
                  lambda m: "1 " + _SING[m.group(1)], s)


class Bank:
    def __init__(self, test, prefix, seed):
        self.test, self.prefix = test, prefix
        self.rng = random.Random(seed)
        self.items, self.keys = [], set()
        self.rejects = {"dup": 0, "giveaway": 0, "choices": 0}

    def _key(self, d):
        img = d.get("image") or {}
        h = hashlib.md5((img.get("data") or "").encode()).hexdigest()[:10] if img else ""
        return (norm(d.get("passage") or ""), norm(d["stem"]), norm(d.get("problem") or ""), norm(d["answer"]), h)

    def add(self, category, skill, diff, stem, answer, distractors, problem="", passage=None,
            audio=None, image=None, emoji=None, supports=None, audio_required=False, explain=None,
            fixed_order=False):
        answer = singular(str(answer))
        distractors = [singular(str(x)) for x in distractors]
        choices = [answer] + distractors
        if len(choices) != 4 or len({exact(c) for c in choices}) != 4 or any(not norm(c) for c in choices):
            self.rejects["choices"] += 1
            return False
        visible = norm(" ".join([passage or "", stem, problem or ""]))
        vns = norm(" ".join([passage or "", problem or ""]))
        if appears(answer, visible, vns) and not any(appears(x, visible, vns) for x in distractors):
            self.rejects["giveaway"] += 1
            return False
        if emoji:
            image = {"kind": "emoji", "data": emoji}
        elif image:
            image = {"kind": "svg", "data": image}
        d = {"category": category, "skill": skill, "difficulty": int(diff), "stem": stem,
             "problem": problem or "", "answer": answer, "image": image, "passage": passage}
        k = self._key(d)
        if k in self.keys:
            self.rejects["dup"] += 1
            return False
        self.keys.add(k)
        if fixed_order:
            choices.sort()
        else:
            self.rng.shuffle(choices)
        if audio is None:
            parts = []
            if passage:
                parts.append(passage)
            parts.append(stem)
            if problem and not re.search(r"[\u2190-\u2BFF\U0001F000-\U0001FFFF]", problem):
                parts.append(problem.replace("___", "blank").replace("__", "blank"))
            audio = " ".join(parts)
        item = {
            "id": None, "test": self.test, "category": category, "skill": skill,
            "difficulty": int(diff), "grade": grade_for(int(diff)),
            "passage": passage, "stem": stem, "problem": problem or "",
            "image": image, "choices": choices, "answer": answer,
            "audio": audio, "audioRequired": bool(audio_required),
            "supports": supports or [], "explain": explain or "",
        }
        self.items.append(item)
        return True

    def fill(self, gen, n, tries=None):
        """Call gen(rng) -> dict of add() kwargs (or None) until n new items land."""
        added, attempts = 0, 0
        tries = tries or n * 40
        while added < n and attempts < tries:
            attempts += 1
            kw = gen(self.rng)
            if kw and self.add(**kw):
                added += 1
        return added

    def finalize(self):
        cats = {}
        for it in self.items:
            code = "".join(w[0] for w in re.findall(r"[A-Za-z]+", it["category"]))[:3].upper()
            cats[code] = cats.get(code, 0) + 1
            it["id"] = f"{self.prefix}-{code}-{cats[code]:03d}"
        return self.items


def num_distractors(ans, cands, rng, lo=0, hi=None, n=3):
    out = []
    for c in cands:
        if c is None:
            continue
        c = int(c)
        if c != ans and c >= lo and (hi is None or c <= hi) and c not in out:
            out.append(c)
        if len(out) == n:
            break
    pool = [ans + d for d in (1, -1, 2, -2, 10, -10, 3, -3, 5, -5, 4, -4)]
    rng.shuffle(pool)
    for c in pool:
        if len(out) == n:
            break
        if c != ans and c >= lo and (hi is None or c <= hi) and c not in out:
            out.append(c)
    return out[:n]


def validate(items, resources):
    """Hard checks. Returns list of problems (empty = pass)."""
    probs = []
    seen = set()
    for it in items:
        ch = it["choices"]
        if len(ch) != 4 or len({exact(c) for c in ch}) != 4:
            probs.append((it["id"], "choices not 4 unique"))
        if it["answer"] not in ch:
            probs.append((it["id"], "answer not in choices"))
        visible = norm(" ".join([it.get("passage") or "", it["stem"], it["problem"]]))
        vns = norm(" ".join([it.get("passage") or "", it["problem"]]))
        others = [c for c in ch if c != it["answer"]]
        if appears(it["answer"], visible, vns) and not any(appears(c, visible, vns) for c in others):
            probs.append((it["id"], "GIVEAWAY: answer shown on screen"))
        if it["skill"] not in resources:
            probs.append((it["id"], f"no resource for skill {it['skill']}"))
        if not (0 <= it["difficulty"] <= 100):
            probs.append((it["id"], "difficulty out of range"))
        k = (norm(it.get("passage") or ""), norm(it["stem"]), norm(it["problem"]), norm(it["answer"]),
             hashlib.md5(((it["image"] or {}).get("data", "")).encode()).hexdigest())
        if k in seen:
            probs.append((it["id"], "duplicate"))
        seen.add(k)
    return probs


def report(name, items):
    from collections import Counter
    cat = Counter(i["category"] for i in items)
    gr = Counter(i["grade"] for i in items)
    sk = Counter(i["skill"] for i in items)
    pics = sum(1 for i in items if i["image"])
    longest = 0
    for i in items:
        L = [len(c) for c in i["choices"]]
        if len(i["answer"]) == max(L) and L.count(max(L)) == 1:
            longest += 1
    lines = [f"== {name}: {len(items)} items | pictures {pics} | grade K/1/2 = "
             f"{gr.get('K', 0)}/{gr.get('1', 0)}/{gr.get('2', 0)} | answer-is-longest {longest * 100 // max(1, len(items))}%"]
    for c, n in sorted(cat.items(), key=lambda x: -x[1]):
        lines.append(f"   {n:4d}  {c}")
    lines.append(f"   skills: {len(sk)} distinct; most-used: " + ", ".join(f"{s}({n})" for s, n in sk.most_common(6)))
    return "\n".join(lines)
