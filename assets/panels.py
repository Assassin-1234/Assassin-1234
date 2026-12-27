"""The panels. Each one is 600x440 and has one joke, at most."""
import math, random
from ink import *

W, H = 600, 440


def rifle(s=1, c=PAPER):
    """Air rifle pointing right. (0,0) is the grip."""
    return (f'<g transform="scale({s})">' + line("M-86-4L-30-14H20L16 6H-22L-80 26Z", 5, fill=c) + line("M-10 4L-18 32H2L8 6", 5, fill=INK)
            + line("M14-10H176", 13) + line("M14-10H174", 4, c) + line("M20 2H92", 13) + line("M22 2H90", 4, c) + line("M4-16V-32H22V-16M164-14V-28", 5) + '</g>')


def rings(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="5"/><circle cx="{x}" cy="{y}" r="{r*.66}" fill="{INK}"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{f(r*k)}" fill="none" stroke="{PAPER}" stroke-width="2.5"/>' for k in (.5, .34, .18)))


def floor(y, c="url(#t1)"):
    return f'<rect y="{y}" width="{W}" height="{H-y}" fill="{c}"/>' + line(f"M0 {y}H{W}", 5)


def p_rifle():
    art = f'<rect width="{W}" height="{H}" fill="url(#t1)" opacity=".35"/>' + rays(500, 215, 95, 60, 3, op=.9) + floor(372, PAPER)
    art += line("M492 268V372M508 268V372", 6) + rings(500, 215, 62) + f'<circle cx="502" cy="213" r="7" fill="{POP}" stroke="{PAPER}" stroke-width="2"/>'
    gun = f'<g transform="translate(36 -34)">{rifle(1)}</g>' + hand(24, -22) + hand(108, -20)
    art += me(150, 296, .98, "aim", left="M-32-14Q-18 14 20-18", right="M32-14Q64 12 104-20", front=gun, look=3)
    art += line("M362 212H420", 5) + line("M350 200H386M350 224H380", 4)
    return page(W, H, art + caption(["At 15 I picked up an air rifle."], 20, 20), "At 15 I picked up an air rifle.")


def p_bronze():
    """80+ medals, so there are 84 in the pile. The one round his neck is from Nationals."""
    rnd = random.Random(12)
    art = rays(300, 250, 190, 90, 8, POP, op=.9)
    def medal(x, y, r, a, c):
        return (f'<g transform="translate({f(x)} {f(y)}) rotate({a})">' + line("M-11-34L-4-14H4L11-34Z", 3.5, fill=PAPER if c == POP else POP)
                + f'<circle r="{r}" fill="{c}" stroke="{INK}" stroke-width="4"/><circle r="{f(r*.55)}" fill="none" stroke="{PAPER if c == INK else INK}" stroke-width="2.5"/></g>')
    top = lambda x: 424 - 50 * math.exp(-((x - 300) / 230) ** 2)
    pile = []
    while len(pile) < 84:
        x = rnd.uniform(8, 592)
        y = rnd.uniform(top(x), 436)
        if all(math.hypot(x - a, (y - b) * 1.5) > 19 for a, b in pile):
            pile.append((x, y))
    pile.sort(key=lambda q: q[1])
    colours = [POP, PAPER, POP, "#b9b9b9", PAPER, INK]
    pile = "".join(medal(x, y, 16, rnd.randint(-40, 40), colours[i % 6]) for i, (x, y) in enumerate(pile))
    neck = line("M-18-30L0 12L18-30", 6, INK) + f'<circle cy="18" r="19" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>' + text("3", 0, 27, 25, cut="loud", anchor=.5)
    art += me(286, 310, .92, "happy", left="M-32-16L-74-52", right="M32-16L74-52", front=neck) + pile
    return page(W, H, art + caption(["80+ medals. National bronze.", "12 international selection trials."], 20, 20) + bubble(["My neck hurts."], 474, 172, (346, 246), 25),
                "80+ medals. National bronze. 12 international selection trials. My neck hurts.")


def p_three():
    art = rays(300, 260, 190, 90, 5) + floor(396, PAPER)
    book = f'<g transform="translate(118 178) rotate(-16)">' + line("M-46-30Q-22-42 0-28Q22-42 46-30V30Q22 18 0 32Q-22 18-46 30Z", 5, fill=PAPER) + line("M0-28V32M-34-14L-12-18M-34 0L-12-4M34-14L12-18M34 0L12-4", 4) + "</g>"
    lap = f'<g transform="translate(478 190) rotate(14)">' + line("M-46-36H46V20H-46Z", 5, fill=INK) + line("M-60 22H60L50 34H-50Z", 5, fill=PAPER) + text("work", 0, 2, 24, POP, anchor=.5) + "</g>"
    gun = f'<g transform="translate(268 118) rotate(-10)">{rifle(.92)}</g>'
    arcs = line("M70 250Q60 220 80 214M152 118Q180 98 204 98M420 104Q452 106 468 124M540 250Q552 232 540 216", 5)
    art += f'<ellipse cx="300" cy="396" rx="80" ry="11" fill="url(#t2)"/>' + me(300, 322, .98, "panic", left="M-32-16L-78-66", right="M32-16L78-66", look=2) + book + lap + gun + arcs
    art += line("M226 170L214 158M374 170L388 158", 4)
    return page(W, H, art + caption(["Also: school and a startup job."], 20, 20) + bubble(["I can do", "all three."], 494, 338, (356, 300), 27), "Also: school and a startup job. I can do all three.")


def p_lane():
    art = f'<rect width="{W}" height="300" fill="url(#t1)" opacity=".45"/>' + floor(350, PAPER)
    art += line("M330 118V136M470 118V136", 7) + f'<g transform="translate(372 116)">{rifle(.98)}</g>'
    art += f'<g transform="translate(398 130)"><g class="swing">{line("M0 0V34", 4)}<g transform="translate(0 58)"><rect x="-50" y="-26" width="100" height="50" fill="{POP}" stroke="{INK}" stroke-width="5"/>{text("BRB", 0, 12, 34, cut="loud", anchor=.5)}</g></g></g>'
    art += me(180, 312, .98, "fire", left="M-32-14Q-40 18-6 18", right="M32-14Q50 16 16 20", look=2, legs=False)
    desk = line("M60 344H330V362H60Z", 5, fill=INK) + line("M84 362V440M306 362V440", 8) + line("M128 276H236L246 344H118Z", 5, fill=INK) + text("</>", 182, 322, 32, POP, "loud", .5)
    return page(W, H, art + desk + caption(["I could not do all three."], 20, 20) + caption(["So I picked building."], 580, 384, right=True), "I could not do all three. So I picked building. The rifle hangs on the wall with a tag that says BRB.", SWING + BLINK)


def p_pyrexis():
    bricks = "".join(line(f"M0 {y}H{W}", 3, "#777") + "".join(line(f"M{x+(37 if (y//44)%2 else 0)} {y}v44", 3, "#777") for x in range(0, W, 74)) for y in range(-20, 380, 44))
    art = f'<rect width="{W}" height="{H}" fill="#2a2a2a"/>{bricks}' + floor(374, PAPER)
    art += line("M58 92H300V374H58Z", 6, fill=PAPER) + f'<rect x="100" y="112" width="158" height="46" fill="{INK}"/>' + text("LOGIN", 179, 146, 33, PAPER, "loud", .5)
    # exactly his shape
    hole = me(180, 346, .82, "calm", left="M-32-16L-66-34", right="M32-16L66-34")
    art += f'<clipPath id="door"><rect x="61" y="160" width="236" height="212"/></clipPath><g clip-path="url(#door)" style="filter:brightness(0)">{hole}</g>'
    art += line("M118 176L96 150M248 180L270 162M100 330L74 350M262 330L286 346", 4)
    art += f'<g fill="{PAPER}" stroke="{INK}" stroke-width="4"><path d="M250 392l24-12 12 20-22 10Z"/><path d="M312 402l16-14 18 12-14 14Z"/><path d="M70 400l20-10 8 18-20 6Z"/></g>'
    art += me(446, 348, .92, "smug", left="M-32-14Q-58 0-46-34", right="M32-14Q62 10 34 16", look=-3)
    return page(W, H, art + caption(["Pyrexis breaks into your product", "before someone else does."], 20, 16, 27) + bubble(["Found one."], 492, 124, (466, 172), 27), "Pyrexis breaks into your product before someone else does. There is a hole shaped like Angad in the login door.", BLINK)


def p_sunny():
    art = rays(364, 160, 100, 60, 2, POP) + floor(392, "url(#t3)")
    egg = line("M-74-6C-84-44-46-58-18-54C6-76 48-62 58-36C88-26 86 14 58 22C40 48-6 44-20 34C-48 42-72 26-74-6Z", 5, fill=PAPER)
    art += f'<g transform="translate(364 158) rotate(8) scale(.86)"><g class="flip">{egg}<circle cx="-2" cy="-12" r="27" fill="{POP}" stroke="{INK}" stroke-width="5"/>' + line("M-14-18q4-7 8 0M4-18q4-7 8 0M-10-6q8 9 16 0", 3.5) + "</g></g>"
    for x, t, n in ((92, -9, "LIKE"), (516, 9, "SOLD")):
        art += (f'<g transform="translate({x} 254) rotate({t})"><rect x="-54" y="-92" width="108" height="184" rx="15" fill="{PAPER}" stroke="{INK}" stroke-width="6"/><rect x="-42" y="-74" width="84" height="100" fill="url(#t2)"/>'
                f'<circle r="24" cy="-24" fill="{PAPER}" stroke="{INK}" stroke-width="4"/><path d="M-7-36L13-24L-7-12Z" fill="{INK}"/>{text(n, 0, 66, 32, cut="loud", anchor=.5) if n == "SOLD" else line("M0 72C-34 48-20 28 0 44C20 28 34 48 0 72Z", 5, fill=POP)}</g>')
    pan = line("M58-60H92", 11) + line("M88-72H176Q172-44 150-44H114Q92-44 88-72Z", 5, fill=INK)
    art += line("M330 262Q322 236 334 214M396 262Q406 238 394 214", 4.5)
    art += me(240, 338, .84, "happy", left="M-32-16L-64-52", right="M32-14Q56-14 60-56", front=pan + hand(62, -60), look=3)
    return page(W, H, art + caption(["SunnySideUp turns good creators", "into good ads."], 20, 16, 27), "SunnySideUp turns good creators into good ads.", FLIP)


def p_rocks():
    rnd = random.Random(78)
    art = f'<rect width="{W}" height="{H}" fill="{INK}"/>' + "".join(f'<circle cx="{rnd.randint(8,592)}" cy="{rnd.randint(8,360)}" r="{rnd.choice([1,1.5,2])}" fill="#777"/>' for _ in range(90))
    spots, tries = [], 0
    while len(spots) < 78 and tries < 60000:                       # yes, there are 78
        tries += 1
        r = rnd.uniform(7.5, 16) * (1 - tries / 80000)
        x, y = rnd.uniform(22, 578), rnd.uniform(94, 310)
        if (x < 236 and y > 150) or (x > 250 and y > 300):
            continue
        if all(math.hypot(x - a, y - b) > r + c + 5 for a, b, c in spots):
            spots.append((x, y, r))
    assert len(spots) == 78
    for i, (x, y, r) in enumerate(spots):
        pts = " ".join(f"{f(x + r * rnd.uniform(.78, 1.12) * math.cos(k * math.tau / 8))},{f(y + r * rnd.uniform(.78, 1.12) * math.sin(k * math.tau / 8))}" for k in range(8))
        art += f'<polygon points="{pts}" fill="{POP if i % 13 == 5 else PAPER}" stroke-linejoin="round"/>' + "".join(f'<circle cx="{f(x + r * d * math.cos(t + i))}" cy="{f(y + r * d * math.sin(t + i))}" r="{f(r * q)}" fill="{INK}"/>' for t, d, q in ((0, .42, .26), (2.3, .5, .13), (3.9, .45, .17), (5.0, .62, .1)))
    art += f'<path d="M0 352Q280 340 600 392V440H0Z" fill="{PAPER}"/>'
    scope = f'<g transform="translate(58 -62) rotate(-32)">' + line("M-34-13H40V13H-34Z", 5, fill=POP) + line("M40-19H78V19H40Z", 5, fill=PAPER) + "</g>"
    halo = f'<circle cx="126" cy="238" r="84" fill="{INK}"/><circle cx="126" cy="236" r="79" fill="{GREY}"/><circle cx="126" cy="236" r="75" fill="{PAPER}"/>'
    art += halo + me(126, 330, .84, "happy", left="M-32-16L-54 14", right="M32-16L56-44", front=scope + hand(56, -44), look=3)
    return page(W, H, art + caption(["One week. 78 new asteroids."], 20, 20) + bubble(["Not an astronomer btw"], 424, 366, (204, 300), 26), "One week. 78 new asteroids. Not an astronomer by the way. There are exactly 78 rocks in this panel.")


def p_brain():
    art = f'<rect width="{W}" height="{H}" fill="url(#t1)" opacity=".4"/>' + floor(392, PAPER)
    wires = "".join(line(f"M{x}-{y}C{x+40}-{y+60} 130-{150-i*22} 170-{96-i*20}", 4, c) for i, (x, y, c) in enumerate(((-34, 178, INK), (0, 196, POP), (32, 184, INK), (52, 158, POP))))
    pads = "".join(f'<circle cx="{x}" cy="-{y}" r="10" fill="{PAPER}" stroke="{INK}" stroke-width="4.5"/>' for x, y in ((-34, 178), (0, 196), (32, 184), (52, 158)))
    art += f'<rect x="330" y="108" width="238" height="196" rx="12" fill="{INK}"/><rect x="346" y="124" width="206" height="136" fill="{PAPER}"/>' + line("M420 304V392M478 304V392", 8)
    art += '<g class="wave">'
    for r in range(4):
        rnd, pts, x = random.Random(r + 3), "", 352
        while x < 546:
            pts += f"{'L' if pts else 'M'}{x} {f(142 + r * 33 + rnd.uniform(-12, 12))}"
            x += rnd.randint(5, 12)
        art += line(pts, 3, POP if r == 1 else INK)
    art += "</g>" + text("thinking about lunch", 449, 289, 20, PAPER, anchor=.5)
    art += me(166, 336, .94, "calm", look=4, front=wires + pads)
    return page(W, H, art + caption(["Built a brain reader from scratch."], 20, 20), "Built a brain reader from scratch. The screen says: thinking about lunch.", WAVE + BLINK)


def p_gym():
    art = rays(300, 250, 200, 80, 9, op=.85) + floor(396, PAPER)
    art += line("M92 330H470V352H92Z", 5, fill=INK) + line("M130 352V396M432 352V396", 11) + line("M330 170V330M330 170H346M330 188H346", 9)
    art += me(296, 296, .86, "strain", left=None, right=None, turn=-90)
    art += limb("M306 272L322 196", 16, POP) + limb("M326 274L324 196", 16, POP)
    plate = f'<circle cx="322" cy="156" r="68" fill="{INK}" stroke="{PAPER}" stroke-width="5"/><circle cx="322" cy="156" r="57" fill="none" stroke="{POP}" stroke-width="5"/>' + text("100", 322, 144, 42, PAPER, "loud", .5) + text("KG", 322, 196, 24, PAPER, "loud", .5) + f'<circle cx="322" cy="158" r="8" fill="{PAPER}"/>'
    art += plate
    return page(W, H, art + caption(["100 kg bench. Short arms help."], 20, 20), "100 kg bench. Short arms help.")


def p_guitar():
    art = f'<circle cx="300" cy="270" r="210" fill="url(#t1)" opacity=".55"/>' + floor(392, PAPER)
    art += f'<g transform="translate(486 318)"><rect x="-66" y="-76" width="132" height="150" rx="8" fill="{INK}"/><rect x="-54" y="-42" width="108" height="104" fill="url(#t1)" stroke="{PAPER}" stroke-width="4"/><circle r="38" cy="10" fill="{INK}" stroke="{PAPER}" stroke-width="4"/>' + "".join(f'<circle cx="{x}" cy="-59" r="6" fill="{POP}"/>' for x in (-40, -20, 0)) + "</g>"
    g = ('<g transform="translate(-6 14) rotate(-24)">' + line("M36-7H150V7H36Z", 4.5, fill=INK) + line("M150-11L186-15L182 11L150 9Z", 4.5, fill=PINK)
         + line("M-58 0C-66-34-34-44-14-32C-2-26 8-40 26-40C42-40 38-22 30-14C24-6 26 8 34 14C44 24 34 40 18 36C4 32-6 26-16 34C-38 48-56 30-58 0Z", 5, fill=PINK)
         + f'<circle cx="-12" cy="0" r="11" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>' + line("M-36-10V10M-30 0H150", 3.5, PAPER) + "</g>")
    art += me(230, 326, 1.02, "shut", left="M-32-14Q-54 14-16 14", right="M32-14Q66 0 92-28", front=g + hand(-16, 16) + hand(92, -28), tilt=-5)
    note = lambda x, y, s, t: f'<g transform="translate({x} {y}) rotate({t}) scale({s})">' + line("M0 0V-46L34-54V-8", 6) + f'<ellipse cx="-8" cy="1" rx="11" ry="8" fill="{INK}"/><ellipse cx="26" cy="-7" rx="11" ry="8" fill="{INK}"/></g>'
    art += "".join(f'<g class="float" style="animation-delay:-{d}s">{n}</g>' for d, n in ((0, note(400, 170, 1.1, 8)), (.8, note(500, 150, .8, -10)), (1.5, note(72, 210, .9, -12))))
    return page(W, H, art + caption(["Yes, my guitar is pink."], 20, 20), "Yes, my guitar is pink.", FLOAT)


PANELS = dict(rifle=p_rifle, bronze=p_bronze, three=p_three, lane=p_lane, pyrexis=p_pyrexis, sunny=p_sunny, rocks=p_rocks, brain=p_brain, gym=p_gym, guitar=p_guitar)
