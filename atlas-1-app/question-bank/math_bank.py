"""ATLAS — Star Math bank (K through Grade 2 stretch)."""
import svg as S
from common import Bank, num_distractors

NAMES = ["Mia", "Leo", "Ava", "Noah", "Zara", "Omar", "Lily", "Ben", "Kai", "Rosa", "Eli", "Nia",
         "Sam", "Ivy", "Jay", "Maya", "Luis", "Theo", "Aria", "Max", "Ruby", "Owen", "Lena", "Gus"]
THINGS = ["shells", "stickers", "marbles", "crayons", "blocks", "books", "cookies", "apples", "toy cars",
          "beads", "leaves", "rocks", "stamps", "balloons", "pencils", "cards", "grapes", "buttons",
          "feathers", "acorns", "seashells", "strawberries"]
ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
        "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


def words(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else "-" + ONES[n % 10])
    if n < 1000:
        rest = n % 100
        return ONES[n // 100] + " hundred" + ("" if rest == 0 else " " + words(rest))


def two(r):
    a, b = r.sample(NAMES, 2)
    return a, b


def buggy_sub(a, b):
    """'Smaller-from-larger' error in each column (classic regrouping mistake)."""
    da, db = str(a), str(b).rjust(len(str(a)), "0")
    out = "".join(str(abs(int(x) - int(y))) for x, y in zip(da, db))
    return int(out)


def no_carry_add(a, b):
    """Forgetting to carry: add each column, drop the carry."""
    sa, sb = str(a).rjust(3, "0"), str(b).rjust(3, "0")
    return int("".join(str((int(x) + int(y)) % 10) for x, y in zip(sa, sb)))


def build():
    B = Bank("math", "M", seed=2026)
    CC, NS, NO = "Counting & Cardinality", "Number Sense", "Number Operations"
    OP, AT, GE, ME = "Operations (Algebraic Reasoning)", "Algebraic Thinking", "Geometric Concepts", "Measurement"

    # ================================================= COUNTING & CARDINALITY (70)
    def count_scatter(r):
        n = r.randint(8, 25)
        kind = r.choice(["dot", "star", "apple", "heart", "square", "triangle"])
        col = r.choice(list(S.COLORS.values()))
        seed = r.randint(0, 99999)
        return dict(category=CC, skill="count-objects", diff=20 + n, stem="How many are there? Count carefully.",
                    answer=n, distractors=num_distractors(n, [n - 1, n + 1, n - 2, n + 2], r, lo=1),
                    image=S.counters(n, kind, col, scatter=True, seed=seed),
                    explain=f"There are {n}. Touch each one once as you count.")
    B.fill(count_scatter, 12)

    def count_color(r):
        cols = r.sample(["red", "green", "yellow", "blue", "purple"], 3 if r.random() < .5 else 2)
        counts = {c: r.randint(3, 9) for c in cols}
        target = r.choice(cols)
        n = counts[target]
        total = sum(counts.values())
        kind = r.choice(["apple", "dot", "star", "heart"])
        word = {"apple": "apples", "dot": "dots", "star": "stars", "heart": "hearts"}[kind]
        return dict(category=CC, skill="count-objects", diff=38 + len(cols) * 3,
                    stem=f"How many {target} {word} are there?", answer=n,
                    distractors=num_distractors(n, [total, n + 1, n - 1, total - n], r, lo=1),
                    image=S.mixed_counters(counts, kind, seed=r.randint(0, 99999)),
                    explain=f"Count only the {target} ones: {n}. (All together there are {total}.)")
    B.fill(count_color, 10)

    def tenframe(r):
        n = r.randint(11, 30)
        return dict(category=CC, skill="ten-frames", diff=30 + n // 2, stem="What number do the ten frames show?",
                    answer=n, distractors=num_distractors(n, [n + 10, n - 10, n - 1, n + 1], r, lo=1),
                    image=S.ten_frames(n), explain=f"Each full frame is 10. {n // 10} full frame(s) and {n % 10} more = {n}.")
    B.fill(tenframe, 8)

    def count_back(r):
        s = r.randint(24, 120)
        seq = [s, s - 1, s - 2]
        ans = s - 3
        return dict(category=CC, skill="counting-sequence", diff=45 if s < 100 else 55,
                    stem="Count back by ones. What number comes next?", problem=f"{seq[0]}, {seq[1]}, {seq[2]}, ___",
                    answer=ans, distractors=num_distractors(ans, [s + 1, ans - 1, s - 2 + 10, ans + 10], r, lo=0),
                    explain=f"Counting back means each number is 1 less: {ans}.")
    B.fill(count_back, 8)

    def between(r):
        kind = r.choice(["before", "after", "between"])
        if kind == "between":
            n = r.choice([r.randint(20, 99), r.choice([30, 40, 50, 60, 70, 80, 90, 100, 110]) - r.choice([0, 1])])
            ans = n + 1
            stem = f"What number is between {n} and {n + 2}?"
            ds = [n + 3, n - 1, n + 10]
        elif kind == "before":
            ans = r.choice([29, 39, 49, 59, 69, 79, 89, 99, 109, r.randint(31, 118)])
            stem = f"What number comes just before {ans + 1}?"
            ds = [ans + 2, ans - 9 if ans % 10 == 9 else ans - 1, ans + 10]
        else:
            n = r.choice([39, 49, 59, 69, 79, 89, 99, 109, 119, r.randint(30, 118)])
            ans = n + 1
            stem = f"What number comes just after {n}?"
            ds = [n - 1, n + 10, int(str(n)[:-1] + "10") if n % 10 == 9 else n + 2]
        return dict(category=CC, skill="counting-sequence", diff=35 if ans < 100 else 52, stem=stem,
                    answer=ans, distractors=num_distractors(ans, ds, r, lo=0),
                    explain=f"The answer is {ans}.")
    B.fill(between, 10)

    def number_words(r):
        n = r.randint(13, 99)
        while n % 10 == 0 or n // 10 == n % 10:
            n = r.randint(13, 99)
        rev = int(str(n)[::-1]) if n >= 10 else n + 10
        if r.random() < .6:
            ans, stem = n, f"Which number is {words(n)}?"
            ds = [rev, int(str(n // 10) + "0" + str(n % 10)), n + 10 if n < 90 else n - 10]
            return dict(category=CC, skill="number-words", diff=45 + (n > 40) * 8, stem=stem, answer=ans,
                        distractors=num_distractors(ans, ds, r, lo=0), explain=f"{words(n)} = {n}.")
        ans = words(n)
        dn = [rev, n + 10 if n < 90 else n - 10, n + 1]
        return dict(category=CC, skill="number-words", diff=55, stem=f"Which word names the number {n}?",
                    answer=ans, distractors=[words(x) for x in dn if x != n][:3], explain=f"{n} is written {ans}.")
    B.fill(number_words, 10)

    def compare_groups(r):
        a, b = r.randint(3, 12), r.randint(3, 12)
        while a == b:
            b = r.randint(3, 12)
        if r.random() < .5:
            ans = "A" if a > b else "B"
            return dict(category=CC, skill="compare-groups", diff=22, stem="Which group has more?",
                        answer=f"Group {ans}", distractors=[f"Group {'B' if ans == 'A' else 'A'}", "They have the same", "Neither group"],
                        image=S.two_groups(a, b), explain=f"Group A has {a}, Group B has {b}.")
        d = abs(a - b)
        more = "A" if a > b else "B"
        less = "B" if more == "A" else "A"
        return dict(category=CC, skill="compare-groups", diff=42,
                    stem=f"How many more dots does Group {more} have than Group {less}?", answer=d,
                    distractors=num_distractors(d, [max(a, b), min(a, b), a + b, d + 1], r, lo=0),
                    image=S.two_groups(a, b), explain=f"{max(a, b)} − {min(a, b)} = {d}. Match them up and count the extras.")
    B.fill(compare_groups, 7)

    def seq120(r):
        s = r.randint(96, 116)
        seq = [s, s + 1, None, s + 3]
        ans = s + 2
        return dict(category=CC, skill="counting-sequence", diff=50,
                    stem="What number is missing?", problem=f"{seq[0]}, {seq[1]}, ___, {seq[3]}", answer=ans,
                    distractors=num_distractors(ans, [int("10" + str(ans % 100).rjust(1)) if ans > 100 and ans % 100 < 10 and False else ans + 10, ans - 10, ans + 1, 1000 + ans % 100 if ans > 100 else ans + 2], r, lo=0, hi=200),
                    explain=f"Count on by ones: {ans}.")
    B.fill(seq120, 5)

    # ================================================= NUMBER SENSE (100)
    def digit_value(r):
        if r.random() < .5:
            n = r.randint(21, 98)
            while n % 10 == 0 or n // 10 == n % 10:
                n = r.randint(21, 98)
            pos = r.choice(["tens", "ones"])
            d = n // 10 if pos == "tens" else n % 10
            ans = d * 10 if pos == "tens" else d
            ds = [d, d * 100, (n % 10) * 10 if pos == "tens" else (n // 10) * 10]
            if pos == "ones":
                ds = [d * 10, n // 10, d * 100]
            return dict(category=NS, skill="place-value", diff=52, stem=f"What is the value of the {d} in {n}?",
                        answer=ans, distractors=num_distractors(ans, ds, r, lo=0),
                        explain=f"The {d} is in the {pos} place, so it is worth {ans}.")
        n = r.randint(102, 987)
        ds_ = str(n)
        while len(set(ds_)) < 3 or "0" in ds_:
            n = r.randint(102, 987)
            ds_ = str(n)
        pos = r.choice(["hundreds", "tens"])
        d = int(ds_[0]) if pos == "hundreds" else int(ds_[1])
        ans = d * 100 if pos == "hundreds" else d * 10
        others = [d, d * 10 if pos == "hundreds" else d * 100, d * 1000 if pos == "hundreds" else int(ds_[0]) * 100]
        return dict(category=NS, skill="place-value", diff=72, stem=f"What is the value of the {d} in {n}?",
                    answer=ans, distractors=num_distractors(ans, others, r, lo=0),
                    explain=f"The {d} is in the {pos} place, so it is worth {ans}.")
    B.fill(digit_value, 16)

    def base_ten_pic(r):
        if r.random() < .5:
            t, o = r.randint(2, 9), r.randint(0, 9)
            n = t * 10 + o
            ds = [int(f"{o}{t}") if o else t, t + o, n + 10]
            return dict(category=NS, skill="base-ten-blocks", diff=45, stem="What number do the blocks show?",
                        answer=n, distractors=num_distractors(n, ds, r, lo=1), image=S.base_ten(0, t, o),
                        explain=f"{t} tens (green rods) and {o} ones = {n}.")
        h, t, o = r.randint(1, 3), r.randint(0, 6), r.randint(0, 9)
        n = h * 100 + t * 10 + o
        ds = [h * 100 + o * 10 + t, h + t + o, int(f"{h}0{t}{o}") if t or o else n + 10]
        return dict(category=NS, skill="base-ten-blocks", diff=70, stem="What number do the blocks show?",
                    answer=n, distractors=num_distractors(n, ds, r, lo=1), image=S.base_ten(h, t, o),
                    explain=f"{h} hundreds (blue flats), {t} tens (green rods), {o} ones = {n}.")
    B.fill(base_ten_pic, 12)

    def expanded(r):
        h, t, o = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        while len({h, t, o}) < 3:
            h, t, o = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        n = h * 100 + t * 10 + o
        if r.random() < .5:
            return dict(category=NS, skill="expanded-form", diff=66, stem="What number is this?",
                        problem=f"{h * 100} + {t * 10} + {o} = ___", answer=n,
                        distractors=[str(int(f"{h}00{t}0{o}")) if False else f"{h}{t * 10}{o}", str(o * 100 + t * 10 + h), str(h * 100 + o * 10 + t)],
                        explain=f"{h} hundreds + {t} tens + {o} ones = {n}.")
        ans = f"{h * 100} + {t * 10} + {o}"
        return dict(category=NS, skill="expanded-form", diff=74, stem=f"Which shows the number {n} in expanded form?",
                    answer=ans, distractors=[f"{h} + {t} + {o}", f"{h * 10} + {t * 10} + {o}", f"{h * 100} + {t} + {o}"],
                    explain=f"{n} = {h} hundreds, {t} tens, {o} ones = {ans}.")
    B.fill(expanded, 12)

    def compare_sym(r):
        if r.random() < .5:
            a = r.randint(12, 98)
            while a % 10 == a // 10 or a % 10 == 0:
                a = r.randint(12, 98)
            b = int(str(a)[::-1])
            diff = 55
        else:
            a = r.randint(120, 980)
            b = a + r.choice([-90, -9, 9, 90, 100, -100, 1, -1])
            diff = 72
        big, small = max(a, b), min(a, b)
        ans = f"{big} > {small}"
        return dict(category=NS, skill="compare-numbers", diff=diff, stem="Which is true?",
                    answer=ans, distractors=[f"{big} < {small}", f"{small} > {big}", f"{big} = {small}"],
                    explain=f"{big} is greater than {small}. The open side of > faces the bigger number.")
    B.fill(compare_sym, 10)

    def greatest(r):
        h = r.randint(2, 8)
        a, b = r.sample(range(1, 10), 2)
        nums = {h * 100 + a * 10 + b, h * 100 + b * 10 + a, a * 100 + h * 10 + b if a != h else (h - 1) * 100 + 99, h * 10 + a}
        nums = list(nums)
        if len(nums) < 4:
            return None
        which = r.choice(["greatest", "least"])
        ans = max(nums) if which == "greatest" else min(n for n in nums if n >= 100)
        if which == "least":
            nums = [n for n in nums if n >= 100]
            if len(nums) < 3:
                return None
            while len(nums) < 4:
                nums.append(ans + r.choice([10, 100, 1, 11]))
            if len(set(nums)) < 4:
                return None
            ans = min(nums)
        return dict(category=NS, skill="order-numbers", diff=70, stem=f"Which number is the {which}?",
                    answer=ans, distractors=[x for x in nums if x != ans][:3],
                    explain=f"Compare hundreds first, then tens, then ones. The {which} is {ans}.")
    B.fill(greatest, 8)

    def even_odd(r):
        want = r.choice(["even", "odd"])
        pool = [n for n in range(11, 99)]
        good = [n for n in pool if (n % 2 == 0) == (want == "even")]
        bad = [n for n in pool if (n % 2 == 0) != (want == "even")]
        ans = r.choice(good)
        return dict(category=NS, skill="even-odd", diff=60, stem=f"Which number is {want}?", answer=ans,
                    distractors=r.sample(bad, 3),
                    explain=f"Look at the ones digit. {ans} ends in {ans % 10}, so it is {want}.")
    B.fill(even_odd, 8)

    def ten_more(r):
        kind = r.choice(["10 more", "10 less", "100 more", "100 less", "10 more", "10 less"])
        if "100" in kind:
            n = r.randint(150, 899)
            ans = n + 100 if "more" in kind else n - 100
            ds = [n + 10 if "more" in kind else n - 10, n + 1 if "more" in kind else n - 1, n + 1000 if "more" in kind else n + 100]
            diff = 70
        else:
            n = r.randint(23, 89) if r.random() < .7 else r.randint(91, 99)
            ans = n + 10 if "more" in kind else n - 10
            ds = [n + 1 if "more" in kind else n - 1, n + 100 if "more" in kind else n + 10, ans + 1]
            diff = 48 if n < 90 else 58
        return dict(category=NS, skill="ten-more-ten-less", diff=diff, stem=f"What is {kind} than {n}?",
                    answer=ans, distractors=num_distractors(ans, ds, r, lo=0),
                    explain=f"{'Adding' if 'more' in kind else 'Taking away'} {kind.split()[0]} changes the {'hundreds' if '100' in kind else 'tens'} digit by 1: {ans}.")
    B.fill(ten_more, 12)

    def nline(r):
        step = r.choice([1, 2, 5, 10])
        start = r.choice({1: [0, 10, 20, 40], 2: [0, 10, 20], 5: [0, 20, 50], 10: [0, 100, 200]}[step])
        k = 8 if step in (1, 2) else 6
        end = start + step * k
        mark = start + step * r.randint(2, k - 2)
        show = {start, end} if step != 1 else {start, end}
        ans = mark
        ds = [mark + step, mark - step, mark + 1 if step != 1 else mark + 2]
        return dict(category=NS, skill="number-line", diff={1: 40, 2: 55, 5: 62, 10: 66}[step],
                    stem="What number is the red arrow pointing to?", answer=ans,
                    distractors=num_distractors(ans, ds, r, lo=0),
                    image=S.number_line(start, end, step, mark, show=show),
                    explain=f"Each jump on this number line is {step}. Count by {step}s from {start}: {mark}.")
    B.fill(nline, 10)

    FR = {(2, 1): "one half", (3, 1): "one third", (4, 1): "one fourth", (4, 3): "three fourths", (3, 2): "two thirds", (4, 2): "two fourths"}

    def fractions(r):
        if r.random() < .65:
            parts, shaded = r.choice([(2, 1), (3, 1), (4, 1), (4, 3), (3, 2)])
            ans = FR[(parts, shaded)]
            pool = [v for k, v in FR.items() if v != ans and not ({ans, v} == {"one half", "two fourths"})]
            ds = r.sample(pool, 3)
            shp = r.choice(["circle", "rect"])
            return dict(category=NS, skill="fractions", diff=55 + (shaded > 1) * 12,
                        stem="What part of the shape is shaded?", answer=ans, distractors=ds,
                        image=S.fraction_shape(shp, parts, shaded, r.choice([S.BLUE, S.GREEN, S.ORANGE, S.PURPLE])),
                        explain=f"The shape has {parts} equal parts and {shaded} shaded: {ans}.")
        parts = r.choice([2, 3, 4])
        word = {2: "halves", 3: "thirds", 4: "fourths"}[parts]
        correct = r.randint(0, 3)
        pics = []
        for i in range(4):
            if i == correct:
                pics.append(S.fraction_shape("rect", parts, 0, equal=True))
            else:
                alt = r.choice(["unequal", "wrongcount"])
                if alt == "unequal":
                    pics.append(S.fraction_shape("rect", parts, 0, equal=False))
                else:
                    pics.append(S.fraction_shape("rect", [p for p in (2, 3, 4) if p != parts][i % 2], 0, equal=True))
        letters = "ABCD"
        return dict(category=NS, skill="fractions", diff=62, stem=f"Which rectangle is split into {word}?",
                    answer=f"{letters[correct]}", distractors=[l for l in letters if l != letters[correct]],
                    image=S.panels(pics, pw=150, ph=80), fixed_order=True,
                    explain=f"{word.capitalize()} means {parts} EQUAL parts. Shape {letters[correct]} is the only one with {parts} equal parts.")
    B.fill(fractions, 8)

    def regroup_tens(r):
        t, o = r.randint(3, 9), r.randint(1, 9)
        n = t * 10 + o
        ans = o + 10
        return dict(category=NS, skill="place-value", diff=78,
                    stem=f"{n} is the same as {t - 1} tens and how many ones?", answer=ans,
                    distractors=num_distractors(ans, [o, o + 1, 10], r, lo=0),
                    explain=f"Break one ten into 10 ones: {t - 1} tens and {o} + 10 = {ans} ones.")
    B.fill(regroup_tens, 4)

    # ================================================= NUMBER OPERATIONS (110)
    def add20(r):
        a = r.randint(4, 9)
        b = r.randint(max(2, 11 - a), 9)
        s = a + b
        return dict(category=NO, skill="add-within-20", diff=38 + (s > 14) * 6, stem="Add.", problem=f"{a} + {b} = ___",
                    answer=s, distractors=num_distractors(s, [s - 1, s + 1, abs(a - b), s + 10], r, lo=0),
                    explain=f"Make a ten: {a} + {10 - a} = 10, then add {b - (10 - a)} more = {s}." if b >= 10 - a else f"{a} + {b} = {s}.")
    B.fill(add20, 10)

    def sub20(r):
        a = r.randint(11, 18)
        b = r.randint(a - 9, 9)
        d = a - b
        return dict(category=NO, skill="subtract-within-20", diff=45, stem="Subtract.", problem=f"{a} − {b} = ___",
                    answer=d, distractors=num_distractors(d, [d + 1, d - 1, a + b, buggy_sub(a, b)], r, lo=0),
                    explain=f"Count up from {b} to {a}: that is {d}. Or take {a - 10} to get to 10, then {b - (a - 10)} more.")
    B.fill(sub20, 10)

    def add2d1d(r):
        a = r.randint(21, 88)
        b = r.randint(10 - a % 10 if a % 10 else 2, 9)
        s = a + b
        return dict(category=NO, skill="add-two-digit", diff=55, stem="Add.", problem=f"{a} + {b} = ___", answer=s,
                    distractors=num_distractors(s, [s - 10, s + 1, no_carry_add(a, b), s + 10], r, lo=0),
                    explain=f"{a} + {b}: get to the next ten, then add the rest = {s}.")
    B.fill(add2d1d, 10)

    def add2d2d(r):
        carry = r.random() < .66
        while True:
            a, b = r.randint(14, 69), r.randint(13, 39)
            if ((a % 10 + b % 10) >= 10) == carry and a + b < 100:
                break
        s = a + b
        return dict(category=NO, skill="add-two-digit", diff=70 if carry else 58, stem="Add.", problem=f"{a} + {b} = ___",
                    answer=s, distractors=num_distractors(s, [no_carry_add(a, b), s + 10, s - 1, s + 1], r, lo=0),
                    explain=f"Tens: {a // 10 * 10} + {b // 10 * 10} = {a // 10 * 10 + b // 10 * 10}. Ones: {a % 10} + {b % 10} = {a % 10 + b % 10}. Total {s}.")
    B.fill(add2d2d, 15)

    def sub2d(r):
        borrow = r.random() < .66
        while True:
            a, b = r.randint(31, 95), r.randint(12, 48)
            if a > b + 5 and ((a % 10) < (b % 10)) == borrow:
                break
        d = a - b
        bug = buggy_sub(a, b)
        return dict(category=NO, skill="subtract-two-digit", diff=76 if borrow else 62, stem="Subtract.",
                    problem=f"{a} − {b} = ___", answer=d,
                    distractors=num_distractors(d, [bug, d + 10, d - 1, a + b], r, lo=0),
                    explain=(f"You need to regroup: break a ten so the ones become {a % 10 + 10}. {a} − {b} = {d}." if borrow
                             else f"Tens: {a // 10} − {b // 10} = {a // 10 - b // 10}. Ones: {a % 10} − {b % 10} = {a % 10 - b % 10}. Answer {d}."))
    B.fill(sub2d, 15)

    def three_digit(r):
        k = r.choice(["add100", "sub100", "add10", "sub10", "addmix", "submix"])
        if k == "add100":
            a, b = r.randint(1, 6) * 100 + r.randint(0, 99), r.randint(1, 3) * 100
            ans, sym = a + b, "+"
        elif k == "sub100":
            a, b = r.randint(4, 9) * 100 + r.randint(0, 99), r.randint(1, 3) * 100
            ans, sym = a - b, "−"
        elif k == "add10":
            a, b = r.randint(110, 860), r.randint(2, 9) * 10
            ans, sym = a + b, "+"
        elif k == "sub10":
            a, b = r.randint(250, 990), r.randint(2, 9) * 10
            ans, sym = a - b, "−"
        elif k == "addmix":
            a, b = r.randint(120, 540), r.randint(110, 340)
            ans, sym = a + b, "+"
        else:
            a, b = r.randint(560, 990), r.randint(110, 430)
            ans, sym = a - b, "−"
        ds = [ans + 100, ans - 10, no_carry_add(a, b) if sym == "+" else buggy_sub(a, b), ans + 10]
        return dict(category=NO, skill="add-subtract-within-1000", diff=82 if "mix" in k else 76, stem="Solve.",
                    problem=f"{a} {sym} {b} = ___", answer=ans, distractors=num_distractors(ans, ds, r, lo=0),
                    explain=f"Work place by place (hundreds, tens, ones): {ans}.")
    B.fill(three_digit, 20)

    def three_addends(r):
        a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)
        s = a + b + c
        hint = ""
        for x, y, z in ((a, b, c), (a, c, b), (b, c, a)):
            if x + y == 10:
                hint = f"Find a ten first: {x} + {y} = 10, then add {z}."
        return dict(category=NO, skill="add-three-numbers", diff=55, stem="Add.", problem=f"{a} + {b} + {c} = ___",
                    answer=s, distractors=num_distractors(s, [a + b, s - 1, s + 1, b + c], r, lo=0),
                    explain=hint or f"Add two numbers, then the third: {s}.")
    B.fill(three_addends, 8)

    def arrays(r):
        rows, cols = r.randint(2, 5), r.randint(3, 6)
        tot = rows * cols
        if r.random() < .5:
            return dict(category=NO, skill="arrays", diff=68, stem="How many dots are in the array?", answer=tot,
                        distractors=num_distractors(tot, [rows + cols, tot + cols, tot - rows], r, lo=1),
                        image=S.array_pic(rows, cols, color=r.choice([S.PURPLE, S.TEAL, S.RED, S.GREEN])),
                        explain=f"{rows} rows of {cols}: " + " + ".join([str(cols)] * rows) + f" = {tot}.")
        ans = " + ".join([str(cols)] * rows)
        ds = [" + ".join([str(rows)] * (rows + 1)) if rows + 1 != cols else " + ".join([str(cols + 1)] * rows),
              f"{rows} + {cols}", " + ".join([str(cols)] * (rows + 1))]
        if len(set(ds + [ans])) < 4:
            return None
        return dict(category=NO, skill="arrays", diff=74, stem="Which addition sentence matches the rows of the array?",
                    answer=ans, distractors=ds, image=S.array_pic(rows, cols, color=r.choice([S.BLUE, S.ORANGE, S.PINK])),
                    explain=f"There are {rows} rows with {cols} in each row: {ans} = {tot}.")
    B.fill(arrays, 10)

    def equal_groups(r):
        g, k = r.randint(2, 5), r.randint(2, 5)
        if g == k:
            return None
        tot = g * k
        return dict(category=NO, skill="equal-groups", diff=70, stem=f"How many in all?",
                    problem=f"{g} groups of {k}", answer=tot,
                    distractors=num_distractors(tot, [g + k, tot + k, tot - g], r, lo=1),
                    explain=f"{g} groups of {k} = " + " + ".join([str(k)] * g) + f" = {tot}.")
    B.fill(equal_groups, 6)

    def vertical(r):
        if r.random() < .5:
            a, b = r.randint(25, 68), r.randint(15, 29)
            if (a % 10 + b % 10) < 10:
                return None
            ans, sym, bug = a + b, "+", no_carry_add(a, b)
        else:
            a, b = r.randint(42, 93), r.randint(15, 38)
            if a % 10 >= b % 10:
                return None
            ans, sym, bug = a - b, "−", buggy_sub(a, b)
        prob = f"  {a}\n{sym} {b}\n─────"
        return dict(category=NO, skill="add-two-digit" if sym == "+" else "subtract-two-digit", diff=74, stem="Solve.",
                    problem=prob, answer=ans, distractors=num_distractors(ans, [bug, ans + 10, ans - 10], r, lo=0),
                    audio=f"Solve. {a} {'plus' if sym == '+' else 'minus'} {b}.",
                    explain=f"Start with the ones column and regroup: {ans}.")
    B.fill(vertical, 6)

    # ================================================= OPERATIONS / WORD PROBLEMS (100)
    def wp(skill, diff, stem, ans, ds, explain):
        return dict(category=OP, skill=skill, diff=diff, stem=stem, answer=ans, distractors=ds, explain=explain)

    def join_result(r):
        n, t = r.choice(NAMES), r.choice(THINGS)
        a, b = r.randint(6, 19), r.randint(3, 12)
        s = a + b
        st = r.choice([
            f"{n} had {a} {t}. {n} got {b} more {t}. How many {t} does {n} have now?",
            f"There are {a} {t} on the table. {n} puts {b} more on the table. How many {t} are on the table now?",
            f"{n} found {a} {t} in the morning and {b} {t} after lunch. How many {t} did {n} find in all?"])
        return wp("addition-word-problem", 45 + (s > 20) * 8, st, s, num_distractors(s, [a - b if a > b else b - a, s + 1, s - 1, s + 10], r, lo=0),
                  f"Put together: {a} + {b} = {s}.")
    B.fill(join_result, 8)

    def join_change(r):
        n, t = r.choice(NAMES), r.choice(THINGS)
        a, b = r.randint(5, 20), r.randint(3, 15)
        c = a + b
        st = r.choice([
            f"{n} had {a} {t}. Then {n} found some more. Now {n} has {c} {t}. How many {t} did {n} find?",
            f"There were {a} {t} in a box. {n} added some more. Now there are {c} {t} in the box. How many {t} did {n} add?",
            f"{n} needs {c} {t}. {n} already has {a}. How many more {t} does {n} need?"])
        return wp("missing-part-word-problem", 62 + (c > 20) * 6, st, b, num_distractors(b, [c, a + c, b + 1, b - 1], r, lo=1),
                  f"Find the missing part: {a} + ? = {c}. Count up from {a} to {c}, or {c} − {a} = {b}.")
    B.fill(join_change, 12)

    def start_unknown(r):
        n, t = r.choice(NAMES), r.choice(THINGS)
        a, b = r.randint(6, 20), r.randint(3, 12)
        if r.random() < .5:
            c = a + b
            st = f"{n} had some {t}. Then {n} got {b} more. Now {n} has {c} {t}. How many {t} did {n} have at the start?"
            return wp("start-unknown-word-problem", 74, st, a, num_distractors(a, [c + b, c, b, a + 1], r, lo=1),
                      f"Work backward: {c} − {b} = {a}.")
        c = a
        start = a + b
        st = f"{n} had some {t}. {n} gave {b} of them away. Now {n} has {c} {t} left. How many {t} did {n} have at the start?"
        return wp("start-unknown-word-problem", 78, st, start, num_distractors(start, [c - b if c > b else c + 1, c, b, start + 1], r, lo=1),
                  f"Work backward: add back what was given away. {c} + {b} = {start}.")
    B.fill(start_unknown, 10)

    def separate(r):
        n, t = r.choice(NAMES), r.choice(THINGS)
        if r.random() < .55:
            a = r.randint(11, 30)
            b = r.randint(3, a - 3)
            d = a - b
            st = r.choice([
                f"{n} had {a} {t}. {n} gave {b} to a friend. How many {t} does {n} have left?",
                f"There were {a} {t} in a jar. {n} took out {b}. How many {t} are still in the jar?",
                f"{a} {t} were on a shelf. {b} fell off. How many {t} are still on the shelf?"])
            return wp("subtraction-word-problem", 48 + (a > 20) * 8, st, d, num_distractors(d, [a + b, d + 1, d - 1, b], r, lo=0),
                      f"Take away: {a} − {b} = {d}.")
        a = r.randint(12, 30)
        c = r.randint(3, a - 3)
        b = a - c
        st = f"{n} had {a} {t}. {n} gave some to friends. Now {n} has {c} {t} left. How many {t} did {n} give away?"
        return wp("missing-part-word-problem", 66, st, b, num_distractors(b, [a + c, c, b + 1, a], r, lo=1),
                  f"{a} − ? = {c}. Count back or think {c} + ? = {a}. The answer is {b}.")
    B.fill(separate, 16)

    def compare_diff(r):
        n, m = two(r)
        t = r.choice(THINGS)
        a = r.randint(9, 40)
        b = r.randint(3, a - 2)
        d = a - b
        if r.random() < .5:
            st = f"{n} has {a} {t}. {m} has {b} {t}. How many more {t} does {n} have than {m}?"
        else:
            st = f"{n} has {a} {t}. {m} has {b} {t}. How many fewer {t} does {m} have than {n}?"
        return wp("compare-word-problem", 60 + (a > 20) * 8, st, d, num_distractors(d, [a + b, a, b, d + 1], r, lo=1),
                  f"Compare by subtracting: {a} − {b} = {d}.")
    B.fill(compare_diff, 14)

    def compare_unknown(r):
        n, m = two(r)
        t = r.choice(THINGS)
        if r.random() < .55:
            b, d = r.randint(5, 25), r.randint(3, 12)
            ans = b + d
            st = f"{m} has {b} {t}. {n} has {d} more {t} than {m}. How many {t} does {n} have?"
            return wp("compare-word-problem", 68, st, ans, num_distractors(ans, [b - d if b > d else d - b, d, b, ans + 1], r, lo=1),
                      f"{n} has {d} MORE than {b}: {b} + {d} = {ans}.")
        a, d = r.randint(12, 30), r.randint(3, 9)
        ans = a - d
        st = f"{n} has {a} {t}. {m} has {d} fewer {t} than {n}. How many {t} does {m} have?"
        return wp("compare-word-problem", 76, st, ans, num_distractors(ans, [a + d, a, d, ans - 1], r, lo=1),
                  f"Fewer means less, so subtract: {a} − {d} = {ans}. (The word 'fewer' does not always mean add!)")
    B.fill(compare_unknown, 14)

    def two_step(r):
        n, m = two(r)
        t = r.choice(THINGS)
        k = r.choice([0, 1, 2, 3])
        if k == 0:
            a, b, c = r.randint(8, 20), r.randint(4, 12), r.randint(3, 9)
            ans = a + b - c
            st = f"{n} had {a} {t}. {n} got {b} more, then gave {c} to {m}. How many {t} does {n} have now?"
            ds = [a + b, a + b + c, a - c]
            ex = f"Step 1: {a} + {b} = {a + b}. Step 2: {a + b} − {c} = {ans}."
        elif k == 1:
            a, b, c = r.randint(5, 15), r.randint(5, 15), r.randint(3, 9)
            ans = a + b - c
            st = f"{n} has {a} red {t} and {b} blue {t}. {n} gives {c} of them to {m}. How many {t} does {n} have left?"
            ds = [a + b, a + b + c, b - c if b > c else a - c]
            ex = f"Step 1: {a} + {b} = {a + b}. Step 2: {a + b} − {c} = {ans}."
        elif k == 2:
            a, b, c = r.randint(15, 30), r.randint(3, 9), r.randint(3, 9)
            ans = a - b + c
            st = f"There are {a} kids on a bus. At the first stop, {b} kids get off. At the next stop, {c} kids get on. How many kids are on the bus now?"
            ds = [a - b - c, a + b + c, a - b]
            ex = f"Step 1: {a} − {b} = {a - b}. Step 2: {a - b} + {c} = {ans}."
        else:
            a, d, c = r.randint(6, 14), r.randint(2, 6), r.randint(0, 0)
            ans = a + (a + d)
            st = f"{n} picked {a} {t}. {m} picked {d} more than {n}. How many {t} did they pick in all?"
            ds = [a + d, a + a, a + d + d]
            ex = f"Step 1: {m} picked {a} + {d} = {a + d}. Step 2: {a} + {a + d} = {ans}."
        return wp("two-step-word-problem", 84, st, ans, num_distractors(ans, ds, r, lo=0), ex)
    B.fill(two_step, 16)

    ITEMS = ["pencil", "eraser", "sticker", "toy car", "bookmark", "yo-yo", "ball", "notebook", "ruler", "marker"]

    def money_wp(r):
        n = r.choice(NAMES)
        i1, i2 = r.sample(ITEMS, 2)
        if r.random() < .5:
            a, b = r.randint(15, 60), r.randint(10, 35)
            ans = a + b
            st = f"A {i1} costs {a}¢. A {i2} costs {b}¢. How much do they cost together?"
            ex = f"{a}¢ + {b}¢ = {ans}¢."
            ds = [a - b if a > b else b - a, ans + 10, no_carry_add(a, b)]
        else:
            a = r.choice([50, 75, 90, 100, 60, 80])
            b = r.randint(15, a - 10)
            ans = a - b
            st = f"{n} has {a}¢. A {i1} costs {b}¢. How much money will {n} have left after buying the {i1}?"
            ex = f"{a}¢ − {b}¢ = {ans}¢."
            ds = [a + b, buggy_sub(a, b), ans + 10]
        return dict(category=OP, skill="money-word-problem", diff=72, stem=st, answer=f"{ans}¢",
                    distractors=[f"{x}¢" for x in num_distractors(ans, ds, r, lo=1)], explain=ex)
    B.fill(money_wp, 6)

    def groups_wp(r):
        g, k = r.randint(2, 5), r.randint(2, 6)
        t = r.choice(THINGS)
        box = r.choice(["boxes", "bags", "plates", "baskets", "jars"])
        ans = g * k
        st = f"There are {g} {box}. Each one has {k} {t}. How many {t} are there in all?"
        return dict(category=OP, skill="equal-groups", diff=74, stem=st, answer=ans,
                    distractors=num_distractors(ans, [g + k, ans + k, ans - k], r, lo=1),
                    explain=f"{g} groups of {k}: " + " + ".join([str(k)] * g) + f" = {ans}.")
    B.fill(groups_wp, 4)

    # ================================================= ALGEBRAIC THINKING (80)
    def missing(r):
        k = r.choice(["a", "b", "s", "m"])
        if k == "a":
            b, s = r.randint(3, 9), r.randint(11, 18)
            a = s - b
            prob, ans = f"___ + {b} = {s}", a
            ds = [s + b, s, a + 1]
        elif k == "b":
            a, s = r.randint(4, 9), r.randint(11, 18)
            b = s - a
            prob, ans = f"{a} + ___ = {s}", b
            ds = [s + a, s, b - 1]
        elif k == "s":
            a, c = r.randint(11, 18), r.randint(3, 9)
            b = a - c
            prob, ans = f"{a} − ___ = {c}", b
            ds = [a + c, c, b + 1]
        else:
            b, c = r.randint(3, 9), r.randint(4, 12)
            a = b + c
            prob, ans = f"___ − {b} = {c}", a
            ds = [c - b if c > b else b - c, c, a - 1]
        return dict(category=AT, skill="missing-number", diff=62 if k in "ab" else 70, stem="What number goes in the blank?",
                    problem=prob, answer=ans, distractors=num_distractors(ans, ds, r, lo=0),
                    explain=f"Try the answer in the blank: it must make both sides balance. The answer is {ans}.")
    B.fill(missing, 14)

    def equal_sign(r):
        a, b = r.randint(3, 9), r.randint(2, 9)
        c = r.randint(1, a + b - 1)
        ans = a + b - c
        if ans <= 0 or ans == c:
            return None
        return dict(category=AT, skill="equal-sign", diff=80, stem="What number makes this true?",
                    problem=f"{a} + {b} = {c} + ___", answer=ans,
                    distractors=num_distractors(ans, [a + b, a + b + c, ans + 1], r, lo=0),
                    explain=f"The = sign means both sides are worth the same. {a} + {b} = {a + b}, so {c} + ? must also be {a + b}. ? = {ans}. (Answering {a + b} is the common mistake.)")
    B.fill(equal_sign, 10)

    def fact_family(r):
        a, b = r.randint(3, 9), r.randint(3, 9)
        if a == b:
            return None
        s = a + b
        ans = r.choice([f"{s} − {a} = {b}", f"{b} + {a} = {s}", f"{s} − {b} = {a}"])
        ds = [f"{s} + {a} = {s + a}", f"{a} − {b} = {a - b}" if a > b else f"{b} − {a} = {b - a}", f"{s} − {a} = {b + 1}"]
        return dict(category=AT, skill="fact-families", diff=60,
                    stem=f"Which number sentence belongs in the same fact family as {a} + {b} = {s}?",
                    answer=ans, distractors=ds,
                    explain=f"A fact family uses the same three numbers: {a}, {b}, and {s}.")
    B.fill(fact_family, 8)

    def number_rule(r):
        step = r.choice([2, 3, 4, 5, 10, -2, -3, -5, -10])
        start = r.randint(1, 20) if step > 0 else r.randint(40, 90)
        seq = [start + i * step for i in range(4)]
        if r.random() < .5:
            ans = f"add {step}" if step > 0 else f"subtract {-step}"
            pool = [f"add {abs(step) + 1}", f"add {abs(step) - 1}" if abs(step) > 2 else f"add {abs(step) + 2}",
                    f"subtract {abs(step)}" if step > 0 else f"add {abs(step)}", f"subtract {abs(step) + 1}"]
            pool = [p for p in pool if p != ans]
            return dict(category=AT, skill="number-patterns", diff=66, stem="What is the rule for this pattern?",
                        problem=", ".join(map(str, seq)), answer=ans, distractors=pool[:3],
                        explain=f"Each number is {abs(step)} {'more' if step > 0 else 'less'} than the one before.")
        nxt = start + 4 * step
        return dict(category=AT, skill="number-patterns", diff=60 if abs(step) in (2, 5, 10) else 70,
                    stem="What number comes next?", problem=", ".join(map(str, seq)) + ", ___", answer=nxt,
                    distractors=num_distractors(nxt, [nxt + (1 if step > 0 else -1), seq[-1] + 1, nxt + step], r, lo=0),
                    explain=f"The rule is {'add' if step > 0 else 'subtract'} {abs(step)}. {seq[-1]} {'+' if step > 0 else '−'} {abs(step)} = {nxt}.")
    B.fill(number_rule, 10)

    CIRC = ["🔴", "🔵", "🟢", "🟡", "🟣", "🟠"]
    SQR = ["🟥", "🟦", "🟩", "🟨", "🟪", "🟧"]

    def color_pattern(r):
        pool = r.sample(CIRC + SQR + ["⭐", "🔺", "❤️"], 4)
        a, b, c, d = pool
        kind = r.choice(["AB", "ABB", "AABB", "ABC", "ABBC", "AAB"])
        unit = {"AB": [a, b], "ABB": [a, b, b], "AABB": [a, a, b, b], "ABC": [a, b, c], "ABBC": [a, b, b, c], "AAB": [a, a, b]}[kind]
        L = len(unit) * 2 + r.randint(1, len(unit) - 1 if len(unit) > 1 else 1)
        seq = [unit[i % len(unit)] for i in range(L)]
        ans = unit[L % len(unit)]
        ds = [x for x in [a, b, c, d] if x != ans][:3]
        diff = {"AB": 25, "AAB": 35, "ABB": 35, "AABB": 42, "ABC": 40, "ABBC": 50}[kind]
        return dict(category=AT, skill="repeating-patterns", diff=diff, stem="What comes next in the pattern?",
                    problem=" ".join(seq) + "  ___", answer=ans, distractors=ds,
                    audio="Look at the pattern. What comes next?",
                    explain=f"The part that repeats is: {' '.join(unit)}.")
    B.fill(color_pattern, 12)

    def in_out(r):
        add = r.randint(2, 9) * r.choice([1, 1, 10]) if r.random() < .8 else r.randint(2, 6)
        ins = sorted(r.sample(range(1, 30), 4))
        outs = [x + add for x in ins]
        ans = outs[-1]
        prob = "In:   " + "   ".join(map(str, ins)) + "\nOut:  " + "   ".join(map(str, outs[:3])) + "   ___"
        return dict(category=AT, skill="input-output", diff=74, stem="Find the rule. What is the missing Out number?",
                    problem=prob, answer=ans, distractors=num_distractors(ans, [ins[-1] + 1, outs[2] + add, ans + 1], r, lo=0),
                    audio="Look at the In and Out table. Find the rule. What is the missing Out number?",
                    explain=f"The rule is add {add}: {ins[-1]} + {add} = {ans}.")
    B.fill(in_out, 8)

    def same_sum(r):
        a, b = r.randint(4, 9), r.randint(5, 9)
        if a == b:
            return None
        s = a + b
        ans = r.choice([f"{b} + {a}", f"10 + {s - 10}", f"{a + 1} + {b - 1}"])
        ds = [f"{a} + {a}", f"{b} − {a}" if b > a else f"{a} − {b}", f"{a} + {b + 1}"]
        if ans in ds:
            return None
        return dict(category=AT, skill="properties-of-addition", diff=64, stem=f"Which has the same total as {a} + {b}?",
                    answer=ans, distractors=ds,
                    explain=f"{a} + {b} = {s}, and {ans} = {s} too.")
    B.fill(same_sum, 10)

    def true_sentence(r):
        a, b = r.randint(6, 15), r.randint(3, 9)
        k = r.choice(["add", "sub", "mix"])
        if k == "add":
            ans = f"{a} + {b} = {a + b}"
            ds = [f"{a} + {b} = {a + b + 1}", f"{a} + {b} = {a + b - 1}", f"{a} − {b} = {a + b}"]
        elif k == "sub":
            ans = f"{a + b} − {b} = {a}"
            ds = [f"{a + b} − {b} = {a + 1}", f"{a + b} − {a} = {a}", f"{a} − {b} = {a + b}"]
        else:
            ans = f"{a} + {b} = {b} + {a}"
            ds = [f"{a} + {b} = {a} − {b}", f"{a} − {b} = {b} − {a}", f"{a} + {b} = {a + b} + {b}"]
        return dict(category=AT, skill="true-false-equations", diff=66, stem="Which number sentence is true?",
                    answer=ans, distractors=ds, explain=f"Check each side. Only {ans} has the same value on both sides.")
    B.fill(true_sentence, 8)

    # ================================================= GEOMETRIC CONCEPTS (70)
    NAMES2D = ["triangle", "square", "rectangle", "pentagon", "hexagon", "octagon", "trapezoid", "rhombus", "circle"]

    def name_shape(r):
        nm = r.choice(NAMES2D)
        rot = r.choice([0, 0, 15, 30, 45, 90, 180]) if nm != "circle" else 0
        skinny = nm == "triangle" and r.random() < .5
        col = r.choice(list(S.COLORS.values()))
        ds = r.sample([x for x in NAMES2D if x != nm and not (nm == "square" and x == "rhombus") and not (nm == "rhombus" and x == "square")], 3)
        diff = {"triangle": 25, "square": 25, "rectangle": 30, "circle": 15, "pentagon": 45, "hexagon": 42,
                "octagon": 50, "trapezoid": 55, "rhombus": 55}[nm] + (8 if rot or skinny else 0)
        return dict(category=GE, skill="identify-shapes", diff=diff, stem="What is the name of this shape?",
                    answer=nm, distractors=ds, image=S.shape(nm, col, rot, skinny=skinny),
                    explain=f"It is a {nm}. Turning a shape does not change its name — count the sides and corners.")
    B.fill(name_shape, 14)

    SIDES = {"triangle": 3, "square": 4, "rectangle": 4, "pentagon": 5, "hexagon": 6, "octagon": 8, "trapezoid": 4, "rhombus": 4}

    def sides(r):
        nm = r.choice(list(SIDES))
        what = r.choice(["sides", "vertices (corners)"])
        n = SIDES[nm]
        if r.random() < .5:
            return dict(category=GE, skill="shape-attributes", diff=40 + (n > 4) * 8, stem=f"How many {what} does this shape have?",
                        answer=n, distractors=num_distractors(n, [n + 1, n - 1, n + 2], r, lo=2),
                        image=S.shape(nm, r.choice(list(S.COLORS.values())), r.choice([0, 30, 90])),
                        explain=f"Count them: {n}. Any closed shape with straight sides has as many corners as sides.")
        return dict(category=GE, skill="shape-attributes", diff=52, stem=f"How many {what} does a {nm} have?",
                    answer=n, distractors=num_distractors(n, [n + 1, n - 1, n + 2], r, lo=2),
                    explain=f"A {nm} has {n} sides and {n} vertices.")
    B.fill(sides, 10)

    SOLIDS = ["cube", "sphere", "cone", "cylinder", "rectangular prism", "pyramid"]

    def solid_name(r):
        nm = r.choice(SOLIDS)
        ds = r.sample([x for x in SOLIDS if x != nm] + ["circle", "square"], 3)
        if nm == "sphere" and "circle" not in ds:
            ds[0] = "circle"
        if nm == "cube" and "square" not in ds:
            ds[0] = "square"
        return dict(category=GE, skill="3d-shapes", diff=40 + (nm in ("rectangular prism", "pyramid")) * 10,
                    stem="What is the name of this solid shape?", answer=nm, distractors=ds,
                    image=S.solid(nm, r.choice([S.ORANGE, S.BLUE, S.GREEN, S.PURPLE, S.TEAL])),
                    explain=f"It is a {nm}. Solid (3D) shapes have different names from flat shapes.")
    B.fill(solid_name, 8)

    OBJ3D = {"cylinder": ["🥫", "🔋", "🪵"], "sphere": ["⚽", "🏀", "🌍", "🍊"], "cube": ["🎲", "🧊"],
             "cone": ["🍦", "🎉"], "rectangular prism": ["📦", "🧱", "📕"]}

    def solid_obj(r):
        nm = r.choice(list(OBJ3D))
        ans = r.choice(OBJ3D[nm])
        others = [r.choice(v) for k, v in OBJ3D.items() if k != nm]
        ds = r.sample(others, 3)
        return dict(category=GE, skill="3d-shapes", diff=38, stem=f"Which object is shaped like a {nm}?",
                    answer=ans, distractors=ds, explain=f"A {nm}: {ans}.")
    B.fill(solid_obj, 8)

    FACES = [("How many faces does a cube have?", "6", ["4", "8", "12"], "A cube has 6 square faces — like a number cube."),
             ("How many flat faces does a cylinder have?", "2", ["0", "1", "3"], "A cylinder has 2 flat circle faces, top and bottom."),
             ("Which solid shape has no flat faces?", "sphere", ["cone", "cylinder", "cube"], "A sphere is round all over, so it has no flat faces."),
             ("Which solid shape has exactly one flat face shaped like a circle?", "cone", ["cylinder", "sphere", "cube"], "A cone has one circle face (the bottom) and a point."),
             ("How many edges does a cube have?", "12", ["6", "8", "4"], "A cube has 12 edges: 4 on top, 4 on the bottom, 4 going up and down."),
             ("How many vertices (corners) does a cube have?", "8", ["6", "12", "4"], "A cube has 8 corners: 4 on top, 4 on the bottom."),
             ("Which solid shape can roll AND stack?", "cylinder", ["sphere", "cube", "pyramid"], "A cylinder rolls on its curved side and stacks on its flat faces."),
             ("What flat shape are the faces of a cube?", "square", ["triangle", "circle", "rectangle that is not a square"], "All 6 faces of a cube are squares.")]
    for st, a, ds, ex in FACES:
        B.add(GE, "3d-shapes", 66, st, a, ds, explain=ex)

    def partition(r):
        parts = r.choice([2, 3, 4])
        word = {2: "halves", 3: "thirds", 4: "fourths"}[parts]
        correct = r.randint(0, 3)
        pics = []
        for i in range(4):
            if i == correct:
                pics.append(S.fraction_shape("circle", parts, 1, S.YELLOW))
            else:
                pics.append(S.fraction_shape("rect", parts, 1, S.YELLOW, equal=False) if i % 2 else
                            S.fraction_shape("circle", [p for p in (2, 3, 4) if p != parts][r.randint(0, 1)], 1, S.YELLOW))
        L = "ABCD"
        return dict(category=GE, skill="partition-shapes", diff=64,
                    stem=f"Which shape shows {word} — equal parts with ONE part shaded?", answer=L[correct],
                    distractors=[x for x in L if x != L[correct]], image=S.panels(pics, pw=140, ph=110), fixed_order=True,
                    explain=f"{word.capitalize()} = {parts} equal parts. Only shape {L[correct]} has {parts} equal parts.")
    B.fill(partition, 8)

    def position(r):
        rel = r.choice(["above", "below", "beside", "inside"])
        box = "<rect x='90' y='70' width='80' height='60' fill='#A1887F' stroke='#4E342E' stroke-width='3'/>"
        pos = {"above": (130, 40), "below": (130, 160), "beside": (205, 100), "inside": (130, 104)}[rel]
        ball = f"<circle cx='{pos[0]}' cy='{pos[1]}' r='18' fill='{S.RED}' stroke='#7f0000' stroke-width='2'/>"
        body = (ball + box) if rel != "inside" else (box + ball.replace("r='18'", "r='16'"))
        img = S.svg(260, 190, body)
        ds = [x for x in ["above", "below", "beside", "inside", "behind"] if x != rel]
        r.shuffle(ds)
        return dict(category=GE, skill="positional-words", diff=22, stem="Where is the red ball?",
                    answer=f"{rel} the box", distractors=[f"{x} the box" for x in ds[:3]], image=img,
                    explain=f"The ball is {rel} the box.")
    B.fill(position, 4, tries=200)

    COMPOSE = [("Two squares are put side by side. What shape do they make?", "rectangle", ["triangle", "circle", "hexagon"],
                "Two squares together make a long rectangle."),
               ("Two triangles that are the same can be put together to make which shape?", "square", ["circle", "pentagon", "octagon"],
                "Two matching right triangles make a square (or rectangle)."),
               ("How many triangles like these can fit together to make a hexagon? (Pattern blocks: green triangles and a yellow hexagon)", "6", ["3", "4", "8"],
                "Six green triangles cover one yellow hexagon."),
               ("How many trapezoids (red pattern blocks) make one hexagon?", "2", ["3", "4", "6"], "Two red trapezoids make one yellow hexagon."),
               ("A square is cut in half from corner to corner. What two shapes do you get?", "two triangles", ["two squares", "two circles", "two rectangles"],
                "A line from corner to corner cuts a square into two triangles.")]
    for st, a, ds, ex in COMPOSE:
        B.add(GE, "compose-shapes", 58, st, a, ds, explain=ex)

    def count_squares(r):
        rows, cols = r.randint(2, 4), r.randint(3, 6)
        tot = rows * cols
        miss = set()
        if r.random() < .4:
            miss = {(r.randint(0, rows - 1), r.randint(0, cols - 1))}
        n = tot - len(miss)
        return dict(category=GE, skill="area-squares", diff=60 + len(miss) * 8, stem="How many small squares make this shape?",
                    answer=n, distractors=num_distractors(n, [rows + cols, n + 1, tot + cols], r, lo=1),
                    image=S.grid_squares(rows, cols, r.choice([S.TEAL, S.ORANGE, S.PURPLE, S.GREEN]), missing=miss),
                    explain=f"{rows} rows of {cols} = {tot}" + (f", minus 1 missing = {n}." if miss else "."))
    B.fill(count_squares, 5)

    # ================================================= MEASUREMENT & DATA (80)
    def tfmt(h, m):
        return f"{h}:{m:02d}"

    def clock_q(r, level):
        h = r.randint(1, 12)
        if level == 0:
            m = 0
        elif level == 1:
            m = 30
        else:
            m = r.choice([5, 10, 15, 20, 25, 35, 40, 45, 50, 55])
        ans = tfmt(h, m)
        nxt = h % 12 + 1
        if level == 0:
            ds = [tfmt(nxt, 0), tfmt(h, 30), f"12:{h:02d}"]
        elif level == 1:
            ds = [tfmt(nxt, 30), tfmt(h, 0), tfmt(6, h * 5 % 60) if h != 6 else tfmt(nxt, 0)]
        else:
            mm = m // 5
            ds = [tfmt(nxt, m) if m > 30 else tfmt((h - 2) % 12 + 1, m), tfmt(h, mm if mm < 10 else mm), tfmt(mm if 1 <= mm <= 12 else nxt, h * 5 % 60)]
        ds = [d for d in dict.fromkeys(ds) if d != ans]
        while len(ds) < 3:
            ds.append(tfmt(r.randint(1, 12), r.choice([0, 15, 30, 45])))
            ds = [d for d in dict.fromkeys(ds) if d != ans]
        return dict(category=ME, skill=["time-hour", "time-half-hour", "time-five-minutes"][level],
                    diff=[32, 50, 78][level], stem="What time does the clock show?", answer=ans, distractors=ds[:3],
                    image=S.clock(h, m),
                    explain=["The short (blue) hand points to the hour; the long (red) hand on 12 means o'clock.",
                             "The long hand on 6 means half past (30 minutes). The short hand is halfway past the hour.",
                             f"Count by 5s for each number the long hand passes: {m} minutes. The short hand shows the hour {h}."][level])
    B.fill(lambda r: clock_q(r, 0), 6)
    B.fill(lambda r: clock_q(r, 1), 6)
    B.fill(lambda r: clock_q(r, 2), 8)

    VAL = {"penny": 1, "nickel": 5, "dime": 10, "quarter": 25}

    def coin_count(r):
        k = r.randint(3, 6)
        kinds = sorted([r.choice(["penny", "nickel", "dime", "dime", "quarter"]) for _ in range(k)], key=lambda x: -VAL[x])
        tot = sum(VAL[x] for x in kinds)
        if tot >= 100:
            return None
        n_ = len(kinds)
        return dict(category=ME, skill="count-coins", diff=58 + ("quarter" in kinds) * 12 + (n_ > 4) * 5,
                    stem="How much money is shown?", answer=f"{tot}¢",
                    distractors=[f"{x}¢" for x in num_distractors(tot, [n_, tot + 5, tot - 5, tot + 10], r, lo=1)],
                    image=S.coins(kinds), explain="Start with the coins worth the most and count on: " +
                    ", ".join(str(sum(VAL[x] for x in kinds[:i + 1])) for i in range(n_)) + f" → {tot}¢.")
    B.fill(coin_count, 10)

    COINQ = [("Which coin is worth the most?", "quarter"), ("Which coin is worth the least?", "penny"),
             ("Which coin is worth 10 cents?", "dime"), ("Which coin is worth 5 cents?", "nickel")]
    for st, a in COINQ:
        B.add(ME, "identify-coins", 45, st, a, [x for x in VAL if x != a],
              explain="Penny 1¢, nickel 5¢, dime 10¢, quarter 25¢. The dime is small but worth more than the bigger nickel!")

    def ruler_q(r):
        unit = r.choice(["in", "cm"])
        objk = r.choice(["pencil", "crayon", "ribbon", "worm", "stick", "caterpillar"])
        if unit == "in":
            L = r.randint(2, 7)
            start = r.choice([0, 0, 1]) if L <= 6 else 0
        else:
            L = r.randint(4, 12)
            start = r.choice([0, 0, 2]) if L <= 12 else 0
        if start + L > (8 if unit == "in" else 15):
            start = 0
        word = {"in": "inches", "cm": "centimeters"}[unit]
        ds = [L + start, L + 1, L - 1] if start else [L + 1, L - 1, L + 2]
        name = objk if objk != "stick" else "stick"
        return dict(category=ME, skill="measure-length", diff=50 if not start else 72,
                    stem=f"How long is the {name}?", answer=f"{L} {word}",
                    distractors=[f"{x} {word}" for x in num_distractors(L, ds, r, lo=1)],
                    image=S.ruler(L, unit, objk, L, start),
                    explain=(f"The {name} starts at {start}, not 0! {start + L} − {start} = {L} {word}." if start
                             else f"It starts at 0 and ends at {L}: {L} {word}."))
    B.fill(ruler_q, 10)

    HEAVY = [("🍉", "🍓"), ("🎳", "🪶"), ("🐘", "🐭"), ("🧱", "🎈"), ("📚", "✏️"), ("🍍", "🍒")]

    def heavy(r):
        h, l = r.choice(HEAVY)
        side = r.choice(["left", "right"])
        left, right = (h, l) if side == "left" else (l, h)
        ask = r.choice(["heavier", "lighter"])
        ans = (h if ask == "heavier" else l)
        return dict(category=ME, skill="compare-weight", diff=24, stem=f"Look at the scale. Which object is {ask}?",
                    answer=ans, distractors=[l if ans == h else h, "They weigh the same", "You cannot tell"],
                    image=S.balance(left, right, side),
                    explain="The heavier side of a balance scale goes DOWN.")
    B.fill(heavy, 6, tries=300)

    MONTHS = [("March", 31), ("April", 30), ("May", 31), ("October", 31), ("September", 30), ("November", 30)]
    DOW = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

    def cal_q(r):
        mo, nd = r.choice(MONTHS)
        sd = r.randint(0, 6)
        k = r.choice(["dow", "week_after", "count_dow", "dow_circle"])
        if k in ("dow", "dow_circle"):
            d = r.randint(3, nd)
            ans = DOW[(sd + d - 1) % 7]
            return dict(category=ME, skill="calendar", diff=48, stem=f"What day of the week is {mo} {d}?",
                        answer=ans, distractors=[DOW[(sd + d) % 7], DOW[(sd + d - 2) % 7], DOW[(sd + d + 2) % 7]],
                        image=S.calendar(mo, sd, nd, circle=d), explain=f"Find {d} on the calendar and look up to the top of its column: {ans}.")
        if k == "week_after":
            d = r.randint(2, nd - 7)
            ans = d + 7
            return dict(category=ME, skill="calendar", diff=62, stem=f"What date is one week after {mo} {d}?",
                        answer=f"{mo} {ans}", distractors=[f"{mo} {d + 1}", f"{mo} {d + 6}" if d + 6 != ans else f"{mo} {d + 8}", f"{mo} {min(nd, d + 10)}" if d + 10 != ans else f"{mo} {d + 2}"],
                        image=S.calendar(mo, sd, nd, star=d), explain=f"One week = 7 days. Move straight down one row: {d} + 7 = {ans}.")
        wd = r.randint(0, 6)
        cnt = sum(1 for day in range(1, nd + 1) if (sd + day - 1) % 7 == wd)
        return dict(category=ME, skill="calendar", diff=58, stem=f"How many {DOW[wd]}s are in {mo}?",
                    answer=cnt, distractors=num_distractors(cnt, [7, cnt + 1, cnt - 1], r, lo=3, hi=7),
                    image=S.calendar(mo, sd, nd), explain=f"Count the dates in the {DOW[wd]} column: {cnt}.")
    B.fill(cal_q, 8)

    GRAPHS = [("Favorite Fruit", ["apple", "banana", "grape", "orange"]), ("Pets in Our Class", ["dog", "cat", "fish", "bird"]),
              ("Favorite Sport", ["soccer", "baseball", "swim", "tennis"]), ("Books Read", ["Mon", "Tue", "Wed", "Thu"]),
              ("Weather This Month", ["sunny", "rainy", "cloudy", "windy"]), ("Favorite Color", ["red", "blue", "green", "pink"])]

    def bar_q(r):
        title, cats = r.choice(GRAPHS)
        vals = r.sample(range(2, 13), 4)
        i, j = r.sample(range(4), 2)
        k = r.choice(["how_many", "most", "more", "total2", "least"])
        img = S.bar_graph(title, cats, vals, step=2 if max(vals) > 8 else 1)
        if k == "how_many":
            ans = vals[i]
            return dict(category=ME, skill="bar-graphs", diff=48, stem=f"Look at the graph. How many votes for {cats[i]}?",
                        answer=ans, distractors=num_distractors(ans, [ans + 1, ans - 1, vals[j]], r, lo=0), image=img,
                        explain=f"Follow the top of the {cats[i]} bar across to the numbers: {ans}.")
        if k in ("most", "least"):
            ans = cats[vals.index(max(vals) if k == "most" else min(vals))]
            return dict(category=ME, skill="bar-graphs", diff=45, stem=f"Which got the {k} votes?", answer=ans,
                        distractors=[c for c in cats if c != ans], image=img,
                        explain=f"The {'tallest' if k == 'most' else 'shortest'} bar is {ans}.")
        if k == "more":
            a, b = (i, j) if vals[i] > vals[j] else (j, i)
            ans = vals[a] - vals[b]
            return dict(category=ME, skill="bar-graphs", diff=68, stem=f"How many more votes did {cats[a]} get than {cats[b]}?",
                        answer=ans, distractors=num_distractors(ans, [vals[a] + vals[b], vals[a], vals[b]], r, lo=0), image=img,
                        explain=f"{vals[a]} − {vals[b]} = {ans}.")
        ans = vals[i] + vals[j]
        return dict(category=ME, skill="bar-graphs", diff=62, stem=f"How many votes did {cats[i]} and {cats[j]} get in all?",
                    answer=ans, distractors=num_distractors(ans, [abs(vals[i] - vals[j]), ans + 1, ans - 1], r, lo=0), image=img,
                    explain=f"{vals[i]} + {vals[j]} = {ans}.")
    B.fill(bar_q, 12)

    PICTO = [("Apples Picked", ["Mia", "Leo", "Ava"], "🍎"), ("Fish Caught", ["Mon", "Tue", "Wed"], "🐟"),
             ("Stars Earned", ["Kai", "Nia", "Ben"], "⭐"), ("Cars Seen", ["red", "blue", "white"], "🚗")]

    def picto_q(r):
        title, cats, e = r.choice(PICTO)
        key = r.choice([1, 2, 2])
        counts = [r.randint(1, 6) * key for _ in cats]
        if len(set(counts)) < 3:
            return None
        i, j = r.sample(range(3), 2)
        img = S.pictograph(title, cats, counts, e, key)
        if r.random() < .5:
            ans = counts[i]
            return dict(category=ME, skill="pictographs", diff=58 if key == 1 else 76, stem=f"How many for {cats[i]}? Use the key.",
                        answer=ans, distractors=num_distractors(ans, [ans // key if key > 1 else ans + 1, ans + key, ans - 1], r, lo=1), image=img,
                        explain=f"Each picture = {key}. {counts[i] // key} pictures × {key} = {ans}." if key > 1 else f"Count the pictures: {ans}.")
        a, b = (i, j) if counts[i] > counts[j] else (j, i)
        ans = counts[a] - counts[b]
        return dict(category=ME, skill="pictographs", diff=80 if key > 1 else 64, stem=f"How many more for {cats[a]} than {cats[b]}? Use the key.",
                    answer=ans, distractors=num_distractors(ans, [(counts[a] - counts[b]) // key if key > 1 else ans + 1, counts[a], ans + key], r, lo=1), image=img,
                    explain=f"{cats[a]} = {counts[a]}, {cats[b]} = {counts[b]}. {counts[a]} − {counts[b]} = {ans}.")
    B.fill(picto_q, 6)

    def tally_q(r):
        cats = r.choice([["cats", "dogs", "fish"], ["red", "blue", "green"], ["pizza", "tacos", "pasta"]])
        counts = r.sample(range(3, 14), 3)
        i = r.randrange(3)
        ans = counts[i]
        return dict(category=ME, skill="tally-charts", diff=52, stem=f"The chart shows tally marks. How many tallies for {cats[i]}?",
                    answer=ans, distractors=num_distractors(ans, [ans + 1, ans - 1, ans + 5], r, lo=1),
                    image=S.tally_chart("Class Vote", cats, counts),
                    explain="Each bundle with a line across is 5. Count by 5s, then count on the extra marks.")
    B.fill(tally_q, 4)

    return B
