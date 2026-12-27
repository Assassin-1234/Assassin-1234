"""Pens, paper and one short character. Everything in the manga is drawn with this."""
import json, math, random
from pathlib import Path

HERE = Path(__file__).parent
TYPE = json.loads((HERE / "type.json").read_text("utf-8"))
INK, PAPER, POP, PINK, GREY = "#141414", "#FFFFFF", "#FF6A13", "#FF8FBE", "#8a8a8a"


def f(v):
    return f"{v:.1f}".removesuffix(".0")


def width(s, size, cut="talk"):
    return sum(TYPE[cut]["glyphs"][c][0] for c in s) * size / TYPE[cut]["upm"]


def text(s, x, y, size, fill=INK, cut="talk", anchor=0.0, extra=""):
    k = size / TYPE[cut]["upm"]
    x -= anchor * width(s, size, cut)
    out = []
    for c in s:
        adv, cmds = TYPE[cut]["glyphs"][c]
        for op, *p in cmds:
            out.append(op + " ".join(f(x + v * k) if i % 2 == 0 else f(y - v * k) for i, v in enumerate(p)))
        x += adv * k
    return f'<path fill="{fill}" {extra} d="{"".join(out)}"/>'


def sfx(s, x, y, size, turn=-8, fill=POP):
    """Sound effect: fat, tilted, outlined twice."""
    w = width(s, size, "loud")
    body = text(s, -w / 2, size * .34, size, fill, "loud", 0, f'stroke="{INK}" stroke-width="{f(size * .13)}" stroke-linejoin="round" paint-order="stroke"')
    back = text(s, -w / 2, size * .34, size, PAPER, "loud", 0, f'stroke="{PAPER}" stroke-width="{f(size * .26)}" stroke-linejoin="round"')
    return f'<g transform="translate({x} {y}) rotate({turn}) skewX(-8)">{back}{body}</g>'


def caption(lines, x, y, size=29, right=False):
    """Narration box."""
    w = max(width(l, size) for l in lines) + 32
    h = len(lines) * size * 1.24 + 22
    if right:
        x -= w
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{INK}"/>'
            + "".join(text(l, x + 16, y + 11 + size * (.93 + i * 1.24), size, PAPER) for i, l in enumerate(lines)))


def bubble(lines, x, y, tail, size=28):
    """Speech. (x, y) is the centre, tail is where the mouth is."""
    w = max(width(l, size) for l in lines) / 2 + 30
    h = len(lines) * size * .62 + 22
    a = math.atan2(tail[1] - y, tail[0] - x)
    p = lambda d: (x + w * .93 * math.cos(a + d), y + h * .93 * math.sin(a + d))
    (x1, y1), (x2, y2) = p(.24), p(-.24)
    t = f"M{f(x1)} {f(y1)}L{f(tail[0])} {f(tail[1])}L{f(x2)} {f(y2)}"
    return (f'<path d="{t}Z" fill="{PAPER}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<rect x="{f(x - w)}" y="{f(y - h)}" width="{f(2 * w)}" height="{f(2 * h)}" rx="{f(min(w, h) * .92)}" fill="{PAPER}" stroke="{INK}" stroke-width="4.5"/>'
            f'<path d="{t}Z" fill="{PAPER}"/>'
            + "".join(text(l, x, y + size * (.36 + (i - (len(lines) - 1) / 2) * 1.2), size, anchor=.5) for i, l in enumerate(lines)))


def rays(cx, cy, r, n=70, seed=1, fill=INK, far=900, op=1):
    """Focus lines."""
    rnd, out = random.Random(seed), []
    for i in range(n):
        a = math.tau * (i + rnd.random() * .8) / n
        w, r0 = rnd.uniform(.004, .017), r * rnd.uniform(1, 1.35)
        out.append(f"M{f(cx + r0 * math.cos(a))} {f(cy + r0 * math.sin(a))}L{f(cx + far * math.cos(a - w))} {f(cy + far * math.sin(a - w))}L{f(cx + far * math.cos(a + w))} {f(cy + far * math.sin(a + w))}Z")
    return f'<path fill="{fill}" opacity="{op}" d="{"".join(out)}"/>'


