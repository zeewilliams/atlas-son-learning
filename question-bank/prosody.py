"""Give recorded sentences the tone a teacher would use.

The voice engine reads ".", "?" and "!" with almost the same pitch, so after
recording we reshape the pitch (Praat overlap-add resynthesis, which keeps the
voice natural):
  - exclamation: higher and livelier pitch, a little louder
  - question that should rise: pitch glides up over the end of the sentence
  - statement: unchanged (the voice already falls at the end)
"""
import re
import numpy as np
import parselmouth
from parselmouth.praat import call

YES_NO = re.compile(r"^\W*(is|are|am|was|were|can|could|do|does|did|will|would|should|shall|has|have|had|may|might|must|isn't|aren't|don't|doesn't|didn't|won't|can't)\b", re.I)

def kind(sentence, force_rise=False):
    s = sentence.strip().rstrip("\"”’)' ")
    if s.endswith("!"):
        return "exclaim"
    if s.endswith("?"):
        last = re.split(r"(?<=[.!])\s+", s)[-1]          # the question part only
        return "rise" if force_rise or YES_NO.search(last) else "plain"
    return "plain"

def _reshape(audio, sr, fn):
    snd = parselmouth.Sound(audio.astype(np.float64), sampling_frequency=sr)
    man = call(snd, "To Manipulation", 0.01, 100, 500)
    tier = call(man, "Extract pitch tier")
    n = call(tier, "Get number of points")
    if n < 3:
        return audio
    pts = [(call(tier, "Get time from index", i), call(tier, "Get value at index", i)) for i in range(1, n + 1)]
    t0, t1 = pts[0][0], pts[-1][0]
    med = float(np.median([f for _, f in pts]))
    new = call("Create PitchTier", "new", snd.xmin, snd.xmax)
    for t, f in pts:
        call(new, "Add point", t, fn((t - t0) / max(t1 - t0, 1e-6), f, med))
    call([new, man], "Replace pitch tier")
    out = call(man, "Get resynthesis (overlap-add)").values[0]
    return out.astype(np.float32)

def exclaim(audio, sr, lift=3.0, spread=1.6, gain_db=3.0):
    """Excited: raise the whole sentence, widen the ups and downs, a bit louder."""
    def fn(x, f, med):
        st = 12 * np.log2(f / med) * spread + lift
        return med * 2 ** (st / 12)
    out = _reshape(audio, sr, fn) * 10 ** (gain_db / 20)
    return (np.tanh(out * 1.1) / np.tanh(1.1)).astype(np.float32)   # louder without harsh clipping

def rise(audio, sr, start=0.5, top=9.0):
    """Question: glide up over the last part of the sentence (up to `top` semitones)."""
    def fn(x, f, med):
        if x <= start:
            return f
        k = (x - start) / (1 - start)
        return f * 2 ** (top * k * k / 12)
    out = _reshape(audio, sr, fn)
    peak = float(np.abs(out).max())
    return out * (0.95 / peak) if peak > 0.95 else out

def shape(audio, sr, sentence, force_rise=False):
    k = kind(sentence, force_rise)
    if k == "exclaim":
        return exclaim(audio, sr)
    if k == "rise":
        return rise(audio, sr)
    return audio
