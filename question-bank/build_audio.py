"""Record every question in one natural voice and pack the audio for the app.

Run after build.py:
    pip install kokoro-onnx soundfile
    # model files from https://github.com/thewh1teagle/kokoro-onnx/releases (model-files-v1.0)
    python3 build_audio.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin

Writes ../audio/pNNN-<hash>.mp3 (packs of many short clips) and ../audio/index.json.
Each question's audio is split into sentences; every unique sentence is recorded once
and cached in --cache, so re-running only records new or changed sentences.
"""
import argparse, hashlib, json, os, re, subprocess, sys, tempfile, time
import prosody, pairs

VOICE = "bf_isabella"      # Isabella, British woman
SPEED = 0.78               # the pace chosen from the samples (between "a little slower" and "slower")
LANG = "en-gb"
GAP = 0.30                 # seconds of silence after each sentence
TONE = "v5"                # change to re-record when prosody.py changes
BITRATE = "40k"
PACK_BYTES = 1_000_000
SAMPLE = "Hi! Listen to each question, then choose your answer."
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
TESTS = ["math", "reading", "science", "social_studies"]

# ---------------------------------------------------------------- sentences
ABBREV = re.compile(r"(?:\b(?:St|Dr|Mr|Mrs|Ms|Mt|Jr|Sr)|\b[A-Z]\.[A-Z])\.$")
def sentences(text):
    """Split into sentences the same way for every question so clips are shared."""
    out = []
    for block in re.split(r"\n\s*\n", str(text)):
        block = block.strip()
        if not block:
            continue
        if not re.search(r"[.?!:;][\"”’)]*$", block):
            block += "."                       # titles get a pause after them
        last = 0
        for m in re.finditer(r"([.?!]+[\"”’)]*)(\s+)", block):
            if ABBREV.search(block[:m.start() + 1]):
                continue                       # "St. Augustine", "U.S. flag": not a sentence end
            out.append(block[last:m.start() + len(m.group(1))])
            last = m.end()
        out.append(block[last:])
    parts = [s.strip() for s in out if s.strip()]
    # Very short pieces ("Listen.", "friend.", a title) are recorded together with a
    # neighbour, because said alone the voice adds an odd sound after them. The
    # recording is then cut between them and a short pause is added (pairs.py).
    short = lambda x: len(x.split()) < 3
    ends_q = lambda x: x.rstrip("\"”’) ").endswith("?")
    groups, i = [], 0
    while i < len(parts):
        g = [parts[i]]
        while short(g[-1]) and i + 1 < len(parts):          # "Listen." + next sentence
            i += 1
            g.append(parts[i])
        while (i + 1 < len(parts) and short(parts[i + 1]) and ends_q(g[-1])
               and not parts[i + 1].startswith("Listen")):
            i += 1                                          # "Which word do you hear?" + "friend."
            g.append(parts[i])
        if len(g) == 1 and short(g[0]) and groups:          # a short piece at the very end
            groups[-1].append(g[0])
        else:
            groups.append(g)
        i += 1
    return [pairs.SEP.join(g) for g in groups]

# ---------------------------------------------------------------- what the voice should say
# Phonics sounds, said the way a teacher says them (IPA for the voice engine).
SOUNDS = {"k": "kə", "h": "hə", "s": "sːː", "i": "ˈɪ", "e": "ˈɛ", "n": "nːː", "d": "də",
          "f": "fːː", "r": "ɹːː", "o": "ˈɒ", "g": "ɡə", "sh": "ʃːː", "l": "lːː", "b": "bə",
          "fl": "flə", "m": "mːː", "p": "pə", "t": "tə", "a": "ˈæ", "u": "ˈʌ"}
KEEP_CAPS = {"ABC": "A, B, C"}

def money(m):
    whole, cents = m.group(1), m.group(2)
    d = f"{whole} dollar" + ("" if whole == "1" else "s")
    if cents and int(cents):
        d += f" and {int(cents)} cents"
    return d