def line(d, w=5, c=INK, fill="none"):
    return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def limb(d, w=17, c=PAPER):
    return line(d, w + 9) + line(d, w, c)


def head(mood="calm", look=0):
    """Quiff, glasses, attitude. look: -4..4, where the eyes point."""
    face = "M-55-98C-58-52-32-34 0-34C32-34 58-52 55-98C54-134 30-148 0-148C-30-148-54-134-55-98Z"
    ears = line("M-55-92C-70-98-72-70-53-70", 5, fill=PAPER) + line("M55-92C70-98 72-70 53-70", 5, fill=PAPER)
    hair = ("M-59-88C-66-112-66-132-54-148C-62-152-64-160-62-166C-52-162-48-164-44-170C-42-182-30-196-14-198C-16-192-15-189-12-187C4-206 34-208 52-194"
            "C46-193 43-190 43-187C60-184 72-168 68-150C65-148 62-147 60-147C66-128 64-108 59-88C54-96 53-108 51-118C44-122 38-128 35-134C14-124-22-122-44-132C-49-124-52-104-59-88Z")
    shine = line("M-30-168C-20-182-4-188 10-186M18-190C30-192 40-188 46-180M-6-164C12-174 34-172 48-160", 4, "#6a6a6a")
    eyes = ""
    for s in (-1, 1):
        x = s * 25
        if mood == "happy":
            eyes += line(f"M{x-10}-80Q{x}-94 {x+10}-80", 6)
        elif mood == "shut":
            eyes += line(f"M{x-10}-84Q{x}-76 {x+10}-84", 6)
        elif mood == "strain":
            eyes += line(f"M{x-9*s}-92L{x+7*s}-83L{x-9*s}-74", 6)
        elif mood == "panic":
            eyes += f'<circle cx="{x}" cy="-83" r="11" fill="{PAPER}"/><circle cx="{x+look}" cy="-83" r="4.5" fill="{INK}"/>'
        elif mood == "aim" and s == -1:
            eyes += line(f"M{x-10}-84Q{x}-78 {x+10}-84", 6)
        else:
            eyes += (f'<ellipse cx="{x+look}" cy="-83" rx="9" ry="12.500" fill="{INK}"/><circle cx="{x+look+3}" cy="-88" r="4" fill="{PAPER}"/><circle cx="{x+look-3}" cy="-77" r="2" fill="{PAPER}"/>')
    specs = "".join(f'<rect x="{x-20}" y="-101" width="40" height="36" rx="12" fill="{PAPER if mood != "shine" else PAPER}" stroke="{INK}" stroke-width="5"/>' for x in (-25, 25))
    specs2 = line("M-5-86Q0-91 5-86", 5) + line("M-45-88L-54-91M45-88L54-91", 5)
    brow = {"calm": "M-38-111Q-26-118-13-113M13-113Q26-118 38-111", "smug": "M-38-112Q-26-116-12-109M12-116Q26-124 38-114", "aim": "M-38-114L-13-108M13-108L38-114",
            "fire": "M-40-118L-12-107M12-107L40-118", "strain": "M-38-117L-13-108M13-108L38-117", "panic": "M-38-112Q-28-122-14-120M14-120Q28-122 38-112"}.get(mood, "M-38-113Q-26-120-13-115M13-115Q26-120 38-113")
    mouth = {"calm": line("M-10-53Q0-47 11-54", 5), "smug": line("M-8-51Q6-46 17-57", 5), "aim": line("M-7-51H8", 5), "strain": f'<rect x="-15" y="-59" width="30" height="13" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="4.500"/>' + line("M-15-52.500H15M-5-59V-46M5-59V-46", 2.5),
             "panic": line("M-16-52Q-10-59-5-52T5-52T16-53", 5), "fire": f'<path d="M-17-60H17C16-44 8-42 0-42C-8-42-16-44-17-60Z" fill="{INK}"/><path d="M-13-58H13V-55H-13Z" fill="{PAPER}"/>',
             "happy": f'<path d="M-15-60H15C14-46 7-44 0-44C-7-44-14-46-15-60Z" fill="{INK}"/><path d="M-7-48C-4-52 4-52 7-48C3-45-3-45-7-48Z" fill="{POP}"/>', "shut": line("M-9-53Q0-47 9-53", 5)}[mood]
    return ears + line(face, 5, fill=PAPER) + f'<path d="{hair}" fill="{INK}"/>' + shine + specs + f'<g class="eyes">{eyes}</g>' + specs2 + line(brow, 6) + mouth


