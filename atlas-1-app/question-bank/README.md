# Question bank source

`python3 build.py` writes `../data/*.json` and checks every question.

- `common.py` — question builder and validator (no giveaways, no duplicates, 4 unique choices)
- `svg.py` — colored picture engine (counters, ten frames, base-ten blocks, clocks, coins, rulers, graphs, maps, timelines, life cycles…)
- `math_bank.py` — Math
- `reading_words.py`, `reading_passages.py`, `reading_bank.py` — Reading
- `science_data.py`, `science_content.py`, `science_bank.py` — Science
- `social_data.py`, `social_content.py`, `social_bank.py` — Social Studies
- `resources.py` — teaching links for every skill
- `build.py` — builds all four, validates, writes JSON
- `build_audio.py` — records every question in Isabella's voice (Kokoro) and packs the audio into `../audio/`. Run it after `build.py`; it only records sentences that are new or changed. Its usage notes are at the top of the file.

Generated items use a fixed random seed, so the same code always produces the same questions.
After changing questions, bump `VERSION` in `../sw.js` so installed copies pick up the new files.