def speakable(s):
    s = s.replace(pairs.SEP, " ")
    s = re.sub(r"_{2,}", "blank", s)
    for a, b in (("St.", "Saint"), ("Dr.", "Doctor"), ("Mr.", "Mister"), ("Mrs.", "Missus"), ("Jr.", "Junior"), ("Mt.", "Mount")):
        s = re.sub(r"\b" + re.escape(a) + r"(?=\s|$)", lambda m, b=b: b + ("." if m.end() == len(s) else ""), s)
    s = re.sub(r"\$(\d+)(?:\.(\d\d))?", money, s)
    s = re.sub(r"(\d+)\s*¢", r"\1 cents", s)
    s = re.sub(r"(\d+)\s*°\s*F\b", r"\1 degrees Fahrenheit", s)
    s = re.sub(r"(\d+)\s*°\s*C\b", r"\1 degrees Celsius", s)
    s = s.replace("°", " degrees")
    s = re.sub(r"\b(\d{1,2}):00\b", r"\1 o'clock", s)
    s = re.sub(r"\b(\d{1,2}):(\d\d)\b", r"\1 \2", s)
    s = re.sub(r"\s*\+\s*", " plus ", s)
    s = re.sub(r"\s*=\s*", " equals ", s)
    s = re.sub(r"\s*[−–]\s*(?=\d)", " minus ", s)
    s = s.replace("→", " to ")
    s = re.sub(r"\s*—\s*", ", ", s)
    def caps(m):
        w = m.group(0)
        return KEEP_CAPS.get(w, w.lower() if len(w) > 1 else w)
    s = re.sub(r"\b[A-Z]{2,}\b", caps, s)
    return re.sub(r"\s+", " ", s).strip()

def to_input(tok, s):
    """Return (text_or_phonemes, is_phonemes)."""
    s = speakable(s)
    if not re.search(r"/[a-z]{1,2}/", s):
        return s, False
    toks = []                                   # (is_sound, phonemes)
    for i, part in enumerate(re.split(r"/([a-z]{1,2})/", s)):
        if i % 2:
            toks.append((True, SOUNDS[part]))
        elif part.strip():
            p = part.strip()
            if p[0] in ",.?!;:":
                toks.append((False, p[0] + (" " + tok.phonemize(p[1:].strip(), LANG) if p[1:].strip() else "")))
            else:
                toks.append((False, tok.phonemize(p, LANG)))
    ph = ""
    for j, (snd, x) in enumerate(toks):
        if j:
            ph += ", " if snd and toks[j - 1][0] else " "   # pause only between sounds in a row
        ph += x
    return re.sub(r"\s+", " ", ph).strip(), True

