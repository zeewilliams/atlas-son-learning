"""ATLAS — Science bank (Florida K-2 strands; builds math and reading too)."""
from common import Bank
from reading_bank import make_must, FAILS
import science_data, science_content


def build():
    B = Bank("science", "S", seed=3300)
    must = make_must(B)
    science_data.add_all(B)
    science_content.add_all(B, must)
    return B
