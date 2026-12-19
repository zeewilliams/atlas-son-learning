"""Colored SVG picture engine for the Atlas question bank.
Every function returns a compact, self-contained <svg> string with a viewBox,
so the app can scale it to any width.
"""
import math, random

RED, BLUE, GREEN, YELLOW = "#E53935", "#1E88E5", "#43A047", "#FDD835"
ORANGE, PURPLE, PINK, TEAL = "#FB8C00", "#8E24AA", "#EC407A", "#00ACC1"
BROWN, GRAY, INK = "#8D6E63", "#9E9E9E", "#212121"
COLORS = {"red": RED, "blue": BLUE, "green": GREEN, "yellow": YELLOW,
          "orange": ORANGE, "purple": PURPLE, "pink": PINK}
FONT = "font-family='Arial,Helvetica,sans-serif'"


def svg(w, h, body):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' "
            f"width='{w}' height='{h}'>{body}</svg>")


def text(x, y, s, size=16, fill=INK, anchor="middle", weight="normal"):
    return (f"<text x='{x}' y='{y}' {FONT} font-size='{size}' fill='{fill}' "
            f"text-anchor='{anchor}' font-weight='{weight}'>{s}</text>")


def emoji_t(x, y, e, size=28):
    return (f"<text x='{x}' y='{y}' font-size='{size}' text-anchor='middle' "
            f"dominant-baseline='central'>{e}</text>")

# ---------------------------------------------------------------- shapes

def star_pts(cx, cy, r, inner=0.45, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 180 / n)
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return " ".join(pts)


def poly_pts(cx, cy, r, n, rot=-90):
    return " ".join(f"{cx + r * math.cos(math.radians(rot + i * 360 / n)):.1f},"
                    f"{cy + r * math.sin(math.radians(rot + i * 360 / n)):.1f}" for i in range(n))


def obj(kind, cx, cy, r, color):
    """One small counter object."""
    if kind == "dot":
        return f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{color}' stroke='#00000033'/>"
    if kind == "star":
        return f"<polygon points='{star_pts(cx, cy, r * 1.15)}' fill='{color}' stroke='#00000040'/>"
    if kind == "square":
        return f"<rect x='{cx - r}' y='{cy - r}' width='{2 * r}' height='{2 * r}' rx='3' fill='{color}' stroke='#00000033'/>"
    if kind == "triangle":
        return f"<polygon points='{poly_pts(cx, cy + r * .15, r * 1.15, 3)}' fill='{color}' stroke='#00000033'/>"
    if kind == "heart":
        s = r / 10
        return (f"<path transform='translate({cx},{cy}) scale({s:.2f})' fill='{color}' stroke='#00000033' "
                f"d='M0,8 C-14,-2 -9,-12 0,-5 C9,-12 14,-2 0,8 Z'/>")
    if kind == "apple":
        return (f"<g><circle cx='{cx}' cy='{cy + 1}' r='{r}' fill='{color}'/>"
                f"<rect x='{cx - 1.2}' y='{cy - r - 4}' width='2.4' height='6' fill='{BROWN}'/>"
                f"<ellipse cx='{cx + 4}' cy='{cy - r - 1}' rx='4' ry='2' fill='{GREEN}'/></g>")
    raise ValueError(kind)


