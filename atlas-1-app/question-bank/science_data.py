"""ATLAS Science — generated items that build MATH (graphs, thermometers, rulers, data tables)."""
import svg as S
from common import num_distractors

NOS, ES, PS, LS = "Nature of Science", "Earth & Space Science", "Physical Science", "Life Science"
MATH = "math:data-and-measurement"


def add_all(B):
    # ---------------------------------------------------------- plant growth bar graphs (Life, 12)
    PLANTS = ["Bean Plant", "Sunflower", "Pea Plant", "Tomato Plant"]

    def growth(r):
        name = r.choice(PLANTS)
        start = r.randint(1, 4)
        vals = [start]
        for _ in range(3):
            vals.append(vals[-1] + r.randint(1, 4))
        weeks = ["Wk 1", "Wk 2", "Wk 3", "Wk 4"]
        img = S.bar_graph(f"{name} Height (cm)", weeks, vals, colors=[S.GREEN] * 4, step=2 if vals[-1] > 10 else 1, ylabel="centimeters")
        k = r.choice(["read", "grow", "grow2", "which"])
        if k == "read":
            i = r.randrange(4)
            return dict(category=LS, skill="plant-growth-data", diff=50, stem=f"Look at the graph. How tall was the {name.lower()} in Week {i + 1}?",
                        answer=f"{vals[i]} cm", distractors=[f"{x} cm" for x in num_distractors(vals[i], [vals[i] + 1, vals[i] - 1, i + 1], r, lo=1)],
                        image=img, supports=[MATH], explain=f"Find the Week {i + 1} bar and read across: {vals[i]} cm.")
        if k == "grow":
            g = vals[3] - vals[0]
            return dict(category=LS, skill="plant-growth-data", diff=72, stem=f"How many centimeters did the {name.lower()} grow from Week 1 to Week 4?",
                        answer=f"{g} cm", distractors=[f"{x} cm" for x in num_distractors(g, [vals[3], vals[3] + vals[0], g + 1], r, lo=1)],
                        image=img, supports=[MATH], explain=f"Week 4 ({vals[3]}) − Week 1 ({vals[0]}) = {g} cm.")
        if k == "grow2":
            diffs = [vals[i + 1] - vals[i] for i in range(3)]
            m = max(diffs)
            if diffs.count(m) > 1:
                return None
            w = diffs.index(m)
            ans = f"from Week {w + 1} to Week {w + 2}"
            ds = [f"from Week {i + 1} to Week {i + 2}" for i in range(3) if i != w] + ["It grew the same every week"]
            return dict(category=LS, skill="plant-growth-data", diff=80, stem=f"Between which two weeks did the {name.lower()} grow the MOST?",
                        answer=ans, distractors=ds, image=img, supports=[MATH],
                        explain=f"Find the biggest jump between bars: {m} cm from Week {w + 1} to Week {w + 2}.")
        return dict(category=LS, skill="plant-growth-data", diff=52, stem="What does the graph show about the plant?",
                    answer="It grew taller every week.", distractors=["It got shorter every week.", "It stayed the same height.", "It died in Week 2."],
                    image=img, supports=[MATH], explain="Each bar is taller than the one before.")
    B.fill(growth, 15)

    # ---------------------------------------------------------- rainfall bar graphs (Earth, 14)
    MONTHS = [["Jan", "Feb", "Mar", "Apr"], ["May", "Jun", "Jul", "Aug"], ["Sep", "Oct", "Nov", "Dec"]]

    def rain(r):
        ms = r.choice(MONTHS)
        vals = r.sample(range(1, 10), 4)
        img = S.bar_graph("Rainfall (inches)", ms, vals, colors=[S.BLUE, S.TEAL, S.BLUE, S.TEAL], ylabel="inches")
        i, j = r.sample(range(4), 2)
        k = r.choice(["most", "least", "diff", "total", "read"])
        if k in ("most", "least"):
            v = max(vals) if k == "most" else min(vals)
            ans = ms[vals.index(v)]
            return dict(category=ES, skill="weather-data", diff=48, stem=f"Which month had the {k} rain?", answer=ans,
                        distractors=[m for m in ms if m != ans], image=img, supports=[MATH],
                        explain=f"The {'tallest' if k == 'most' else 'shortest'} bar is {ans}.")
        if k == "diff":
            a, b = (i, j) if vals[i] > vals[j] else (j, i)
            d = vals[a] - vals[b]
            return dict(category=ES, skill="weather-data", diff=68, stem=f"How many more inches of rain fell in {ms[a]} than in {ms[b]}?",
                        answer=f"{d} inches", distractors=[f"{x} inches" for x in num_distractors(d, [vals[a] + vals[b], vals[a], vals[b]], r, lo=1)],
                        image=img, supports=[MATH], explain=f"{vals[a]} − {vals[b]} = {d} inches.")
        if k == "total":
            t = vals[i] + vals[j]
            return dict(category=ES, skill="weather-data", diff=64, stem=f"How many inches of rain fell in {ms[i]} and {ms[j]} together?",
                        answer=f"{t} inches", distractors=[f"{x} inches" for x in num_distractors(t, [abs(vals[i] - vals[j]), t + 1, t - 1], r, lo=1)],
                        image=img, supports=[MATH], explain=f"{vals[i]} + {vals[j]} = {t} inches.")
        return dict(category=ES, skill="weather-data", diff=46, stem=f"How many inches of rain fell in {ms[i]}?",
                    answer=f"{vals[i]} inches", distractors=[f"{x} inches" for x in num_distractors(vals[i], [vals[i] + 1, vals[i] - 1, vals[j]], r, lo=1)],
                    image=img, supports=[MATH], explain=f"Read the top of the {ms[i]} bar: {vals[i]}.")
    B.fill(rain, 16)

    # ---------------------------------------------------------- thermometers (Earth, 16)
    def thermo(r):
        k = r.choice(["read10", "read5", "read2", "compare", "freeze"])
        if k == "freeze":
            t = r.choice([20, 25, 30, 35, 40, 45, 50, 28, 32])
            if t == 32:
                return None
            ans = "Yes, it is at or below freezing (32°F)." if t <= 32 else "No, it is warmer than freezing (32°F)."
            ds = ["No, it is warmer than freezing (32°F)." if t <= 32 else "Yes, it is at or below freezing (32°F).",
                  "Water only freezes at 100°F.", "Water can never freeze outside."]
            return dict(category=ES, skill="thermometers", diff=78, stem="Water freezes at 32°F. Will a puddle freeze at the temperature shown?",
                        answer=ans, distractors=ds, image=S.thermometer(t), supports=[MATH],
                        explain=f"The thermometer shows {t}°F. {'That is 32 or colder, so it can freeze.' if t <= 32 else 'That is warmer than 32, so it will not freeze.'}")
        if k == "compare":
            a = r.choice(range(40, 81, 10))
            b = a + r.choice([10, 20, 30])
            if b > 110:
                return None
            img = S.panels([S.thermometer(a), S.thermometer(b)], labels=["Morning", "Afternoon"], pw=150, ph=230)
            d = b - a
            return dict(category=ES, skill="thermometers", diff=72, stem="How many degrees warmer was it in the afternoon than in the morning?",
                        answer=f"{d}°F", distractors=[f"{x}°F" for x in num_distractors(d, [a, b, a + b], r, lo=1)],
                        image=img, supports=[MATH], explain=f"Afternoon {b}°F − morning {a}°F = {d} degrees.")
        if k == "read10":
            t = r.choice(range(20, 101, 10))
            ds = [t + 10, t - 10, t + 5]
            d = 44
        elif k == "read5":
            t = r.choice(range(25, 100, 10))
            ds = [t + 5, t - 5, t + 10]
            d = 58
        else:
            t = r.choice([x for x in range(22, 100, 2) if x % 10 not in (0, 5)])
            ds = [t + 2, t - 2, t + 10, (t // 10) * 10 + 5]
            d = 74
        img = S.thermometer(t, step=10)
        return dict(category=ES, skill="thermometers", diff=d, stem="What temperature does the thermometer show?", answer=f"{t}°F",
                    distractors=[f"{x}°F" for x in num_distractors(t, ds, r, lo=0)], image=img, supports=[MATH],
                    explain="Each long line is 10 degrees; the short line between is 5. " + (f"Count up by 1s on the small marks to {t}." if k == "read2" else f"The red line stops at {t}°F."))
    B.fill(thermo, 19)

    # ---------------------------------------------------------- bug tally / bird pictographs (Life, 8 + 8)
    def bugs(r):
        cats = ["ants", "beetles", "ladybugs", "spiders"] if r.random() < .5 else ["bees", "butterflies", "ants"]
        cats = cats[:3]
        counts = r.sample(range(3, 15), 3)
        i, j = r.sample(range(3), 2)
        img = S.tally_chart("Bugs We Found", cats, counts)
        if r.random() < .5:
            a, b = (i, j) if counts[i] > counts[j] else (j, i)
            d = counts[a] - counts[b]
            return dict(category=LS, skill="animal-data", diff=66, stem=f"How many more {cats[a]} than {cats[b]} did the class find?",
                        answer=d, distractors=num_distractors(d, [counts[a] + counts[b], counts[a], counts[b]], r, lo=1), image=img, supports=[MATH],
                        explain=f"Count tallies by 5s. {cats[a]}: {counts[a]}, {cats[b]}: {counts[b]}. {counts[a]} − {counts[b]} = {d}.")
        t = sum(counts)
        return dict(category=LS, skill="animal-data", diff=70, stem="How many bugs did the class find in all?", answer=t,
                    distractors=num_distractors(t, [t - 1, t + 5, max(counts)], r, lo=1), image=img, supports=[MATH],
                    explain=f"{counts[0]} + {counts[1]} + {counts[2]} = {t}.")
    B.fill(bugs, 8)

    def birds(r):
        cats = ["robins", "blue jays", "cardinals"]
        key = r.choice([2, 2, 5])
        counts = [r.randint(1, 5) * key for _ in cats]
        if len(set(counts)) < 3:
            return None
        i = r.randrange(3)
        img = S.pictograph("Birds at Our Feeder", cats, counts, "🐦", key)
        if r.random() < .55:
            return dict(category=LS, skill="animal-data", diff=74, stem=f"How many {cats[i]} came to the feeder? Use the key.",
                        answer=counts[i], distractors=num_distractors(counts[i], [counts[i] // key, counts[i] + key, counts[i] - 1], r, lo=1),
                        image=img, supports=[MATH], explain=f"Each bird picture = {key}. {counts[i] // key} pictures → {counts[i]}.")
        t = sum(counts)
        return dict(category=LS, skill="animal-data", diff=80, stem="How many birds came to the feeder in all? Use the key.",
                    answer=t, distractors=num_distractors(t, [t // key, t + key, t - key], r, lo=1), image=img, supports=[MATH],
                    explain=f"Count by {key}s for each picture: {counts[0]} + {counts[1]} + {counts[2]} = {t}.")
    B.fill(birds, 8)

    # ---------------------------------------------------------- legs math (Life, 12)
    LEGS = {"spider": 8, "ant": 6, "beetle": 6, "bee": 6, "bird": 2, "dog": 4, "cat": 4, "octopus": 8, "chicken": 2, "horse": 4}

    def legs(r):
        if r.random() < .5:
            a = r.choice(list(LEGS))
            n = r.randint(2, 4)
            t = n * LEGS[a]
            return dict(category=LS, skill="animal-bodies", diff=72, stem=f"A {a} has {LEGS[a]} legs. How many legs do {n} {a}s have in all?",
                        answer=t, distractors=num_distractors(t, [n + LEGS[a], t + LEGS[a], t - LEGS[a]], r, lo=1), supports=[MATH],
                        explain=f"{' + '.join([str(LEGS[a])] * n)} = {t}.")
        a, b = r.sample(["spider", "ant", "bird", "dog", "beetle", "chicken"], 2)
        t = LEGS[a] + LEGS[b]
        return dict(category=LS, skill="animal-bodies", diff=70, stem=f"How many legs do one {a} and one {b} have together?",
                    answer=t, distractors=num_distractors(t, [abs(LEGS[a] - LEGS[b]) or 1, t + 2, t - 2], r, lo=1), supports=[MATH],
                    explain=f"A {a} has {LEGS[a]} legs and a {b} has {LEGS[b]}. {LEGS[a]} + {LEGS[b]} = {t}.")
    B.fill(legs, 12)

    # ---------------------------------------------------------- rulers with science objects (NoS, 8)
    def measure(r):
        unit = r.choice(["in", "cm"])
        objk = r.choice(["worm", "caterpillar", "leaf", "stick"])
        L = r.randint(2, 7) if unit == "in" else r.randint(4, 13)
        word = "inches" if unit == "in" else "centimeters"
        return dict(category=NOS, skill="measuring-tools", diff=52, stem=f"A scientist measured this {objk}. How long is it?",
                    answer=f"{L} {word}", distractors=[f"{x} {word}" for x in num_distractors(L, [L + 1, L - 1, L + 2], r, lo=1)],
                    image=S.ruler(L, unit, objk, L, 0), supports=[MATH], explain=f"It starts at 0 and ends at {L}: {L} {word}.")
    B.fill(measure, 8)

    # ---------------------------------------------------------- ramp & roll experiment tables (Physical, 14)
    def ramp(r):
        h = [1, 2, 3]
        base = r.randint(3, 8)
        dist = [base, base + r.randint(3, 6), 0]
        dist[2] = dist[1] + r.randint(3, 6)
        car = r.choice(["toy car", "marble", "ball", "toy truck"])
        prob = "Ramp height    Distance rolled\n" + "\n".join(
            f"{(str(x) + ' block' + ('s' if x > 1 else '')):<15}{d} feet" for x, d in zip(h, dist))
        k = r.choice(["far", "diff", "pattern", "predict"])
        if k == "far":
            return dict(category=PS, skill="force-and-motion", diff=58, stem=f"Look at the table. Which ramp made the {car} roll the FARTHEST?",
                        problem=prob, answer="3 blocks", distractors=["1 block", "2 blocks", "They all rolled the same"], supports=[MATH],
                        audio=f"Look at the table. Which ramp made the {car} roll the farthest?", explain="The highest ramp gave the longest roll.")
        if k == "diff":
            d = dist[2] - dist[0]
            return dict(category=PS, skill="force-and-motion", diff=74, stem=f"How much farther did the {car} roll from the 3-block ramp than from the 1-block ramp?",
                        problem=prob, answer=f"{d} feet", distractors=[f"{x} feet" for x in num_distractors(d, [dist[2] + dist[0], dist[2], dist[1]], r, lo=1)],
                        supports=[MATH], audio=f"How much farther did the {car} roll from the 3 block ramp than from the 1 block ramp?",
                        explain=f"{dist[2]} − {dist[0]} = {d} feet.")
        if k == "pattern":
            return dict(category=PS, skill="force-and-motion", diff=70, stem="What pattern does the table show?", problem=prob,
                        answer="The higher the ramp, the farther it rolled.", distractors=["The higher the ramp, the shorter it rolled.", "Ramp height did not matter.", "It only rolled on the lowest ramp."],
                        supports=[MATH], audio="Look at the table. What pattern does it show?", explain=f"{dist[0]} → {dist[1]} → {dist[2]}: higher ramps, longer rolls.")
        return dict(category=PS, skill="force-and-motion", diff=78, stem=f"If the ramp were 4 blocks high, how far would the {car} MOST likely roll?",
                    problem=prob, answer=f"more than {dist[2]} feet", distractors=[f"less than {dist[0]} feet", f"exactly {dist[1]} feet", "0 feet"],
                    supports=[MATH], audio=f"If the ramp were 4 blocks high, how far would the {car} most likely roll?",
                    explain="The pattern says higher ramps make longer rolls, so 4 blocks should roll farther than 3.")
    B.fill(ramp, 14)

    # ---------------------------------------------------------- sink/float data (Physical, 8)
    OBJS = [("rock", "sank"), ("penny", "sank"), ("key", "sank"), ("marble", "sank"), ("nail", "sank"),
            ("cork", "floated"), ("leaf", "floated"), ("rubber duck", "floated"), ("craft stick", "floated"), ("sponge", "floated"), ("ping-pong ball", "floated")]

    def sinkfloat(r):
        pick = r.sample(OBJS, 6)
        prob = "Object          Result\n" + "\n".join(f"{o:<15} {res}" for o, res in pick)
        nf = sum(1 for _, x in pick if x == "floated")
        ns = 6 - nf
        if nf in (0, 6) or nf == ns:
            return None
        k = r.choice(["float", "sink", "more"])
        if k == "float":
            return dict(category=PS, skill="sink-and-float", diff=50, stem="Look at the table. How many objects floated?", problem=prob,
                        answer=nf, distractors=num_distractors(nf, [ns, 6, nf + 1], r, lo=0, hi=6), supports=[MATH],
                        audio="Look at the table. How many objects floated?", explain=f"Count the word floated: {nf}.")
        if k == "sink":
            return dict(category=PS, skill="sink-and-float", diff=50, stem="Look at the table. How many objects sank?", problem=prob,
                        answer=ns, distractors=num_distractors(ns, [nf, 6, ns + 1], r, lo=0, hi=6), supports=[MATH],
                        audio="Look at the table. How many objects sank?", explain=f"Count the word sank: {ns}.")
        more = "floated" if nf > ns else "sank"
        return dict(category=PS, skill="sink-and-float", diff=62, stem="Did more objects sink or float? How many more?", problem=prob,
                    answer=f"{abs(nf - ns)} more {more}", distractors=[f"{abs(nf - ns)} more {'sank' if more == 'floated' else 'floated'}", f"{max(nf, ns)} more {more}", "They were equal"],
                    supports=[MATH], audio="Look at the table. Did more objects sink or float? How many more?",
                    explain=f"Floated {nf}, sank {ns}. {max(nf, ns)} − {min(nf, ns)} = {abs(nf - ns)}.")
    B.fill(sinkfloat, 8)

    # ---------------------------------------------------------- balance / mass (Physical, 10)
    def mass(r):
        a, b = r.sample(range(3, 20), 2)
        x, y = r.sample(["apple", "orange", "rock", "toy car", "shell", "pinecone", "potato", "block"], 2)
        if r.random() < .5:
            big = x if a > b else y
            return dict(category=PS, skill="measuring-mass", diff=56,
                        stem=f"On a balance, the {x} weighs the same as {a} gram cubes. The {y} weighs the same as {b} gram cubes. Which is heavier?",
                        answer=f"the {big}", distractors=[f"the {y if big == x else x}", "They weigh the same", "You cannot tell"], supports=[MATH],
                        explain=f"{max(a, b)} cubes is more than {min(a, b)} cubes, so the {big} is heavier.")
        d = abs(a - b)
        big, small = (x, y) if a > b else (y, x)
        return dict(category=PS, skill="measuring-mass", diff=72,
                    stem=f"The {x} balances {a} gram cubes. The {y} balances {b} gram cubes. How many grams heavier is the {big} than the {small}?",
                    answer=f"{d} grams", distractors=[f"{v} grams" for v in num_distractors(d, [a + b, max(a, b), d + 1], r, lo=1)], supports=[MATH],
                    explain=f"{max(a, b)} − {min(a, b)} = {d} grams.")
    B.fill(mass, 10)

    # ---------------------------------------------------------- weather scenes (Earth, 8)
    for kind, ans, ds, wear in [("sunny", "sunny", ["rainy", "snowy", "windy"], "sunglasses and a hat"), ("rainy", "rainy", ["sunny", "snowy", "windy"], "a raincoat and boots"),
                                ("snowy", "snowy", ["sunny", "rainy", "foggy"], "a heavy coat and mittens"), ("windy", "windy", ["snowy", "rainy", "foggy"], "a jacket that zips")]:
        B.add(ES, "weather", 22, "What is the weather in the picture?", ans, ds, image=S.sky_scene(kind), explain=f"The picture shows {ans} weather.")
        other = {"sunny": ["a raincoat and boots", "a heavy coat and mittens", "a snowsuit"], "rainy": ["sunglasses and sandals", "a swimsuit", "a heavy coat and mittens"],
                 "snowy": ["shorts and sandals", "a swimsuit", "sunglasses and flip-flops"], "windy": ["a swimsuit", "flip-flops and shorts", "a snowsuit and skis"]}[kind]
        B.add(ES, "weather", 30, "What would be BEST to wear in this weather?", wear, other, image=S.sky_scene(kind), explain=f"For {kind} weather, wear {wear}.")

    # ---------------------------------------------------------- life cycle diagrams (Life, 8)
    CYC = [("butterfly", ["🥚", "🐛", "CHRYSALIS", "🦋"], ["egg", "caterpillar", "chrysalis", "butterfly"]),
           ("frog", ["🥚", "TADPOLE", "🐸"], ["egg", "tadpole", "adult frog"]),
           ("chicken", ["🥚", "🐣", "🐔"], ["egg", "chick", "adult chicken"]),
           ("plant", ["🌰", "🌱", "🌿", "🌻"], ["seed", "sprout", "young plant", "adult plant with flowers"])]
    for name, em, words in CYC:
        for miss in ([1, 2] if len(em) == 4 else [1]):
            ans = words[miss]
            pool = {"butterfly": ["tadpole", "chick", "seed", "spider"], "frog": ["caterpillar", "chick", "chrysalis", "fish"],
                    "chicken": ["tadpole", "caterpillar", "duckling? no"], "plant": ["egg", "tadpole", "caterpillar", "chrysalis"]}[name]
            pool = [p for p in pool if "?" not in p and p != ans] + [w for w in words if w != ans]
            ds = []
            for p in pool:
                if p not in ds:
                    ds.append(p)
            B.add(LS, "life-cycles", 58 if name != "butterfly" or miss == 1 else 68,
                  f"This is the life cycle of a {name}. What goes in the space with the question mark?", ans, ds[:3],
                  image=S.cycle(em, missing=miss), explain=f"The {name} life cycle: {' → '.join(words)}.")
    B.add(LS, "life-cycles", 64, "This is the life cycle of a frog. What goes in the space with the question mark?", "adult frog",
          ["egg", "tadpole", "caterpillar"], image=S.cycle(["🥚", "TADPOLE", "🐸"], missing=2), explain="egg → tadpole → adult frog.")
    B.add(LS, "life-cycles", 62, "This is the life cycle of a chicken. What goes in the space with the question mark?", "egg",
          ["chick", "adult chicken", "tadpole"], image=S.cycle(["🥚", "🐣", "🐔"], missing=0), explain="The cycle starts again with an egg.")

    # ---------------------------------------------------------- plant diagrams (Life, 4)
    for part, ds in [("flower", ["roots", "stem", "leaf"]), ("leaf", ["flower", "roots", "stem"]), ("stem", ["leaf", "roots", "flower"]), ("roots", ["stem", "leaf", "flower"])]:
        B.add(LS, "plant-parts", 40, "Which part of the plant is the red arrow pointing to?", part, ds, image=S.plant_diagram(part),
              explain={"flower": "The flower makes seeds.", "leaf": "Leaves use sunlight to make food.", "stem": "The stem holds the plant up and carries water.",
                       "roots": "Roots hold the plant in the soil and take in water."}[part])
