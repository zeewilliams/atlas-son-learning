"""ATLAS Social Studies — generated items that build MATH (map grids, timelines, calendars, money, votes)."""
import svg as S
from common import num_distractors

CIV, HIS, GEO, ECO = "Civics & Government", "American History", "Geography", "Economics"
MATH = "math:data-and-measurement"
PLACES = [("🏫", "school"), ("🏥", "hospital"), ("🏠", "house"), ("🌳", "park"), ("🏪", "store"), ("🚒", "fire station"),
          ("🏦", "bank"), ("📮", "post office"), ("🏟️", "stadium"), ("🏞️", "lake"), ("📚", "library"), ("🍕", "pizza shop")]
COLS = "ABCD"


def the(n):
    return "the " + n


def add_all(B):
    # ------------------------------------------------------------ map grids (Geography)
    def grid(r):
        chosen = r.sample(PLACES, 6)
        cells = r.sample([(c, rr) for c in range(4) for rr in range(4)], 6)
        pos = {name: cell for (e, name), cell in zip(chosen, cells)}
        places = {cell: e for (e, name), cell in zip(chosen, cells)}
        key = [(e, name) for e, name in chosen]
        img = S.grid_map(places, key=key, title="Town Map")
        names = [n for _, n in chosen]
        k = r.choice(["at", "where", "north", "dir", "dir", "east"])
        if k == "at":
            n = r.choice(names)
            c, rr = pos[n]
            return dict(category=GEO, skill="map-grids", diff=56, stem=f"Use the map. What is in square {COLS[c]}{rr + 1}?",
                        answer=the(n), distractors=[the(x) for x in r.sample([x for x in names if x != n], 3)], image=img, supports=[MATH],
                        explain=f"Go across to column {COLS[c]}, then down to row {rr + 1}: {the(n)}.")
        if k == "where":
            n = r.choice(names)
            c, rr = pos[n]
            ans = f"{COLS[c]}{rr + 1}"
            ds = {f"{COLS[(c + 1) % 4]}{rr + 1}", f"{COLS[c]}{(rr + 1) % 4 + 1}", f"{COLS[rr % 4]}{c + 1}", f"{COLS[(c + 3) % 4]}{rr + 1}"} - {ans}
            return dict(category=GEO, skill="map-grids", diff=60, stem=f"Use the map. In which square is {the(n)}?",
                        answer=ans, distractors=sorted(ds)[:3], image=img, supports=[MATH],
                        explain=f"Find {the(n)}. Read the letter at the top of its column, then the number of its row: {ans}.")
        if k in ("north", "east"):
            pairs = []
            for a in names:
                for b in names:
                    if a == b:
                        continue
                    (ca, ra), (cb, rb) = pos[a], pos[b]
                    if k == "north" and ca == cb and rb < ra:
                        others = [x for x in names if pos[x][0] == ca and pos[x][1] < ra]
                        if len(others) == 1:
                            pairs.append((a, b))
                    if k == "east" and ra == rb and cb > ca:
                        others = [x for x in names if pos[x][1] == ra and pos[x][0] > ca]
                        if len(others) == 1:
                            pairs.append((a, b))
            if not pairs:
                return None
            a, b = r.choice(pairs)
            word = "north" if k == "north" else "east"
            return dict(category=GEO, skill="map-directions", diff=70, stem=f"Use the map and compass rose. What place is {word} of {the(a)}?",
                        answer=the(b), distractors=[the(x) for x in r.sample([x for x in names if x not in (a, b)], 3)], image=img, supports=[MATH],
                        explain=f"{word.capitalize()} is {'up' if word == 'north' else 'to the right'} on this map. Moving {word} from {the(a)} you reach {the(b)}.")
        pairs = [(a, b) for a in names for b in names if a != b and (pos[a][0] == pos[b][0] or pos[a][1] == pos[b][1])]
        if not pairs:
            return None
        a, b = r.choice(pairs)
        (ca, ra), (cb, rb) = pos[a], pos[b]
        d = "north" if cb == ca and rb < ra else "south" if cb == ca else "east" if cb > ca else "west"
        return dict(category=GEO, skill="map-directions", diff=72, stem=f"Use the map. Which direction would you go to get from {the(a)} to {the(b)}?",
                    answer=d, distractors=[x for x in ["north", "south", "east", "west"] if x != d], image=img, supports=[MATH],
                    explain=f"North is up, south is down, east is right, west is left. Going from {the(a)} to {the(b)} is {d}.")
    B.fill(grid, 44)

    # ------------------------------------------------------------ map keys with counting (Geography)
    def mapcount(r):
        kinds = [("🏠", "houses"), ("🌳", "trees"), ("🏪", "stores")]
        counts = r.sample(range(2, 7), 3)
        cells = r.sample([(c, rr) for c in range(4) for rr in range(4)], sum(counts))
        places, i = {}, 0
        for (e, _), n in zip(kinds, counts):
            for _ in range(n):
                places[cells[i]] = e
                i += 1
        img = S.grid_map(places, key=[(e, n[:-1] if n != "trees" else "tree") for e, n in kinds], title="Neighborhood Map", show_compass=False)
        a, b = r.sample(range(3), 2)
        if r.random() < .5:
            return dict(category=GEO, skill="map-keys", diff=48, stem=f"Use the map key. How many {kinds[a][1]} are on the map?",
                        answer=counts[a], distractors=num_distractors(counts[a], [counts[b], counts[a] + 1, sum(counts)], r, lo=1), image=img, supports=[MATH],
                        explain=f"Find the {kinds[a][1]} symbol in the key, then count: {counts[a]}.")
        hi, lo = (a, b) if counts[a] > counts[b] else (b, a)
        d = counts[hi] - counts[lo]
        return dict(category=GEO, skill="map-keys", diff=64, stem=f"Use the map key. How many more {kinds[hi][1]} than {kinds[lo][1]} are on the map?",
                    answer=d, distractors=num_distractors(d, [counts[hi] + counts[lo], counts[hi], counts[lo]], r, lo=1), image=img, supports=[MATH],
                    explain=f"{counts[hi]} − {counts[lo]} = {d}.")
    B.fill(mapcount, 14)

    # ------------------------------------------------------------ direction word problems (Geography)
    def walk(r):
        n = r.choice(["Ava", "Leo", "Kai", "Nia", "Omar", "Ruby"])
        a, b = r.randint(3, 9), r.randint(1, 2)
        if b >= a:
            return None
        d1, d2 = r.choice([("north", "south"), ("east", "west")])
        ans = a - b
        return dict(category=GEO, skill="map-directions", diff=72,
                    stem=f"{n} walks {a} blocks {d1}. Then {n} turns around and walks {b} blocks {d2}. How many blocks {d1} of the starting point is {n} now?",
                    answer=ans, distractors=num_distractors(ans, [a + b, a, b], r, lo=0), supports=[MATH],
                    explain=f"{d2.capitalize()} is the opposite of {d1}, so subtract: {a} − {b} = {ans}.")
    B.fill(walk, 10)

    # ------------------------------------------------------------ personal & town timelines (History)
    def timeline_personal(r):
        n = r.choice(["Kai", "Mia", "Leo", "Zara", "Eli", "Ivy"])
        born = r.choice([2017, 2018, 2019])
        ev = [(born, "born"), (born + 1, "first steps"), (born + 3, "started preschool"), (born + 5, "started kindergarten"), (born + 6, "learned to swim")]
        img = S.timeline([(str(y), lab) for y, lab in ev], title=f"{n}'s Timeline")
        k = r.choice(["first", "after", "age", "between"])
        if k == "first":
            return dict(category=HIS, skill="timelines", diff=44, stem=f"Look at {n}'s timeline. Which happened FIRST?",
                        answer="first steps", distractors=["started preschool", "started kindergarten", "learned to swim"], image=img, supports=[MATH],
                        explain="Timelines go in order from left (earliest) to right (latest).")
        if k == "after":
            return dict(category=HIS, skill="timelines", diff=50, stem=f"What happened right AFTER {n} started kindergarten?",
                        answer="learned to swim", distractors=["first steps", "started preschool", "born"], image=img, supports=[MATH],
                        explain="The event just to the right comes next.")
        if k == "age":
            return dict(category=HIS, skill="timelines", diff=70, stem=f"How old was {n} when {n} started kindergarten?",
                        answer="5 years old", distractors=["3 years old", "6 years old", f"{born + 5 - 2000} years old"], image=img, supports=[MATH],
                        explain=f"{born + 5} − {born} = 5.")
        return dict(category=HIS, skill="timelines", diff=68, stem=f"How many years were there between starting preschool and starting kindergarten?",
                    answer="2 years", distractors=["3 years", "5 years", "1 year"], image=img, supports=[MATH],
                    explain=f"{born + 5} − {born + 3} = 2.")
    B.fill(timeline_personal, 12)

    def timeline_town(r):
        base = r.choice([1940, 1950, 1960])
        steps = sorted(r.sample([10, 20, 30, 40, 50], 3))
        evs = ["school built", "library opened", "park opened", "fire station built", "bridge built", "museum opened"]
        r.shuffle(evs)
        ev = [(base, evs[0])] + [(base + s, evs[i + 1]) for i, s in enumerate(steps)]
        img = S.timeline([(str(y), lab) for y, lab in ev], title="Our Town's History")
        i, j = sorted(r.sample(range(4), 2))
        k = r.choice(["years", "order", "before"])
        if k == "years":
            d = ev[j][0] - ev[i][0]
            return dict(category=HIS, skill="timelines", diff=76, stem=f"How many years after the {ev[i][1]} was the {ev[j][1]}?",
                        answer=f"{d} years", distractors=[f"{x} years" for x in num_distractors(d, [d + 10, d - 10 if d > 10 else d + 20, ev[j][0] - 1900], r, lo=1)],
                        image=img, supports=[MATH], explain=f"{ev[j][0]} − {ev[i][0]} = {d} years. Count by tens.")
        if k == "order":
            return dict(category=HIS, skill="timelines", diff=56, stem="Which happened LAST in the town's history?",
                        answer=ev[3][1], distractors=[e[1] for e in ev[:3]], image=img, supports=[MATH],
                        explain="The last event is farthest to the right.")
        return dict(category=HIS, skill="timelines", diff=62, stem=f"Which event happened BEFORE the {ev[2][1]}?",
                    answer=ev[1][1], distractors=[ev[3][1], ev[2][1], "none of them"], image=img, supports=[MATH],
                    explain="Events to the left happened earlier.")
    B.fill(timeline_town, 12)

    HIST = [("1776", "Declaration of Independence"), ("1845", "Florida becomes a state"), ("1903", "first airplane flight"), ("1969", "first Moon landing")]

    def timeline_hist(r):
        img = S.timeline([(y, lab.replace("Declaration of Independence", "Declaration")) for y, lab in HIST], title="American History")
        k = r.choice(["first", "last", "after", "before"])
        if k == "first":
            return dict(category=HIS, skill="timelines", diff=62, stem="Which of these events happened FIRST?", answer="the Declaration of Independence",
                        distractors=["Florida becomes a state", "the first airplane flight", "the first Moon landing"], image=img, supports=[MATH],
                        explain="1776 is the earliest year.")
        if k == "last":
            return dict(category=HIS, skill="timelines", diff=60, stem="Which of these events happened most recently?", answer="the first Moon landing",
                        distractors=["the Declaration of Independence", "Florida becomes a state", "the first airplane flight"], image=img, supports=[MATH],
                        explain="1969 is the latest year.")
        if k == "after":
            return dict(category=HIS, skill="timelines", diff=66, stem="Which event came right AFTER Florida became a state?", answer="the first airplane flight",
                        distractors=["the Declaration of Independence", "the first Moon landing", "nothing came after it"], image=img, supports=[MATH],
                        explain="1903 comes after 1845.")
        return dict(category=HIS, skill="timelines", diff=66, stem="Did Florida become a state before or after the Declaration of Independence?",
                    answer="after", distractors=["before", "in the same year", "it never became a state"], image=img, supports=[MATH],
                    explain="1845 is after 1776.")
    B.fill(timeline_hist, 4, tries=200)

    # ------------------------------------------------------------ holiday calendars (History)
    DOW = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    HOL = [("July", 31, 4, "Independence Day"), ("November", 30, 11, "Veterans Day"), ("June", 30, 14, "Flag Day"), ("September", 30, 17, "Constitution Day")]

    def holcal(r):
        mo, nd, day, name = r.choice(HOL)
        sd = r.randint(0, 6)
        img = S.calendar(mo, sd, nd, star=day)
        k = r.choice(["dow", "days_until", "week_after"])
        if k == "dow":
            ans = DOW[(sd + day - 1) % 7]
            return dict(category=HIS, skill="holidays", diff=56, stem=f"The star shows {name}, {mo} {day}. What day of the week is it on this calendar?",
                        answer=ans, distractors=[DOW[(sd + day) % 7], DOW[(sd + day - 2) % 7], DOW[(sd + day + 2) % 7]], image=img, supports=[MATH],
                        explain=f"Find {day} and look up its column: {ans}.")
        if k == "days_until":
            start = r.randint(1, day - 2) if day > 3 else None
            if not start:
                return None
            d = day - start
            return dict(category=HIS, skill="holidays", diff=68, stem=f"Today is {mo} {start}. How many days until {name} (the star)?",
                        answer=d, distractors=num_distractors(d, [day, d + 1, d - 1], r, lo=1), image=img, supports=[MATH],
                        explain=f"{day} − {start} = {d} days.")
        if day + 7 > nd:
            return None
        return dict(category=HIS, skill="holidays", diff=64, stem=f"A party is planned for one week after {name} (the star). What is the date of the party?",
                    answer=f"{mo} {day + 7}", distractors=[f"{mo} {day + 1}", f"{mo} {day + 6}", f"{mo} {min(nd, day + 10)}"], image=img, supports=[MATH],
                    explain=f"One week is 7 days: {day} + 7 = {day + 7}.")
    B.fill(holcal, 14)

    # ------------------------------------------------------------ money (Economics)
    STORE = [("pencil", 15), ("eraser", 20), ("folder", 35), ("sticker", 10), ("ruler", 40), ("bookmark", 25), ("crayons", 45), ("notebook", 50)]

    def storeq(r):
        items = r.sample(STORE, 4)
        menu = "School Store\n" + "\n".join(f"{n:<10} {p}¢" for n, p in items)
        (a, pa), (b, pb) = r.sample(items, 2)
        k = r.choice(["total", "change", "enough", "which"])
        if k == "total":
            t = pa + pb
            return dict(category=ECO, skill="money-and-prices", diff=62, stem=f"Use the price list. How much would a {a} and a {b} cost together?",
                        problem=menu, answer=f"{t}¢", distractors=[f"{x}¢" for x in num_distractors(t, [abs(pa - pb), t + 10, t - 5], r, lo=1)],
                        supports=[MATH], audio=f"Use the price list. How much would a {a} and a {b} cost together?", explain=f"{pa}¢ + {pb}¢ = {t}¢.")
        if k == "change":
            paid = 100 if pa > 50 else r.choice([50, 100]) if pa < 50 else 100
            if pa >= paid:
                return None
            c = paid - pa
            return dict(category=ECO, skill="money-and-prices", diff=74, stem=f"Ava pays {paid}¢ for a {a}. How much change should she get back?",
                        problem=menu, answer=f"{c}¢", distractors=[f"{x}¢" for x in num_distractors(c, [paid + pa, pa, c + 10], r, lo=1)],
                        supports=[MATH], audio=f"Use the price list. Ava pays {paid} cents for a {a}. How much change should she get back?",
                        explain=f"{paid}¢ − {pa}¢ = {c}¢.")
        if k == "enough":
            have = r.choice([30, 40, 50, 60, 75])
            t = pa + pb
            yes = have >= t
            def line(sm):
                ok = sm <= have
                return f"{'Yes' if ok else 'No'}: {pa}¢ + {pb}¢ = {sm}¢, so {have}¢ is {'enough' if ok else 'not enough'}."
            ans = line(t)
            flip = f"{'No' if yes else 'Yes'}: {pa}¢ + {pb}¢ = {t}¢, so {have}¢ is {'not enough' if yes else 'enough'}."
            ds = [flip, line(t + 10), line(t - 10) if t > 15 else line(t + 20)]
            if len(set(ds + [ans])) < 4:
                return None
            return dict(category=ECO, skill="money-and-prices", diff=78, stem=f"Leo has {have}¢. Can he buy a {a} AND a {b}?", problem=menu,
                        answer=ans, distractors=ds, supports=[MATH], audio=f"Use the price list. Leo has {have} cents. Can he buy a {a} and a {b}?",
                        explain=f"Add the prices: {t}¢. Compare to {have}¢.")
        target = pa + pb
        others = [(x, y) for (x, px) in items for (y, py) in items if x < y and px + py != target]
        if len(others) < 3:
            return None
        pick = r.sample(others, 3)
        return dict(category=ECO, skill="money-and-prices", diff=76, stem=f"Which two items cost exactly {target}¢ together?", problem=menu,
                    answer=f"{a} and {b}" if a < b else f"{b} and {a}", distractors=[f"{x} and {y}" for x, y in pick], supports=[MATH],
                    audio=f"Use the price list. Which two items cost exactly {target} cents together?", explain=f"{pa}¢ + {pb}¢ = {target}¢.")
    B.fill(storeq, 24)

    def coins_enough(r):
        kinds = [r.choice(["quarter", "dime", "dime", "nickel", "penny"]) for _ in range(r.randint(3, 5))]
        V = {"penny": 1, "nickel": 5, "dime": 10, "quarter": 25}
        kinds.sort(key=lambda x: -V[x])
        tot = sum(V[k] for k in kinds)
        price = r.choice([tot - r.randint(1, 5), tot + r.randint(1, 10), tot])
        snack = r.choice(["apple", "granola bar", "juice box", "pretzel"])
        yes = tot >= price
        ans = f"Yes, it has {tot}¢." if yes else f"No, it has only {tot}¢."
        ds = [f"No, it has only {tot}¢." if yes else f"Yes, it has {tot}¢.", f"Yes, it has {tot + 10}¢." if not yes else f"No, it has only {max(1, tot - 10)}¢.",
              f"{'Yes' if not yes else 'No'}, it has {len(kinds)}¢."]
        if len(set(ds + [ans])) < 4:
            return None
        return dict(category=ECO, skill="money-and-prices", diff=70, stem=f"A {snack} costs {price}¢. Is this enough money to buy it?",
                    answer=ans, distractors=ds, image=S.coins(kinds), supports=[MATH],
                    explain=f"Count the coins: {tot}¢. {'That is enough.' if yes else 'That is not enough.'}")
    B.fill(coins_enough, 10)

    def saving(r):
        n = r.choice(["Ava", "Sam", "Nia", "Owen", "Rosa", "Theo"])
        k = r.choice(["weekly", "goal", "earn", "spend"])
        if k == "weekly":
            a, w = r.randint(2, 5), r.randint(3, 6)
            t = a * w
            return dict(category=ECO, skill="saving-and-spending", diff=72, stem=f"{n} saves ${a} every week. How much will {n} have saved after {w} weeks?",
                        answer=f"${t}", distractors=[f"${x}" for x in num_distractors(t, [a + w, t + a, t - a], r, lo=1)], supports=[MATH],
                        explain=f"Add ${a} {w} times: {' + '.join([str(a)] * w)} = ${t}.")
        if k == "goal":
            price = r.choice([20, 25, 30, 40, 45, 50])
            have = r.randint(8, price - 5)
            d = price - have
            item = r.choice(["bike helmet", "board game", "soccer ball", "book set", "kite"])
            return dict(category=ECO, skill="saving-and-spending", diff=70, stem=f"A {item} costs ${price}. {n} has saved ${have}. How much more does {n} need to save?",
                        answer=f"${d}", distractors=[f"${x}" for x in num_distractors(d, [price + have, have, d + 10], r, lo=1)], supports=[MATH],
                        explain=f"${price} − ${have} = ${d}.")
        if k == "earn":
            p, c = r.randint(2, 5), r.randint(3, 6)
            job = r.choice(["walks dogs", "waters plants", "washes cars", "rakes yards"])
            t = p * c
            return dict(category=ECO, skill="earning-income", diff=74, stem=f"{n} {job} for neighbors and earns ${p} each time. {n} does this {c} times. How much does {n} earn?",
                        answer=f"${t}", distractors=[f"${x}" for x in num_distractors(t, [p + c, t + p, t - p], r, lo=1)], supports=[MATH],
                        explain=f"{' + '.join([str(p)] * c)} = ${t}.")
        have = r.choice([10, 15, 20])
        cost = r.randint(3, have - 2)
        return dict(category=ECO, skill="saving-and-spending", diff=60, stem=f"{n} has ${have}. {n} spends ${cost} on a book. How much money is left?",
                    answer=f"${have - cost}", distractors=[f"${x}" for x in num_distractors(have - cost, [have + cost, cost, have - cost + 1], r, lo=0)],
                    supports=[MATH], explain=f"${have} − ${cost} = ${have - cost}.")
    B.fill(saving, 22)

    # ------------------------------------------------------------ class votes (Civics)
    VOTES = [("Field Trip Vote", ["zoo", "museum", "aquarium", "farm"]), ("Class Pet Vote", ["fish", "hamster", "turtle", "frog"]),
             ("Class Name Vote", ["Tigers", "Eagles", "Stars", "Rockets"]), ("Recess Game Vote", ["tag", "soccer", "jump rope", "kickball"])]

    def vote(r):
        title, opts = r.choice(VOTES)
        vals = r.sample(range(2, 12), 4)
        img = S.bar_graph(title, opts, vals, step=2 if max(vals) > 8 else 1)
        w = vals.index(max(vals))
        s = sorted(vals)
        k = r.choice(["win", "margin", "total", "switch"])
        if k == "win":
            return dict(category=CIV, skill="voting", diff=46, stem="Look at the graph. Which choice won the vote?", answer=opts[w],
                        distractors=[o for o in opts if o != opts[w]], image=img, supports=[MATH], explain="The tallest bar got the most votes.")
        if k == "margin":
            sec = vals.index(s[-2])
            d = s[-1] - s[-2]
            return dict(category=CIV, skill="voting", diff=68, stem=f"How many more votes did {opts[w]} get than {opts[sec]}?",
                        answer=d, distractors=num_distractors(d, [s[-1] + s[-2], s[-1], s[-2]], r, lo=1), image=img, supports=[MATH],
                        explain=f"{s[-1]} − {s[-2]} = {d}.")
        if k == "total":
            t = sum(vals)
            return dict(category=CIV, skill="voting", diff=74, stem="How many students voted in all?", answer=t,
                        distractors=num_distractors(t, [max(vals), t - 1, t + 2], r, lo=1), image=img, supports=[MATH],
                        explain=" + ".join(map(str, vals)) + f" = {t}.")
        sec = vals.index(s[-2])
        d = s[-1] - s[-2]
        move = r.randint(1, 4)
        wins = (s[-2] + move) > (s[-1] - move)
        tie = (s[-2] + move) == (s[-1] - move)
        if tie:
            return None
        ans = f"Yes, {opts[sec]} would win." if wins else f"No, {opts[w]} would still win."
        ds = [f"No, {opts[w]} would still win." if wins else f"Yes, {opts[sec]} would win.", "It would be a tie.", "Nobody would win."]
        return dict(category=CIV, skill="voting", diff=84,
                    stem=f"Suppose {move} students who voted for {opts[w]} changed their votes to {opts[sec]}. Would the winner change?",
                    answer=ans, distractors=ds, image=img, supports=[MATH],
                    explain=f"{opts[w]}: {s[-1]} − {move} = {s[-1] - move}. {opts[sec]}: {s[-2]} + {move} = {s[-2] + move}.")
    B.fill(vote, 26)

    # ------------------------------------------------------------ how we get to school pictograph (Geography)
    def pict(r):
        cats = ["walk", "bike", "bus", "car"]
        key = r.choice([2, 2, 5])
        counts = [r.randint(1, 5) * key for _ in cats]
        if len(set(counts)) < 4:
            return None
        img = S.pictograph("How We Get to School", cats, counts, "🧒", key)
        i, j = r.sample(range(4), 2)
        if r.random() < .5:
            return dict(category=GEO, skill="community-data", diff=72, stem=f"How many students {('ride the ' + cats[i]) if cats[i] in ('bus',) else ('come by ' + cats[i]) if cats[i] == 'car' else cats[i] + ' to school' if cats[i] == 'walk' else 'ride a bike'}? Use the key.",
                        answer=counts[i], distractors=num_distractors(counts[i], [counts[i] // key, counts[i] + key, counts[i] - 1], r, lo=1),
                        image=img, supports=[MATH], explain=f"Each picture = {key}. {counts[i] // key} pictures = {counts[i]}.")
        hi, lo = (i, j) if counts[i] > counts[j] else (j, i)
        d = counts[hi] - counts[lo]
        return dict(category=GEO, skill="community-data", diff=80, stem=f"How many more students chose {cats[hi]} than {cats[lo]}? Use the key.",
                    answer=d, distractors=num_distractors(d, [(counts[hi] - counts[lo]) // key, counts[hi], counts[hi] + counts[lo]], r, lo=1),
                    image=img, supports=[MATH], explain=f"{counts[hi]} − {counts[lo]} = {d}.")
    B.fill(pict, 12)