def counters(n, kind="dot", color=RED, scatter=False, seed=None, r=13):
    """n objects in rows of 5 (easy) or scattered on a jittered grid (hard)."""
    rnd = random.Random(seed)
    if not scatter:
        cols = 5 if n <= 20 else 10
        rows = math.ceil(n / cols)
        w, h = cols * 36 + 16, rows * 36 + 16
        body = "".join(obj(kind, 26 + (i % cols) * 36, 26 + (i // cols) * 36, r, color) for i in range(n))
        return svg(w, h, body)
    cols = 6 if n <= 18 else 8
    rows = math.ceil(n * 1.4 / cols)
    cells = [(c, rr) for rr in range(rows) for c in range(cols)]
    rnd.shuffle(cells)
    w, h = cols * 44 + 16, rows * 44 + 16
    body = ""
    for i in range(n):
        c, rr = cells[i]
        body += obj(kind, 30 + c * 44 + rnd.randint(-7, 7), 30 + rr * 44 + rnd.randint(-7, 7), r, color)
    return svg(w, h, body)


def mixed_counters(color_counts, kind="apple", seed=None):
    """Scattered objects of several colors: {'red':4,'green':6}."""
    rnd = random.Random(seed)
    items = [c for c, k in color_counts.items() for _ in range(k)]
    rnd.shuffle(items)
    n = len(items)
    cols = 7
    rows = math.ceil(n * 1.3 / cols)
    cells = [(c, r) for r in range(rows) for c in range(cols)]
    rnd.shuffle(cells)
    body = ""
    for i, col in enumerate(items):
        c, r = cells[i]
        body += obj(kind, 30 + c * 44 + rnd.randint(-6, 6), 30 + r * 44 + rnd.randint(-6, 6), 13, COLORS[col])
    return svg(cols * 44 + 16, rows * 44 + 16, body)


def two_groups(a, b, kind_a="dot", kind_b="dot", ca=BLUE, cb=ORANGE, labels=("A", "B")):
    def grp(n, kind, col, x0):
        return "".join(obj(kind, x0 + 20 + (i % 4) * 30, 40 + (i // 4) * 30, 11, col) for i in range(n))
    rows = max(math.ceil(a / 4), math.ceil(b / 4))
    h = 60 + rows * 30
    body = (f"<rect x='4' y='4' width='140' height='{h - 8}' rx='10' fill='none' stroke='{GRAY}'/>"
            f"<rect x='160' y='4' width='140' height='{h - 8}' rx='10' fill='none' stroke='{GRAY}'/>"
            + text(74, 24, labels[0], 16, weight="bold") + text(230, 24, labels[1], 16, weight="bold")
            + grp(a, kind_a, ca, 14) + grp(b, kind_b, cb, 170))
    return svg(304, h, body)


def ten_frames(n):
    frames = max(1, math.ceil(n / 10))
    body = ""
    for f in range(frames):
        y0 = 8 + f * 78
        body += f"<rect x='8' y='{y0}' width='290' height='68' fill='#fff' stroke='{INK}' stroke-width='2'/>"
        for i in range(10):
            cx, cy = 8 + 29 + (i % 5) * 58, y0 + 17 + (i // 5) * 34
            if i % 5:
                pass
            body += f"<rect x='{8 + (i % 5) * 58}' y='{y0 + (i // 5) * 34}' width='58' height='34' fill='none' stroke='{INK}'/>"
            if f * 10 + i < n:
                body += f"<circle cx='{cx}' cy='{cy}' r='12' fill='{RED}'/>"
    return svg(306, frames * 78 + 8, body)


def base_ten(h, t, o):
    body, x = "", 8
    for _ in range(h):  # flats
        body += f"<rect x='{x}' y='8' width='80' height='80' fill='{BLUE}' stroke='{INK}'/>"
        for k in range(1, 10):
            body += (f"<line x1='{x + k * 8}' y1='8' x2='{x + k * 8}' y2='88' stroke='#ffffff88'/>"
                     f"<line x1='{x}' y1='{8 + k * 8}' x2='{x + 80}' y2='{8 + k * 8}' stroke='#ffffff88'/>")
        x += 90
    for _ in range(t):  # rods
        body += f"<rect x='{x}' y='8' width='9' height='80' fill='{GREEN}' stroke='{INK}'/>"
        for k in range(1, 10):
            body += f"<line x1='{x}' y1='{8 + k * 8}' x2='{x + 9}' y2='{8 + k * 8}' stroke='#ffffff99'/>"
        x += 14
    if o:
        x += 6
    for i in range(o):  # units in 2 columns
        body += f"<rect x='{x + (i % 2) * 12}' y='{64 - (i // 2) * 12 + 16}' width='9' height='9' fill='{ORANGE}' stroke='{INK}'/>"
    if o:
        x += 26
    return svg(max(x + 8, 60), 96, body)


def number_line(start, end, step, mark, label_every=None, show=None):
    """Ticks from start..end. Labels at ends + label_every; arrow at mark."""
    n = (end - start) // step
    w = 40 + n * 50
    body = f"<line x1='16' y1='50' x2='{w - 16}' y2='50' stroke='{INK}' stroke-width='2'/>"
    body += f"<polygon points='{w - 10},50 {w - 18},45 {w - 18},55' fill='{INK}'/><polygon points='10,50 18,45 18,55' fill='{INK}'/>"
    for i in range(n + 1):
        v = start + i * step
        x = 20 + i * 50
        body += f"<line x1='{x}' y1='42' x2='{x}' y2='58' stroke='{INK}' stroke-width='2'/>"
        labelled = (i == 0 or i == n or (label_every and (v - start) % label_every == 0) or (show and v in show))
        if labelled and v != mark:
            body += text(x, 80, v, 15)
        if v == mark:
            body += f"<polygon points='{x},38 {x - 9},18 {x + 9},18' fill='{RED}'/>"
    return svg(w, 92, body)


def fraction_shape(shape, parts, shaded, color=BLUE, equal=True):
    body = ""
    if shape == "circle":
        cx, cy, r = 70, 70, 60
        for i in range(parts):
            a0, a1 = math.radians(-90 + i * 360 / parts), math.radians(-90 + (i + 1) * 360 / parts)
            x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
            x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
            large = 1 if 360 / parts > 180 else 0
            fill = color if i < shaded else "#fff"
            body += f"<path d='M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f} Z' fill='{fill}' stroke='{INK}' stroke-width='2'/>"
        return svg(140, 140, body)
    # rectangle split into vertical strips
    W, H = 180, 90
    if equal:
        xs = [i * W / parts for i in range(parts + 1)]
    else:  # deliberately, clearly unequal parts
        w = {2: [1, 2.2], 3: [1, 1.8, 3], 4: [1, 1.6, 2.4, 3.6]}[parts]
        tot = sum(w)
        xs = [0]
        for k in w:
            xs.append(xs[-1] + k / tot * W)
    for i in range(parts):
        fill = color if i < shaded else "#fff"
        body += f"<rect x='{8 + xs[i]:.1f}' y='8' width='{xs[i + 1] - xs[i]:.1f}' height='{H}' fill='{fill}' stroke='{INK}' stroke-width='2'/>"
    return svg(W + 16, H + 16, body)


SHAPE_DEFS = {
    "triangle": 3, "square": 4, "pentagon": 5, "hexagon": 6, "octagon": 8,
}


def shape(name, color=BLUE, rot=0, size=60, skinny=False):
    """Single 2D shape, possibly rotated or in a non-standard form."""
    cx = 100 if name == "rectangle" else 80
    cy = 80
    if name == "circle":
        b = f"<circle cx='{cx}' cy='{cy}' r='{size}' fill='{color}' stroke='{INK}' stroke-width='2'/>"
    elif name == "rectangle":
        w, h = (size * 2.2, size * 0.9)
        b = f"<rect x='{cx - w / 2}' y='{cy - h / 2}' width='{w}' height='{h}' fill='{color}' stroke='{INK}' stroke-width='2' transform='rotate({rot} {cx} {cy})'/>"
    elif name == "square":
        s = size * 1.4
        b = f"<rect x='{cx - s / 2}' y='{cy - s / 2}' width='{s}' height='{s}' fill='{color}' stroke='{INK}' stroke-width='2' transform='rotate({rot} {cx} {cy})'/>"
    elif name == "rhombus":
        b = f"<polygon points='{cx},{cy - size} {cx + size * .6},{cy} {cx},{cy + size} {cx - size * .6},{cy}' fill='{color}' stroke='{INK}' stroke-width='2' transform='rotate({rot} {cx} {cy})'/>"
    elif name == "trapezoid":
        b = f"<polygon points='{cx - size * .55},{cy - size * .5} {cx + size * .55},{cy - size * .5} {cx + size},{cy + size * .5} {cx - size},{cy + size * .5}' fill='{color}' stroke='{INK}' stroke-width='2' transform='rotate({rot} {cx} {cy})'/>"
    elif name == "triangle" and skinny:
        b = f"<polygon points='{cx - size},{cy + size * .5} {cx + size},{cy + size * .5} {cx + size * .7},{cy - size * .6}' fill='{color}' stroke='{INK}' stroke-width='2' transform='rotate({rot} {cx} {cy})'/>"
    else:
        n = SHAPE_DEFS[name]
        b = f"<polygon points='{poly_pts(cx, cy, size, n, -90 + rot)}' fill='{color}' stroke='{INK}' stroke-width='2'/>"
    w = 200 if name == "rectangle" else 160
    return svg(w, 160, b)


def labeled_panels(panels, labels="ABCD", pw=150, ph=150):
    """Compose inner svg strings side by side with A/B/C/D labels."""
    body = ""
    for i, p in enumerate(panels):
        x = i * (pw + 10)
        inner = p.replace("<svg ", f"<svg x='{x}' y='26' width='{pw}' height='{ph}' ", 1)
        inner = inner.replace(f" width='", " data-w='", 1) if False else inner
        body += text(x + pw / 2, 18, labels[i], 18, weight="bold") + inner
        body += f"<rect x='{x}' y='24' width='{pw}' height='{ph + 4}' fill='none' stroke='#ddd' rx='8'/>"
    return svg(len(panels) * (pw + 10) - 10, ph + 32, body)


def _fix_nested(s, x, y, w, h):
    # replace the outer width/height of a nested svg
    head_end = s.index(">")
    head = s[:head_end]
    import re
    head = re.sub(r" width='[^']*'", "", head)
    head = re.sub(r" height='[^']*'", "", head)
    head = head.replace("<svg ", f"<svg x='{x}' y='{y}' width='{w}' height='{h}' ", 1)
    return head + s[head_end:]


def panels(svgs, labels="ABCD", pw=140, ph=120):
    body = ""
    for i, p in enumerate(svgs):
        x = i * (pw + 12)
        body += f"<rect x='{x}' y='0' width='{pw}' height='{ph + 30}' fill='#fff' stroke='#ccc' rx='8'/>"
        body += text(x + pw / 2, 20, labels[i], 17, weight="bold")
        body += _fix_nested(p, x + 6, 26, pw - 12, ph - 2)
    return svg(len(svgs) * (pw + 12) - 12, ph + 30, body)


# ---------------------------------------------------------------- 3D

def solid(name, color=ORANGE):
    c = color
    if name == "cube":
        b = (f"<polygon points='40,60 100,60 100,120 40,120' fill='{c}' stroke='{INK}' stroke-width='2'/>"
             f"<polygon points='40,60 65,35 125,35 100,60' fill='{c}' opacity='.75' stroke='{INK}' stroke-width='2'/>"
             f"<polygon points='100,60 125,35 125,95 100,120' fill='{c}' opacity='.55' stroke='{INK}' stroke-width='2'/>")
    elif name == "rectangular prism":
        b = (f"<polygon points='20,70 110,70 110,120 20,120' fill='{c}' stroke='{INK}' stroke-width='2'/>"
             f"<polygon points='20,70 45,48 135,48 110,70' fill='{c}' opacity='.75' stroke='{INK}' stroke-width='2'/>"
             f"<polygon points='110,70 135,48 135,98 110,120' fill='{c}' opacity='.55' stroke='{INK}' stroke-width='2'/>")
    elif name == "cylinder":
        b = (f"<rect x='45' y='40' width='70' height='80' fill='{c}' stroke='none'/>"
             f"<line x1='45' y1='40' x2='45' y2='120' stroke='{INK}' stroke-width='2'/><line x1='115' y1='40' x2='115' y2='120' stroke='{INK}' stroke-width='2'/>"
             f"<ellipse cx='80' cy='120' rx='35' ry='11' fill='{c}' stroke='{INK}' stroke-width='2'/>"
             f"<ellipse cx='80' cy='40' rx='35' ry='11' fill='{c}' opacity='.8' stroke='{INK}' stroke-width='2'/>")
    elif name == "cone":
        b = (f"<polygon points='80,25 45,118 115,118' fill='{c}' stroke='{INK}' stroke-width='2'/>"
             f"<ellipse cx='80' cy='118' rx='35' ry='10' fill='{c}' opacity='.8' stroke='{INK}' stroke-width='2'/>")
    elif name == "sphere":
        b = (f"<defs><radialGradient id='g{c[1:]}' cx='35%' cy='35%'><stop offset='0' stop-color='#fff'/>"
             f"<stop offset='1' stop-color='{c}'/></radialGradient></defs>"
             f"<circle cx='80' cy='78' r='48' fill='url(#g{c[1:]})' stroke='{INK}' stroke-width='2'/>")
    elif name == "pyramid":
        b = (f"<polygon points='80,22 35,110 95,125' fill='{c}' stroke='{INK}' stroke-width='2'/>"
             f"<polygon points='80,22 95,125 130,100' fill='{c}' opacity='.6' stroke='{INK}' stroke-width='2'/>")
    else:
        raise ValueError(name)
    return svg(160, 140, b)

# ---------------------------------------------------------------- time & money

def clock(h, m):
    cx = cy = 90
    r = 78
    b = (f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#fff' stroke='{INK}' stroke-width='4'/>"
         f"<circle cx='{cx}' cy='{cy}' r='{r - 6}' fill='#FFFDE7' stroke='none'/>")
    for i in range(60):
        a = math.radians(i * 6 - 90)
        r1 = r - (12 if i % 5 == 0 else 7)
        b += (f"<line x1='{cx + r1 * math.cos(a):.1f}' y1='{cy + r1 * math.sin(a):.1f}' "
              f"x2='{cx + (r - 3) * math.cos(a):.1f}' y2='{cy + (r - 3) * math.sin(a):.1f}' "
              f"stroke='{INK}' stroke-width='{2 if i % 5 == 0 else 1}'/>")
    for n in range(1, 13):
        a = math.radians(n * 30 - 90)
        b += text(f"{cx + (r - 25) * math.cos(a):.1f}", f"{cy + (r - 25) * math.sin(a) + 6:.1f}", n, 17, weight="bold")
    ha = math.radians((h % 12 + m / 60) * 30 - 90)
    ma = math.radians(m * 6 - 90)
    b += (f"<line x1='{cx}' y1='{cy}' x2='{cx + 40 * math.cos(ha):.1f}' y2='{cy + 40 * math.sin(ha):.1f}' stroke='{BLUE}' stroke-width='7' stroke-linecap='round'/>"
          f"<line x1='{cx}' y1='{cy}' x2='{cx + 62 * math.cos(ma):.1f}' y2='{cy + 62 * math.sin(ma):.1f}' stroke='{RED}' stroke-width='4' stroke-linecap='round'/>"
          f"<circle cx='{cx}' cy='{cy}' r='5' fill='{INK}'/>")
    return svg(180, 180, b)


COIN = {"penny": (20, "#C77B30", "#8A4B12", "1¢"), "nickel": (25, "#C9CED3", "#7D858C", "5¢"),
        "dime": (17, "#D7DBDF", "#7D858C", "10¢"), "quarter": (30, "#BFC5CA", "#6E767D", "25¢")}


def coin_g(kind, cx, cy, label=True):
    r, fill, edge, val = COIN[kind]
    g = (f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{fill}' stroke='{edge}' stroke-width='3'/>"
         f"<circle cx='{cx}' cy='{cy}' r='{r - 5}' fill='none' stroke='{edge}' stroke-width='1' opacity='.6'/>")
    if label:
        g += text(cx, cy + 5, val, 13 if r > 18 else 11, fill="#3E2723" if kind == "penny" else INK, weight="bold")
    return g


def coins(kinds, label=True):
    x, body = 10, ""
    for k in kinds:
        r = COIN[k][0]
        body += coin_g(k, x + r, 40, label)
        x += 2 * r + 10
    return svg(x, 80, body)


def bill(amount):
    return svg(170, 80, f"<rect x='4' y='4' width='162' height='72' rx='6' fill='#C8E6C9' stroke='#2E7D32' stroke-width='3'/>"
               f"<circle cx='85' cy='40' r='22' fill='#A5D6A7' stroke='#2E7D32'/>" + text(85, 47, f"${amount}", 20, "#1B5E20", weight="bold")
               + text(24, 24, amount, 13, "#1B5E20") + text(146, 68, amount, 13, "#1B5E20"))

# ---------------------------------------------------------------- measurement

def ruler(length_units, unit="in", obj_kind="pencil", obj_len=None, start=0):
    """Object lying above a ruler. obj_len in units; starts at `start`."""
    px = 56 if unit == "in" else 28
    n = 8 if unit == "in" else 15
    W = n * px + 76
    L = obj_len if obj_len is not None else length_units
    x0 = 20 + start * px
    x1 = x0 + L * px
    col = {"pencil": YELLOW, "crayon": PURPLE, "ribbon": PINK, "worm": "#F48FB1", "key": GRAY,
           "leaf": GREEN, "stick": BROWN, "caterpillar": GREEN}[obj_kind]
    body = ""
    if obj_kind == "pencil":
        body += (f"<rect x='{x0}' y='22' width='{L * px - 22}' height='20' fill='{col}' stroke='{INK}'/>"
                 f"<rect x='{x0}' y='22' width='10' height='20' fill='{PINK}' stroke='{INK}'/>"
                 f"<polygon points='{x1 - 22},22 {x1},32 {x1 - 22},42' fill='#F5DEB3' stroke='{INK}'/>"
                 f"<polygon points='{x1 - 7},29.5 {x1},32 {x1 - 7},34.5' fill='{INK}'/>")
    elif obj_kind == "crayon":
        body += (f"<rect x='{x0}' y='22' width='{L * px - 16}' height='20' rx='3' fill='{col}' stroke='{INK}'/>"
                 f"<polygon points='{x1 - 16},24 {x1},32 {x1 - 16},40' fill='{col}' stroke='{INK}'/>")
    elif obj_kind in ("worm", "caterpillar"):
        segs = max(3, int(L * px / 14))
        for i in range(segs):
            body += f"<circle cx='{x0 + 7 + i * (L * px - 14) / (segs - 1):.1f}' cy='32' r='8' fill='{col}' stroke='{INK}' stroke-width='.8'/>"
    else:
        body += f"<rect x='{x0}' y='24' width='{L * px}' height='16' rx='8' fill='{col}' stroke='{INK}'/>"
    body += f"<rect x='16' y='54' width='{n * px + 8}' height='46' fill='#FFF3C4' stroke='{INK}' stroke-width='1.5'/>"
    for i in range(n + 1):
        x = 20 + i * px
        body += f"<line x1='{x}' y1='54' x2='{x}' y2='74' stroke='{INK}' stroke-width='2'/>" + text(x, 92, i, 13)
        if i < n and unit == "in":
            body += f"<line x1='{x + px / 2}' y1='54' x2='{x + px / 2}' y2='66' stroke='{INK}'/>"
    body += text(20 + n * px + 30, 92, unit, 13)
    body += f"<line x1='{x0}' y1='44' x2='{x0}' y2='54' stroke='{GRAY}' stroke-dasharray='3,2'/><line x1='{x1}' y1='44' x2='{x1}' y2='54' stroke='{GRAY}' stroke-dasharray='3,2'/>"
    return svg(W, 104, body)


def thermometer(temp, lo=0, hi=110, step=10, unit="°F"):
    H = 260
    top, bot = 20, 210
    def y(v):
        return bot - (v - lo) / (hi - lo) * (bot - top)
    b = (f"<rect x='52' y='{top - 8}' width='26' height='{bot - top + 16}' rx='13' fill='#fff' stroke='{INK}' stroke-width='2'/>"
         f"<circle cx='65' cy='{bot + 22}' r='22' fill='{RED}' stroke='{INK}' stroke-width='2'/>"
         f"<rect x='59' y='{y(temp):.1f}' width='12' height='{bot + 10 - y(temp):.1f}' fill='{RED}'/>")
    for v in range(lo, hi + 1, step):
        b += f"<line x1='80' y1='{y(v):.1f}' x2='94' y2='{y(v):.1f}' stroke='{INK}' stroke-width='2'/>" + text(100, f"{y(v) + 5:.1f}", v, 13, anchor="start")
        if v + step / 2 <= hi:
            b += f"<line x1='80' y1='{y(v + step / 2):.1f}' x2='88' y2='{y(v + step / 2):.1f}' stroke='{INK}'/>"
    b += text(30, 30, unit, 15, weight='bold')
    return svg(140, H, b)


def balance(left, right, heavier="left"):
    """Two-pan balance with emoji objects; heavier side lower."""
    dl = 14 if heavier == "left" else (-14 if heavier == "right" else 0)
    b = (f"<polygon points='150,170 130,195 170,195' fill='{BROWN}'/>"
         f"<line x1='150' y1='60' x2='150' y2='172' stroke='{BROWN}' stroke-width='6'/>"
         f"<line x1='60' y1='{60 + dl}' x2='240' y2='{60 - dl}' stroke='{INK}' stroke-width='5'/>"
         f"<line x1='60' y1='{60 + dl}' x2='60' y2='{100 + dl}' stroke='{INK}'/><line x1='240' y1='{60 - dl}' x2='240' y2='{100 - dl}' stroke='{INK}'/>"
         f"<path d='M20,{100 + dl} L100,{100 + dl} L88,{112 + dl} L32,{112 + dl} Z' fill='{GRAY}'/>"
         f"<path d='M200,{100 - dl} L280,{100 - dl} L268,{112 - dl} L212,{112 - dl} Z' fill='{GRAY}'/>"
         + emoji_t(60, 80 + dl, left, 34) + emoji_t(240, 80 - dl, right, 34))
    return svg(300, 200, b)

# ---------------------------------------------------------------- data

def bar_graph(title, cats, vals, colors=None, step=1, vmax=None, ylabel=""):
    colors = colors or [BLUE, ORANGE, GREEN, PURPLE, RED, TEAL]
    vmax = vmax or (max(vals) + (step - max(vals) % step if max(vals) % step else step))
    W, H = 70 + len(cats) * 80, 280
    top, bot = 46, 220
    def y(v):
        return bot - v / vmax * (bot - top)
    b = text(W / 2, 24, title, 17, weight="bold")
    for v in range(0, vmax + 1, step):
        b += f"<line x1='52' y1='{y(v):.1f}' x2='{W - 10}' y2='{y(v):.1f}' stroke='#e0e0e0'/>" + text(44, f"{y(v) + 5:.1f}", v, 13, anchor="end")
    b += f"<line x1='52' y1='{top - 6}' x2='52' y2='{bot}' stroke='{INK}' stroke-width='2'/><line x1='52' y1='{bot}' x2='{W - 10}' y2='{bot}' stroke='{INK}' stroke-width='2'/>"
    for i, (c, v) in enumerate(zip(cats, vals)):
        x = 70 + i * 80
        b += f"<rect x='{x}' y='{y(v):.1f}' width='48' height='{bot - y(v):.1f}' fill='{colors[i % len(colors)]}' stroke='{INK}'/>" + text(x + 24, bot + 20, c, 14)
    if ylabel:
        b += f"<text x='14' y='{(top + bot) / 2}' {FONT} font-size='12' transform='rotate(-90 14 {(top + bot) / 2})' text-anchor='middle'>{ylabel}</text>"
    return svg(W, H, b)


def pictograph(title, cats, counts, emoji, key=1):
    rowh = 46
    W = 470
    H = 60 + len(cats) * rowh + 34
    b = text(W / 2, 24, title, 17, weight="bold")
    for i, (c, n) in enumerate(zip(cats, counts)):
        y0 = 40 + i * rowh
        b += f"<rect x='4' y='{y0}' width='{W - 8}' height='{rowh}' fill='{'#F5F5F5' if i % 2 else '#fff'}' stroke='#ddd'/>" + text(16, y0 + 29, c, 15, anchor="start", weight="bold")
        sym = n // key
        for k in range(sym):
            b += emoji_t(130 + k * 36, y0 + rowh / 2, emoji, 26)
    b += text(W / 2, H - 10, f"Key: {emoji} = {key}", 15)
    return svg(W, H, b)


def tally_chart(title, cats, counts):
    rowh = 44
    W, H = 380, 50 + len(cats) * rowh + 6
    b = text(W / 2, 24, title, 17, weight="bold")
    for i, (c, n) in enumerate(zip(cats, counts)):
        y0 = 36 + i * rowh
        b += f"<rect x='4' y='{y0}' width='{W - 8}' height='{rowh}' fill='#fff' stroke='#ccc'/>" + text(16, y0 + 28, c, 15, anchor="start", weight="bold")
        x = 150
        for g in range(n // 5 + (1 if n % 5 else 0)):
            k = 5 if (g + 1) * 5 <= n else n % 5
            for j in range(min(k, 4)):
                b += f"<line x1='{x + j * 9}' y1='{y0 + 9}' x2='{x + j * 9}' y2='{y0 + 35}' stroke='{INK}' stroke-width='3'/>"
            if k == 5:
                b += f"<line x1='{x - 5}' y1='{y0 + 30}' x2='{x + 32}' y2='{y0 + 13}' stroke='{RED}' stroke-width='3'/>"
            x += 50
    return svg(W, H, b)


def array_pic(rows, cols, kind="dot", color=PURPLE):
    return svg(cols * 34 + 16, rows * 34 + 16,
               "".join(obj(kind, 25 + c * 34, 25 + r * 34, 12, color) for r in range(rows) for c in range(cols)))


def grid_squares(rows, cols, color=TEAL, missing=()):
    s = 34
    b = ""
    for r in range(rows):
        for c in range(cols):
            if (r, c) in missing:
                continue
            b += f"<rect x='{8 + c * s}' y='{8 + r * s}' width='{s}' height='{s}' fill='{color}' stroke='#fff' stroke-width='2'/>"
    return svg(cols * s + 16, rows * s + 16, b)

# ---------------------------------------------------------------- maps

def compass(x, y, s=1):
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<circle r='26' fill='#fff' stroke='{INK}'/>"
            f"<polygon points='0,-22 5,0 0,22 -5,0' fill='{RED}'/><polygon points='-22,0 0,-5 22,0 0,5' fill='{INK}'/>"
            + text(0, -30, "N", 13, weight="bold") + text(0, 42, "S", 13, weight="bold")
            + text(-36, 5, "W", 13, weight="bold") + text(36, 5, "E", 13, weight="bold") + "</g>")


def grid_map(places, cols=4, rows=4, title="", show_compass=True, key=None):
    """places: {(col,row): emoji}. Columns A.., rows 1.."""
    s = 70
    ox, oy = 40, 40 if not title else 62
    W = ox + cols * s + (110 if show_compass or key else 20)
    H = oy + rows * s + 20
    b = text((ox + cols * s / 2), 26, title, 17, weight="bold") if title else ""
    for r in range(rows):
        for c in range(cols):
            fill = "#E8F5E9" if (r + c) % 2 == 0 else "#F1F8E9"
            b += f"<rect x='{ox + c * s}' y='{oy + r * s}' width='{s}' height='{s}' fill='{fill}' stroke='#9E9E9E'/>"
    for c in range(cols):
        b += text(ox + c * s + s / 2, oy - 8, "ABCDEFG"[c], 16, weight="bold")
    for r in range(rows):
        b += text(ox - 16, oy + r * s + s / 2 + 6, r + 1, 16, weight="bold")
    for (c, r), e in places.items():
        b += emoji_t(ox + c * s + s / 2, oy + r * s + s / 2, e, 36)
    if show_compass:
        b += compass(ox + cols * s + 58, oy + 50)
    if key:
        ky = oy + 120
        b += text(ox + cols * s + 20, ky, "Key", 15, anchor="start", weight="bold")
        for i, (e, lab) in enumerate(key):
            b += emoji_t(ox + cols * s + 32, ky + 24 + i * 30, e, 22) + text(ox + cols * s + 50, ky + 30 + i * 30, lab, 13, anchor="start")
    return svg(W, max(H, (oy + 150 + len(key or []) * 30) if key else H), b)


def timeline(events, highlight=None, title=""):
    """events: [(label_top, label_bottom)] equally spaced."""
    n = len(events)
    W = 60 + n * 124
    H = 160
    b = text(W / 2, 22, title, 16, weight="bold") if title else ""
    b += f"<line x1='20' y1='80' x2='{W - 20}' y2='80' stroke='{INK}' stroke-width='3'/><polygon points='{W - 12},80 {W - 24},73 {W - 24},87' fill='{INK}'/>"
    for i, (top, bot) in enumerate(events):
        x = 70 + i * 124
        col = RED if highlight == i else BLUE
        b += f"<circle cx='{x}' cy='80' r='10' fill='{col}'/>" + text(x, 56, top, 18, weight="bold")
        words = bot.split()
        lines = [words[0], " ".join(words[1:])] if len(words) >= 2 and len(bot) > 9 else [bot]
        for j, ln in enumerate(lines):
            b += text(x, 112 + j * 19, ln, 15)
    return svg(W, H, b)


def calendar(month, start_dow, ndays, circle=None, star=None):
    s = 48
    W, H = 7 * s + 16, 7 * s + 46
    b = f"<rect x='8' y='8' width='{7 * s}' height='34' fill='{BLUE}'/>" + text(8 + 7 * s / 2, 31, month, 18, "#fff", weight="bold")
    for i, d in enumerate(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]):
        b += f"<rect x='{8 + i * s}' y='42' width='{s}' height='24' fill='#E3F2FD' stroke='#90CAF9'/>" + text(8 + i * s + s / 2, 59, d, 12, weight="bold")
    for day in range(1, ndays + 1):
        idx = start_dow + day - 1
        c, r = idx % 7, idx // 7
        x, y = 8 + c * s, 66 + r * s
        b += f"<rect x='{x}' y='{y}' width='{s}' height='{s}' fill='#fff' stroke='#ccc'/>" + text(x + 12, y + 18, day, 13)
        if circle == day:
            b += f"<circle cx='{x + s / 2}' cy='{y + s / 2 + 4}' r='19' fill='none' stroke='{RED}' stroke-width='3'/>"
        if star == day:
            b += emoji_t(x + s / 2 + 6, y + s / 2 + 8, "⭐", 18)
    rows = math.ceil((start_dow + ndays) / 7)
    return svg(W, 66 + rows * s + 10, b)

# ---------------------------------------------------------------- science diagrams

def cycle(stages, missing=None):
    """stages: list of emoji arranged in a circle with arrows; missing index shows '?'."""
    n = len(stages)
    cx, cy, R = 150, 140, 95
    b = ""
    pts = [(cx + R * math.cos(math.radians(-90 + i * 360 / n)), cy + R * math.sin(math.radians(-90 + i * 360 / n))) for i in range(n)]
    b += "<defs><marker id='ah' markerWidth='10' markerHeight='10' refX='8' refY='5' orient='auto'><path d='M0,0 L10,5 L0,10 z' fill='#555'/></marker></defs>"
    for i in range(n):
        a0 = math.radians(-90 + i * 360 / n + 22)
        a1 = math.radians(-90 + (i + 1) * 360 / n - 22)
        x0, y0 = cx + R * math.cos(a0), cy + R * math.sin(a0)
        x1, y1 = cx + R * math.cos(a1), cy + R * math.sin(a1)
        b += f"<path d='M{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f}' fill='none' stroke='#555' stroke-width='3' marker-end='url(#ah)'/>"
    for i, (x, y) in enumerate(pts):
        b += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='32' fill='#FFF8E1' stroke='{ORANGE}' stroke-width='3'/>"
        if i == missing:
            b += text(f"{x:.1f}", f"{y + 12:.1f}", "?", 34, RED, weight="bold")
        elif stages[i] == "TADPOLE":
            b += (f"<path d='M{x - 6:.1f},{y:.1f} q6,-7 12,0 t12,0' stroke='#37474F' stroke-width='3.5' fill='none'/>"
                  f"<ellipse cx='{x - 12:.1f}' cy='{y:.1f}' rx='10' ry='8' fill='#37474F'/>"
                  f"<circle cx='{x - 15:.1f}' cy='{y - 3:.1f}' r='2' fill='#fff'/>")
        elif stages[i] == "CHRYSALIS":
            b += (f"<line x1='{x:.1f}' y1='{y - 24:.1f}' x2='{x:.1f}' y2='{y - 16:.1f}' stroke='#5D4037' stroke-width='3'/>"
                  f"<path d='M{x:.1f},{y - 17:.1f} C{x + 14:.1f},{y - 10:.1f} {x + 12:.1f},{y + 14:.1f} {x:.1f},{y + 22:.1f} C{x - 12:.1f},{y + 14:.1f} {x - 14:.1f},{y - 10:.1f} {x:.1f},{y - 17:.1f} Z' fill='#7CB342' stroke='#33691E' stroke-width='2'/>"
                  f"<line x1='{x - 8:.1f}' y1='{y:.1f}' x2='{x + 8:.1f}' y2='{y:.1f}' stroke='#33691E'/>")
        else:
            b += emoji_t(f"{x:.1f}", f"{y:.1f}", stages[i], 34)
    return svg(300, 280, b)


def plant_diagram(point_to):
    """Plant with letter-labeled arrows; the arrow labeled ? points to `point_to`."""
    parts = {"flower": (150, 52), "leaf": (196, 122), "stem": (150, 150), "roots": (150, 238)}
    b = (f"<rect x='0' y='200' width='300' height='70' fill='#A1887F'/>"
         f"<path d='M150,205 L150,70' stroke='{GREEN}' stroke-width='9'/>"
         f"<ellipse cx='192' cy='124' rx='32' ry='13' fill='{GREEN}' transform='rotate(-25 192 124)'/>"
         f"<ellipse cx='108' cy='150' rx='32' ry='13' fill='{GREEN}' transform='rotate(25 108 150)'/>")
    for k in range(8):
        a = math.radians(k * 45)
        b += f"<ellipse cx='{150 + 22 * math.cos(a):.1f}' cy='{52 + 22 * math.sin(a):.1f}' rx='15' ry='9' fill='{PINK}' transform='rotate({k * 45} {150 + 22 * math.cos(a):.1f} {52 + 22 * math.sin(a):.1f})'/>"
    b += f"<circle cx='150' cy='52' r='12' fill='{YELLOW}'/>"
    for dx in (-30, -12, 8, 26):
        b += f"<path d='M150,205 Q{150 + dx},{230} {150 + dx * 1.6},{258}' stroke='#5D4037' stroke-width='3' fill='none'/>"
    y, tipx = {"flower": (52, 190), "leaf": (112, 222), "stem": (186, 158), "roots": (240, 196)}[point_to]
    b += (f"<line x1='262' y1='{y}' x2='{tipx + 10}' y2='{y}' stroke='{RED}' stroke-width='3'/>"
          f"<polygon points='{tipx},{y} {tipx + 12},{y - 6} {tipx + 12},{y + 6}' fill='{RED}'/>"
          f"<circle cx='275' cy='{y}' r='14' fill='{RED}'/>" + text(275, y + 6, "?", 17, "#fff", weight="bold"))
    return svg(300, 270, b)


def sky_scene(kind):
    """Simple weather scenes."""
    if kind == "sunny":
        b = f"<rect width='240' height='140' fill='#81D4FA'/>" + f"<circle cx='120' cy='65' r='34' fill='{YELLOW}'/>"
        for k in range(12):
            a = math.radians(k * 30)
            b += f"<line x1='{120 + 42 * math.cos(a):.1f}' y1='{65 + 42 * math.sin(a):.1f}' x2='{120 + 56 * math.cos(a):.1f}' y2='{65 + 56 * math.sin(a):.1f}' stroke='{ORANGE}' stroke-width='4'/>"
    elif kind == "rainy":
        b = f"<rect width='240' height='140' fill='#90A4AE'/><ellipse cx='120' cy='50' rx='70' ry='28' fill='#607D8B'/>"
        for k in range(14):
            x = 60 + (k * 9) % 120
            b += f"<line x1='{x}' y1='{85 + (k % 3) * 12}' x2='{x - 5}' y2='{100 + (k % 3) * 12}' stroke='{BLUE}' stroke-width='3'/>"
    elif kind == "snowy":
        b = f"<rect width='240' height='140' fill='#CFD8DC'/><ellipse cx='120' cy='45' rx='70' ry='26' fill='#90A4AE'/>"
        for k in range(16):
            b += emoji_t(40 + (k * 37) % 170, 85 + (k % 3) * 18, "❄", 14)
    elif kind == "windy":
        b = f"<rect width='240' height='140' fill='#B3E5FC'/>"
        for k in range(4):
            b += f"<path d='M30,{40 + k * 24} Q100,{25 + k * 24} 160,{40 + k * 24} T210,{40 + k * 24}' stroke='#546E7A' stroke-width='4' fill='none'/>"
        b += emoji_t(190, 115, "🍃", 26)
    return svg(240, 140, b)
