"""Short pauses inside one recording.

Said on its own, a very short sentence ("Listen.", "friend.", a story title) gets a
small odd sound at the end ("Listen-d"). Said together with its neighbour it ends
cleanly, but with almost no pause. So short pieces are recorded together with their
neighbour ("segments" of one recording), the recording is cut at the silent gap
between segments, and a short pause is put there."""
import numpy as np

SEP = " ‖ "              # marks segment boundaries inside one recording's text
PAUSE = 0.35             # seconds of pause added between segments
WINDOW = 0.12            # search this far either side of the estimate
DEEP = -30               # a gap must be at least this quiet (dB)

def _env_db(a, sr, ms=10):
    n = max(1, int(sr * ms / 1000))
    e = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, max(1, len(a) - n), n)])
    return 20 * np.log10(e + 1e-7), n

def voiced_len(audio, sr):
    """Seconds from the first to the last clearly voiced moment."""
    db, hop = _env_db(audio, sr)
    w = np.convolve(db, np.ones(3) / 3, mode="same")
    v = np.where(w > -40)[0]
    return (v[-1] - v[0]) * hop / sr if len(v) > 1 else 0.1

def find_cuts(audio, sr, weights):
    """Where to cut a recording made of len(weights) segments. weights = how long each
    segment lasts when said on its own; the joined recording keeps roughly the same
    proportions. Returns one sample index per boundary, or None where there is no
    clear gap."""
    db, hop = _env_db(audio, sr)
    w = np.convolve(db, np.ones(3) / 3, mode="same")
    voiced = np.where(w > -40)[0]
    if len(voiced) < 5:
        return [None] * (len(weights) - 1)
    s0, s1 = voiced[0], voiced[-1]
    total = float(sum(weights))
    fr = sr / hop
    cuts, acc, prev = [], 0.0, s0
    for k in range(len(weights) - 1):
        acc += weights[k]
        est = s0 + (s1 - s0) * acc / total
        lo = max(int(est - WINDOW * fr), prev + int(0.1 * fr))
        hi = min(int(est + WINDOW * fr), s1 - int(0.1 * fr))
        if hi <= lo:
            cuts.append(None)
            continue
        j = lo + int(np.argmin(w[lo:hi]))
        if w[j] > DEEP:
            cuts.append(None)
            continue
        cuts.append(j * hop + hop // 2)
        prev = j
    return cuts

def with_pauses(audio, sr, cuts, shape_piece):
    """Cut at each found gap, add a pause there, and run shape_piece(audio, i) on each
    piece (i = index of the first segment in that piece)."""
    f = int(sr * 0.01)
    out, start, first = [], 0, 0
    for k, c in enumerate(cuts):
        if c is None:
            continue
        piece = audio[start:c].copy()
        piece[-f:] *= np.linspace(1, 0, f)
        if start:
            piece[:f] *= np.linspace(0, 1, f)
        out += [shape_piece(piece, first), np.zeros(int(sr * PAUSE), dtype=audio.dtype)]
        start, first = c, k + 1
    piece = audio[start:].copy()
    if start:
        piece[:f] *= np.linspace(0, 1, f)
    out.append(shape_piece(piece, first))
    return np.concatenate(out)
