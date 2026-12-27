"""Chapters 1 and 3: tall panels, four to a strip. On phones, two rows of two."""
import math, random
from ink import *
from panels import rifle

H, GAP = 500, 12


def fill(w, c, op=1, y=0):
    return f'<rect x="-30" y="{y}" width="{w + 60}" height="{H - y}" fill="{c}" opacity="{op}"/>'


def ground(w, y):
    return fill(w, PAPER, 1, y) + line(f"M-30 {y}H{w + 30}", 5)


def at(x, y, turn, s, what):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({turn}) scale({s})">{what}</g>'


def c_rifle(w):
    tx, ty = w - 14, 300
    art = fill(w, "url(#t1)", .35) + rays(tx, ty, 110, 60, 3, op=.9) + ground(w, 452) + line(f"M{tx - 8} 370V452M{tx + 8} 370V452", 6)
    art += f'<circle cx="{tx}" cy="{ty}" r="74" fill="{PAPER}" stroke="{INK}" stroke-width="5"/><circle cx="{tx}" cy="{ty}" r="50" fill="{INK}"/>'
    art += "".join(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="none" stroke="{PAPER}" stroke-width="2.5"/>' for r in (38, 26, 15)) + f'<circle cx="{tx}" cy="{ty}" r="8" fill="{POP}"/>'
    gun = f'<g transform="translate(32 -34)">{rifle(.8)}</g>' + hand(22, -24) + hand(84, -23)
    art += me(100, 376, .98, "aim", left="M-32-14Q-18 14 18-20", right="M32-14Q54 12 80-22", front=gun, look=3)
    return art + caption(["At 15 I picked up", "an air rifle."], 20, 20, 28)


def c_bronze(w):
    cx, rnd = w / 2, random.Random(12)
    art = rays(cx, 330, 150, 70, 8, POP, op=.9)
    def medal(x, y, a, c):
        return (f'<g transform="translate({f(x)} {f(y)}) rotate({a})">' + line("M-10-30L-4-12H4L10-30Z", 3.5, fill=PAPER if c == POP else POP)
                + f'<circle r="15" fill="{c}" stroke="{INK}" stroke-width="4"/><circle r="8" fill="none" stroke="{PAPER if c == INK else INK}" stroke-width="2.5"/></g>')
    pile, gap = [], 22
    while len(pile) < 84:                                          # 80+, so 84
        gap -= .0004
        x = rnd.uniform(-6, w + 6)
        y = rnd.uniform(496 - 136 * min(1, abs(x - cx) / (w / 2)) ** 1.6, 502)
        if all(math.hypot(x - a, y - b) > gap for a, b in pile):
            pile.append((x, y))
    pile.sort(key=lambda q: q[1])
    colours = [POP, PAPER, POP, "#b9b9b9", PAPER, INK]
    neck = line("M-18-30L0 8L18-30", 6, INK) + f'<circle cy="14" r="19" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>' + text("3", 0, 23, 25, cut="loud", anchor=.5)
    art += me(cx, 426, .86, "happy", left="M-32-16L-76-56", right="M32-16L76-56", front=neck) + "".join(medal(x, y, rnd.randint(-40, 40), colours[i % 6]) for i, (x, y) in enumerate(pile))
    return art + bubble(["My neck hurts."], cx + 24, 206, (cx + 44, 284), 22) + caption(["80+ medals.", "National bronze.", "12 international", "selection trials."], 20, 16, 25)


def c_three(w):
    cx = w / 2 - 10
    art = rays(cx, 290, 170, 80, 5) + ground(w, 418)
    book = line("M-46-30Q-22-42 0-28Q22-42 46-30V30Q22 18 0 32Q-22 18-46 30Z", 5, fill=PAPER) + line("M0-28V32M-34-14L-12-18M-34 0L-12-4M34-14L12-18M34 0L12-4", 4)
    lap = line("M-46-36H46V20H-46Z", 5, fill=INK) + line("M-60 22H60L50 34H-50Z", 5, fill=PAPER) + text("work", 0, 2, 24, POP, anchor=.5)
    art += f'<ellipse cx="{cx}" cy="418" rx="72" ry="10" fill="url(#t2)"/>' + me(cx, 350, .9, "panic", left="M-32-16L-80-58", right="M32-16L80-58", look=2)
    art += at(50, 236, -16, .8, book) + at(w - 52, 238, 12, .74, lap) + at(cx - 34, 152, -8, .84, rifle())
    return art + caption(["Also: school and", "a startup job."], 20, 16, 26) + bubble(["I can do", "all three."], w - 88, 440, (cx + 42, 350), 22)


def c_lane(w):
    cx = w / 2 - 22
    art = fill(w, "url(#t1)", .45) + ground(w, 420)
    art += line(f"M{cx - 40} 128V146M{cx + 74} 128V146", 7) + at(cx - 14, 140, 0, .88, rifle())
    tag = f'<rect x="-46" y="-24" width="92" height="46" fill="{POP}" stroke="{INK}" stroke-width="5"/>' + text("BRB", 0, 11, 31, cut="loud", anchor=.5)
    art += me(cx, 372, .92, "fire", left="M-32-14Q-40 18-6 18", right="M32-14Q50 16 16 20", look=2, legs=False)
    art += line(f"M{cx - 84} 404H{cx + 116}V421H{cx - 84}Z", 5, fill=INK) + line(f"M{cx - 64} 420V500", 8) + line(f"M{cx - 50} 340H{cx + 50}L{cx + 60} 404H{cx - 60}Z", 5, fill=INK) + text("</>", cx, 384, 30, POP, "loud", .5)
    art += f'<g transform="translate({f(cx + 90)} 152)"><g class="swing">{line("M0 0V34", 4)}<g transform="translate(0 56)">{tag}</g></g></g>'
    return art + caption(["I could not", "do all three."], 20, 16, 26) + caption(["So I picked", "building."], w - 14, 406, 26, right=True)


def c_rocks(w):
    rnd = random.Random(78)
    art = fill(w, INK) + "".join(f'<circle cx="{rnd.randint(0, w)}" cy="{rnd.randint(8, 420)}" r="{rnd.choice([1, 1.5, 2])}" fill="#777"/>' for _ in range(80))
    spots, tries = [], 0
    while len(spots) < 78 and tries < 90000:                       # yes, there are 78
        tries += 1
        r = rnd.uniform(7, 14.5) * (1 - tries / 130000)
        x, y = rnd.uniform(18, w - 26), rnd.uniform(24, 386)
        if (y < 118 and x < 282) or (x < 208 and y > 196):
            continue
        if all(math.hypot(x - a, y - b) > r + c + 4 for a, b, c in spots):
            spots.append((x, y, r))
    assert len(spots) == 78, len(spots)
    for i, (x, y, r) in enumerate(spots):
        pts = " ".join(f"{f(x + r * rnd.uniform(.78, 1.12) * math.cos(k * math.tau / 8))},{f(y + r * rnd.uniform(.78, 1.12) * math.sin(k * math.tau / 8))}" for k in range(8))
        art += f'<polygon points="{pts}" fill="{POP if i % 13 == 5 else PAPER}" stroke-linejoin="round"/>' + "".join(f'<circle cx="{f(x + r * d * math.cos(t + i))}" cy="{f(y + r * d * math.sin(t + i))}" r="{f(r * q)}" fill="{INK}"/>' for t, d, q in ((0, .42, .26), (2.3, .5, .13), (3.9, .45, .17), (5.0, .62, .1)))
    art += f'<path d="M-30 422Q{w / 2} 408 {w + 30} 440V500H-30Z" fill="{PAPER}"/>'
    scope = '<g transform="translate(58 -62) rotate(-32)">' + line("M-34-13H40V13H-34Z", 5, fill=POP) + line("M40-19H78V19H40Z", 5, fill=PAPER) + "</g>"
    art += f'<circle cx="104" cy="304" r="84" fill="{INK}"/><circle cx="104" cy="302" r="79" fill="{GREY}"/><circle cx="104" cy="302" r="75" fill="{PAPER}"/>'
    art += me(104, 396, .84, "happy", left="M-32-16L-54 14", right="M32-16L56-44", front=scope + hand(56, -44), look=3)
    return art + caption(["One week.", "78 new asteroids."], 20, 20, 28) + bubble(["Not an", "astronomer btw"], w - 126, 440, (164, 362), 22)


def c_brain(w):
    x0, cx = w - 218, 100
    art = fill(w, "url(#t1)", .4) + ground(w, 474)
    art += f'<rect x="{x0}" y="112" width="200" height="140" rx="12" fill="{INK}"/><rect x="{x0 + 13}" y="125" width="174" height="94" fill="{PAPER}"/><g class="wave">'
    for r in range(4):
        rnd, pts, x = random.Random(r + 3), "", x0 + 18
        while x < x0 + 182:
            pts += f"{'L' if pts else 'M'}{x} {f(137 + r * 23 + rnd.uniform(-9, 9))}"
            x += rnd.randint(5, 11)
        art += line(pts, 3, POP if r == 1 else INK)
    art += "</g>" + text("thinking about lunch", x0 + 100, 241, 18, PAPER, anchor=.5)
    s, y = .85, 426
    pads = ((-34, 178, INK), (0, 196, POP), (32, 184, INK), (52, 158, POP))
    for i, (px, py, c) in enumerate(pads):
        a, b, e = cx + px * s, y - py * s, x0 + 96 + (3 - i) * -14 + 60
        art += line(f"M{f(a)} {f(b)}C{f(a + 10)} {f(b - 30 + i * 6)} {f(e + 6)} {f(326 - i * 12)} {f(e)} 251", 4, c)
    dots = "".join(f'<circle cx="{px}" cy="-{py}" r="10" fill="{PAPER}" stroke="{INK}" stroke-width="4.5"/>' for px, py, _ in pads)
    return art + me(cx, y, s, "calm", look=4, front=dots) + caption(["Built a brain", "reader from scratch."], 20, 16, 25)


def c_gym(w):
    art = rays(w / 2, 300, 170, 80, 9, op=.85) + ground(w, 462)
    g = line("M-40 330H560V352H-40Z", 5, fill=INK) + line("M152 352V396M336 352V396", 11)
    g += me(296, 296, .86, "strain", left=None, right=None, turn=-90) + limb("M306 272L322 196", 16, POP) + limb("M326 274L324 196", 16, POP)
    g += f'<circle cx="322" cy="156" r="68" fill="{INK}" stroke="{PAPER}" stroke-width="5"/><circle cx="322" cy="156" r="57" fill="none" stroke="{POP}" stroke-width="5"/>' + text("100", 322, 144, 42, PAPER, "loud", .5) + text("KG", 322, 196, 24, PAPER, "loud", .5) + f'<circle cx="322" cy="158" r="8" fill="{PAPER}"/>'
    return art + f'<g transform="translate({f(w / 2 - 224)} 98) scale(.92)">{g}</g>' + caption(["100 kg bench.", "Short arms help."], 20, 16, 26)


def c_guitar(w):
    art = f'<circle cx="{w / 2}" cy="330" r="170" fill="url(#t1)" opacity=".55"/>' + ground(w, 462)
    amp = f'<rect x="-66" y="-76" width="132" height="150" rx="8" fill="{INK}"/><circle r="42" cy="12" fill="{INK}" stroke="{PAPER}" stroke-width="5"/>' + "".join(f'<circle cx="{x}" cy="-54" r="7" fill="{POP}"/>' for x in (-40, -18, 4))
    art += at(w - 46, 418, 0, .58, amp)
    g = ('<g transform="translate(-6 14) rotate(-24)">' + line("M36-7H150V7H36Z", 4.5, fill=INK) + line("M150-11L186-15L182 11L150 9Z", 4.5, fill=PINK)
         + line("M-58 0C-66-34-34-44-14-32C-2-26 8-40 26-40C42-40 38-22 30-14C24-6 26 8 34 14C44 24 34 40 18 36C4 32-6 26-16 34C-38 48-56 30-58 0Z", 5, fill=PINK)
         + f'<circle cx="-12" cy="0" r="11" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>' + line("M-36-10V10M-30 0H150", 3.5, PAPER) + "</g>")
    art += me(w / 2 - 38, 404, .88, "shut", left="M-32-14Q-54 14-16 14", right="M32-14Q66 0 92-28", front=g + hand(-16, 16) + hand(92, -28), tilt=-5)
    note = line("M0 0V-46L34-54V-8", 6) + f'<ellipse cx="-8" cy="1" rx="11" ry="8" fill="{INK}"/><ellipse cx="26" cy="-7" rx="11" ry="8" fill="{INK}"/>'
    art += "".join(f'<g class="float" style="animation-delay:-{d}s">{at(x, y, t, s, note)}</g>' for d, x, y, s, t in ((0, w - 74, 214, .95, 8), (.8, w - 44, 292, .7, -10), (1.5, 40, 192, .75, -12)))
    return art + caption(["Yes, my guitar", "is pink."], 20, 16, 26)


def strip(cells, rows, label, css):
    """cells: functions. rows: panel widths, row by row. The gutters lean, like they do in print."""
    W, k, out, clips = sum(rows[0]), 0, "", ""
    for j, row in enumerate(rows):
        x, top = 0, j * (H + GAP)
        for i, w in enumerate(row):
            lean = lambda n: 0 if n in (0, len(row)) else (13 if (n + j) % 2 else -13)
            a, b = lean(i), lean(i + 1)
            l, r = (GAP / 2 if i else 3), w - (GAP / 2 if i < len(row) - 1 else 3)
            pts = f"{f(l + a)},3 {f(r + b)},3 {f(r - b)},{H - 3} {f(l - a)},{H - 3}"
            clips += f'<clipPath id="c{k}"><polygon points="{pts}"/></clipPath>'
            out += (f'<g transform="translate({x} {top})"><g clip-path="url(#c{k})"><rect x="-30" width="{w + 60}" height="{H}" fill="{PAPER}"/>{cells[k](w)}</g>'
                    f'<polygon points="{pts}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>')
            x += w
            k += 1
    h = len(rows) * H + (len(rows) - 1) * GAP
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{label}">'
            f'<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs>{DEFS}{clips}</defs>{out}</svg>\n')


