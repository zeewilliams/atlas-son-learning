"""Build all ATLAS question banks, validate, and write JSON."""
import json, os, sys, time
import math_bank, reading_bank, science_bank, social_bank, resources
from common import validate, report

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
os.makedirs(OUT, exist_ok=True)
RES = resources.build_all()
total, bad = 0, 0
summary = []
for test, mod, fname in [("math", math_bank, "math.json"), ("reading", reading_bank, "reading.json"),
                         ("science", science_bank, "science.json"), ("social_studies", social_bank, "social_studies.json")]:
    B = mod.build()
    items = B.finalize()
    probs = validate(items, RES[test])
    bad += len(probs)
    for p in probs[:20]:
        print("  PROBLEM", p)
    for it in items:
        it["resources"] = RES[test][it["skill"]]
    meta = {"test": test, "count": len(items), "built": time.strftime("%Y-%m-%d"),
            "categories": sorted({i["category"] for i in items}),
            "schema": "id, test, category, skill, difficulty (0-100), grade (K/1/2), passage, stem, problem, image {kind: svg|emoji, data}, choices[4], answer, audio, audioRequired, supports[], explain, resources {label, khan, youtube, pbs?}"}
    with open(os.path.join(OUT, fname), "w") as f:
        json.dump({"meta": meta, "items": items}, f, ensure_ascii=False, indent=1)
    r = report(test.upper(), items)
    print(r)
    summary.append(r)
    total += len(items)
with open(os.path.join(OUT, "resources.json"), "w") as f:
    json.dump(RES, f, ensure_ascii=False, indent=1)
print(f"\nTOTAL {total} items, {bad} validation problems")
sys.exit(1 if bad else 0)