def body(top=POP, legs=True):
    """Hoodie, trousers, sneakers."""
    out = ""
    if legs:
        out += limb("M-15 30L-17 66", 19, INK) + limb("M15 30L17 66", 19, INK)
        out += line("M-36 80C-38 66-26 62-10 64L-7 80Z", 4.5, fill=PAPER) + line("M36 80C38 66 26 62 10 64L7 80Z", 4.5, fill=PAPER)
    out += line("M-24-34C-36-30-38-6-35 38Q0 48 35 38C38-6 36-30 24-34Q0-22-24-34Z", 5, fill=top)
    out += line("M-20-34Q0-14 20-34", 5) + line("M-7-24V-8M7-24V-8", 3.5) + line("M-18 18H18L23 34H-23Z", 4)
    return out


def hand(x, y, r=11):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="4.5"/>'


def me(x, y, s=1.0, mood="calm", left="M-32-16L-50 20", right="M32-16L50 20", look=0, turn=0, tilt=0, front="", back="", legs=True, flip=False):
    """Arms are paths from the shoulder; hands go on the end of them."""
    def arm(d):
        end = [float(v) for v in d.replace("M", " ").replace("L", " ").replace("Q", " ").replace("-", " -").split()][-2:]
        return limb(d, 17, POP) + hand(*end)
    sx = -s if flip else s
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({sx} {s})">{back}{body(legs=legs)}'
            f'<g transform="rotate({tilt} 0 -40)">{head(mood, look)}</g>{arm(left) if left else ""}{arm(right) if right else ""}{front}</g>')


DEFS = (f'<pattern id="t1" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="4.5" cy="4.5" r="1.7" fill="{INK}"/></pattern>'
        f'<pattern id="t2" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="4.5" cy="4.5" r="2.9" fill="{INK}"/></pattern>'
        f'<pattern id="t3" width="11" height="11" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="5.5" cy="5.5" r="3" fill="{POP}"/></pattern>')


BLINK = "@keyframes blink{0%,93%,to{transform:scaleY(1)}96%{transform:scaleY(.08)}}.eyes{transform-box:fill-box;transform-origin:center;animation:blink 4.2s infinite}"
SWING = "@keyframes swing{0%,to{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}.swing{animation:swing 2.4s ease-in-out infinite}"
FLIP = "@keyframes flip{0%,20%{transform:translateY(0)}45%{transform:translateY(-14px) rotate(180deg)}70%,to{transform:translateY(0) rotate(360deg)}}.flip{transform-box:fill-box;transform-origin:center;animation:flip 3s ease-in-out infinite}"
FLOAT = "@keyframes float{0%,to{transform:translateY(0)}50%{transform:translateY(-12px)}}.float{animation:float 2.2s ease-in-out infinite}"
WAVE = "@keyframes wave{0%,to{transform:scaleY(1)}30%{transform:scaleY(.3)}55%{transform:scaleY(1.25)}80%{transform:scaleY(.6)}}.wave>*{transform-box:fill-box;transform-origin:center;animation:wave 1.5s ease-in-out infinite}.wave>:nth-child(2){animation-duration:1.1s}.wave>:nth-child(3){animation-duration:1.9s}.wave>:nth-child(4){animation-duration:1.3s}"


def page(w, h, art, label, css="", bg=PAPER):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f'<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs>{DEFS}<clipPath id="f"><rect x="3" y="3" width="{w-6}" height="{h-6}"/></clipPath></defs>'
            f'<g clip-path="url(#f)"><rect width="{w}" height="{h}" fill="{bg}"/>{art}</g><rect x="3" y="3" width="{w-6}" height="{h-6}" fill="none" stroke="{INK}" stroke-width="6"/></svg>\n')