LANE = "At 15 I picked up an air rifle. 80+ medals, national bronze, 12 international selection trials. My neck hurts. Also: school and a startup job. I can do all three. I could not do all three. So I picked building. The rifle hangs on the wall with a tag that says BRB."
QUESTS = "One week, 78 new asteroids. Not an astronomer by the way. Built a brain reader from scratch, it says I am thinking about lunch. 100 kg bench, short arms help. Yes, my guitar is pink."


def strips():
    one, three = [c_rifle, c_bronze, c_three, c_lane], [c_rocks, c_brain, c_gym, c_guitar]
    a, b = SWING + BLINK, WAVE + FLOAT + BLINK
    return {"lane-strip": strip(one, [[346, 288, 292, 274]], LANE, a), "lane-strip-small": strip(one, [[348, 292], [324, 316]], LANE, a),
            "quests-strip": strip(three, [[366, 294, 276, 264]], QUESTS, b), "quests-strip-small": strip(three, [[346, 294], [320, 320]], QUESTS, b)}


def packed():
    """The bag. (0, 0) is the middle of its bottom edge."""
    guitar = line("M0-60V-190", 22) + line("M0-60V-188", 12, "#8a5a3c") + line("M-15-190L-11-238H13L15-190Z", 5, fill=PINK) + line("M-40 40C-66 0-44-24-34-40-30-66-12-62 0-58 12-62 30-66 34-40 44-24 66 0 40 40Z", 5, fill=PINK)
    scope = line("M-20 60V-110H20V60Z", 5, fill=POP) + line("M-27-110V-156H27V-110Z", 5, fill=PAPER) + line("M-20-70H20", 5)
    pan = line("M0 70V-20", 13) + f'<circle cy="-60" r="46" fill="{INK}"/><circle cy="-60" r="32" fill="{PAPER}"/><circle cy="-60" r="14" fill="{POP}"/>'
    book = line("M-36-50H36V50H-36Z", 5, fill=PAPER) + line("M-24-50V50M-8-24H22M-8-6H22", 4)
    medal = line("M-20-64L0 0L20-64", 9, POP) + f'<circle cy="14" r="25" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>' + text("3", 0, 26, 33, cut="loud", anchor=.5)
    out = at(-112, -310, -28, .92, guitar) + at(4, -314, 8, .95, scope) + at(116, -300, -62, 1.02, rifle()) + at(62, -336, 22, .95, pan) + at(-56, -336, -14, .95, book)
    out += line("M-150-300C-200-270-206-200-206-50Q-206-6-160-6H160Q206-6 206-50C206-200 200-270 150-300Z", 7, fill="#d9d9d9") + line("M-90-6V-120H90V-6", 6) + line("M-96-122H96", 13)
    return out + line("M-160-318Q0-338 160-318L156-286Q0-304-156-286Z", 6, fill=INK) + at(-112, -230, 6, .95, medal)


