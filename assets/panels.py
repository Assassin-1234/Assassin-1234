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


PANELS = dict(pyrexis=p_pyrexis, sunny=p_sunny)
