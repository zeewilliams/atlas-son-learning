"""ATLAS — Star Early Literacy bank."""
from common import Bank
import reading_words, reading_passages

FAILS = []


def make_must(B):
    def must(category, skill, diff, stem, answer, distractors, **kw):
        before = dict(B.rejects)
        ok = B.add(category, skill, diff, stem, answer, distractors, **kw)
        if not ok:
            why = [k for k in B.rejects if B.rejects[k] != before[k]]
            FAILS.append((why, category, stem[:70], answer, distractors))
        return ok
    return must


def build():
    B = Bank("reading", "R", seed=1100)
    must = make_must(B)
    reading_words.add_all(B, must)
    reading_passages.add_all(B, must)
    return B
