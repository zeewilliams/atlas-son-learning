"""ATLAS — Social Studies bank (Florida K-2 strands; builds math and reading too)."""
from common import Bank
from reading_bank import make_must
import social_data, social_content


def build():
    B = Bank("social_studies", "SS", seed=4400)
    must = make_must(B)
    social_data.add_all(B)
    social_content.add_all(B, must)
    return B