# ---------------------------------------------------------------- main
def main():
    global SPEED
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--voices", required=True)
    ap.add_argument("--cache", default=os.path.join(HERE, ".audio-cache"))
    ap.add_argument("--only-record", action="store_true", help="record clips, skip packing")
    ap.add_argument("--limit", type=int, default=0, help="record at most this many new clips")
    ap.add_argument("--speed", type=float, default=SPEED, help="speaking speed (1.0 = the voice's normal pace)")
    ap.add_argument("--shard", default="0/1", help="record only part i of n (run n copies side by side)")
    ap.add_argument("--partial", action="store_true", help="for testing: pack only questions already recorded")
    a = ap.parse_args()
    SPEED = a.speed
    os.makedirs(a.cache, exist_ok=True)

    items = []
    for t in TESTS:
        items += json.load(open(os.path.join(ROOT, "data", f"{t}.json")))["items"]
    # Each entry: (question id, [(sentence, tone)]). In end-punctuation questions every
    # question rises, so the child hears the difference between ? ! and .
    # Each entry: (question id, [(recording text, force_rise)]). Segments of one
    # recording are separated by pairs.SEP.
    def units(it):
        force = it.get("skill") == "end-punctuation"
        return [(u, force) for u in sentences(it["audio"])]
    plan = [("_sample", [(u, False) for u in sentences(SAMPLE)])] + [(it["id"], units(it)) for it in items]
    tones = lambda st: ",".join(prosody.kind(g, force_rise=st[1]) for g in st[0].split(pairs.SEP))
    key = lambda st: hashlib.sha1(f"{VOICE}|{SPEED}|{TONE}|{tones(st)}|{st[0]}|{speakable(st[0])}".encode()).hexdigest()[:16]
    uniq = {}
    for _, ss in plan:
        for s in ss:
            uniq.setdefault(key(s), s)
    si, sn = map(int, a.shard.split("/"))
    todo = [(k, s) for k, s in uniq.items() if not os.path.exists(os.path.join(a.cache, k + ".mp3"))]
    mine = [(k, s) for k, s in todo if int(k, 16) % sn == si]
    print(f"{len(plan) - 1} questions, {len(uniq)} unique sentences, {len(todo)} to record", flush=True)

    if todo and not a.partial:
        import numpy as np, soundfile as sf
        from kokoro_onnx import Kokoro
        kk = Kokoro(a.model, a.voices)
        t0, done = time.time(), 0
        gaps_ok, gaps_missed = 0, []
        def alone(seg):
            t, isp = to_input(kk.tokenizer, seg)
            x, r = kk.create(t, voice=VOICE, speed=SPEED, lang=LANG, is_phonemes=isp)
            return pairs.voiced_len(x, r)
        for k, s in mine[: a.limit or None]:
            if os.path.exists(os.path.join(a.cache, k + ".mp3")):
                continue
            segs = s[0].split(pairs.SEP)
            text, is_ph = to_input(kk.tokenizer, " ".join(segs))
            audio, sr = kk.create(text, voice=VOICE, speed=SPEED, lang=LANG, is_phonemes=is_ph)
            cuts = pairs.find_cuts(audio, sr, [alone(g) for g in segs]) if len(segs) > 1 else []
            if cuts:
                edges = [0] + [c for c in cuts if c is not None] + [len(audio)]
                with open(os.path.join(a.cache, f"cuts-{si}.jsonl"), "a") as qa:
                    qa.write(json.dumps({"unit": s[0], "cuts": [None if c is None else round(c / sr, 2) for c in cuts],
                                         "pieces": [round((edges[i + 1] - edges[i]) / sr, 2) for i in range(len(edges) - 1)]}) + "\n")
            gaps_ok += sum(c is not None for c in cuts)
            gaps_missed += [s[0] for c in cuts if c is None]
            found = [k + 1 for k, c in enumerate(cuts) if c is not None]
            def shape_piece(piece, first):
                last = min([b for b in found if b > first] + [len(segs)])
                return prosody.shape(piece, sr, " ".join(segs[first:last]), force_rise=s[1])
            audio = pairs.with_pauses(audio, sr, cuts, shape_piece)
            audio = np.concatenate([audio, np.zeros(int(sr * GAP), dtype=audio.dtype)])
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
                wav = f.name
            sf.write(wav, audio, sr)
            tmp = os.path.join(a.cache, k + ".part.mp3")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", "24000",
                            "-codec:a", "libmp3lame", "-b:a", BITRATE, "-write_xing", "0",
                            "-id3v2_version", "0", "-write_id3v1", "0", "-f", "mp3", tmp], check=True)
            os.replace(tmp, os.path.join(a.cache, k + ".mp3"))
            os.remove(wav)
            done += 1
            if done % 25 == 0:
                rate = (time.time() - t0) / done
                print(f"  {done}/{len(mine)} recorded, ~{rate * (len(mine) - done) / 60:.0f} min left", flush=True)
        print(f"recorded {done} clips in {(time.time() - t0) / 60:.1f} min", flush=True)
        if gaps_ok or gaps_missed:
            print(f"pauses between short pieces: added {gaps_ok}, no clear gap {len(gaps_missed)} {gaps_missed[:5]}", flush=True)
        if done < len(todo) or sn > 1:
            return
    if a.only_record:
        return

    # Pack clips in question order so one question's sentences usually share a pack.
    out_dir = os.path.join(ROOT, "audio")
    os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        if f.endswith(".mp3") or f == "index.json":
            os.remove(os.path.join(out_dir, f))
    where, packs, buf = {}, [], bytearray()
    def flush():
        if not buf:
            return
        name = f"p{len(packs):03d}-{hashlib.sha1(bytes(buf)).hexdigest()[:8]}.mp3"
        open(os.path.join(out_dir, name), "wb").write(bytes(buf))
        packs.append(name)
        buf.clear()
    have = lambda ss: all(os.path.exists(os.path.join(a.cache, key(s) + ".mp3")) for s in ss)
    if a.partial:
        plan = [(q, ss) for q, ss in plan if have(ss)]
    for _, ss in plan:
        for s in ss:
            k = key(s)
            if k in where:
                continue
            data = open(os.path.join(a.cache, k + ".mp3"), "rb").read()
            if len(buf) + len(data) > PACK_BYTES:
                flush()
            where[k] = [len(packs), len(buf), len(data)]
            buf.extend(data)
    flush()
    index = {"voice": "Isabella", "speed": SPEED, "packs": packs,
             "items": {qid: [where[key(s)] for s in ss] for qid, ss in plan}}
    json.dump(index, open(os.path.join(out_dir, "index.json"), "w"), separators=(",", ":"))
    total = sum(os.path.getsize(os.path.join(out_dir, p)) for p in packs)
    print(f"packed {len(where)} clips into {len(packs)} files, {total / 1e6:.1f} MB", flush=True)

if __name__ == "__main__":
    main()