# what shows without opening it; the README table has everything
TAGS = ["Python", "TypeScript", "C++", "LangGraph", "PyTorch", "Claude", "React", "PostgreSQL", "Docker", "Kubernetes", "AWS Lambda", "exploit chaining", "Three.js", "EEG hardware"]


def tags(names, x, y, right, size, step):
    rnd, out, x0 = random.Random(5), "", x
    for i, n in enumerate(names):
        w = width(n, size) + 28
        if x + w > right:
            x, y = x0, y + step
        c = (POP, PAPER, INK)[i % 3] if n[0] != "+" else PAPER
        out += (f'<g transform="translate({f(x + w / 2)} {y}) rotate({rnd.uniform(-3, 3):.1f})"><rect x="{f(-w / 2)}" y="{f(-size * .85)}" width="{f(w)}" height="{f(size * 1.7)}" rx="6" fill="{c}" stroke="{INK}" stroke-width="4"/>'
                + text(n, 0, size * .36, size, PAPER if c == INK else INK, anchor=.5) + "</g>")
        x += w + 12
    return out


def bag(count, small):
    """The lid of the inventory: click it and the table opens."""
    w, h = (640, 520) if small else (1200, 270)
    foot = 262 if small else 244
    art = rays(150, 150, 190, 90, 5, "#dedede", 1400) + f'<rect y="{foot}" width="{w}" height="{h - foot}" fill="{PAPER}"/>' + line(f"M0 {foot}H{w}", 5)
    art += at(118, foot + 2, 0, .45, packed())
    art += me(276, foot - 57, .8, "smug", left="M-32-14Q-62 4-36 22", right="M32-14Q62 4 36 22", look=3)
    big = f'stroke="{INK}" stroke-width="10" stroke-linejoin="round" paint-order="stroke"'
    x, y = (384, 96) if small else (392, 92)
    art += text(str(count), x, y, 88, POP, "loud", 0, big)
    nx = x + width(str(count), 88, "loud") + 18
    art += text("things", nx, y - 36, 27) + text("in the bag", nx, y - 4, 27)
    # the button
    label = "Open the bag"
    bw = width(label, 26) + 76
    bx, by = (384, 138) if small else (w - bw - 28, 30)
    art += f'<rect x="{f(bx)}" y="{by}" width="{f(bw)}" height="58" rx="10" fill="{INK}"/>' + text(label, bx + 20, by + 38, 26, PAPER) + f'<path class="nudge" d="M{f(bx + bw - 44)} {by + 24}h24l-12 15Z" fill="{POP}"/>'
    shown = TAGS if small else [t for t in TAGS if t not in ("PostgreSQL", "Kubernetes", "AWS Lambda", "Three.js")]
    names = shown + [f"+{count - len(shown)} more"]
    art += tags(names, 24, 314, w - 16, 23, 54) if small else tags(names, 392, 148, w - 22, 24, 56)
    nudge = "@keyframes nudge{0%,to{transform:translateY(-2px)}50%{transform:translateY(4px)}}.nudge{animation:nudge 1.2s ease-in-out infinite}"
    return page(w, h, art, f"{count} things in the bag. Click to open the full list.", BLINK + nudge)
