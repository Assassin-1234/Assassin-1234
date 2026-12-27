"""Draws the README.

    python assets/build.py            redraw from the saved numbers
    python assets/build.py --fetch    get today's numbers first

Standard library only. If GitHub is having a day, the saved numbers are used.
"""
import json, os, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from ink import *
from panels import PANELS
from strips import bag, strips

USER, START = "Assassin-1234", 2020


def get(url, token=None):
    head = {"User-Agent": "Mozilla/5.0"} | ({"Authorization": f"Bearer {token}"} if token else {})
    return urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=30).read().decode("utf-8")


def year(y):
    html = get(f"https://github.com/users/{USER}/contributions?from={y}-01-01&to={y}-12-31")
    counts = dict(re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>\s*(\S+) contribution', html))
    out = {}
    for td in re.findall(r"<td[^>]*data-date=[^>]*>", html):
        day, i = re.search(r'data-date="([^"]+)"', td)[1], re.search(r'id="([^"]+)"', td)[1]
        n = counts.get(i, "No").replace(",", "")
        if day.startswith(str(y)):
            out[day] = int(n) if n.isdigit() else 0
    if len(out) < 365:
        raise RuntimeError(f"calendar for {y} looks wrong")
    return out


def fetch():
    days, months, today = {}, {}, date.today().isoformat()
    with ThreadPoolExecutor(4) as pool:
        for part in pool.map(year, range(START, date.today().year + 1)):
            days |= part
    for d, n in days.items():
        if d <= today:
            months[d[:7]] = months.get(d[:7], 0) + n
    last = re.search(r"([\d,]+)\s+contributions?\s+in the last year", get(f"https://github.com/users/{USER}/contributions"))
    repos = json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100", os.environ.get("GITHUB_TOKEN")))
    first = next(m for m in sorted(months) if months[m])
    return {"total": sum(months.values()), "last_year": int(last[1].replace(",", "")), "stars": sum(r["stargazers_count"] for r in repos if not r["fork"]),
            "months": {m: months[m] for m in sorted(months) if m >= first}}


BOB = "@keyframes bob{0%,to{transform:translateY(0)}50%{transform:translateY(-7px)}}.bob{animation:bob 1.6s ease-in-out infinite}"


SWAY = "@keyframes sway{0%,to{transform:rotate(-1.3deg)}50%{transform:rotate(1.6deg)}}.sway{animation:sway 3.2s ease-in-out infinite}"
BOOKS = [("ASTRONOMY", 176, 0, INK), ("ELECTRONICS", 178, 3, PAPER), ("SATELLITES", 172, -4, POP), ("HACKING", 154, 6, PAPER), ("MARKETS", 160, -6, INK), ("GUITAR", 140, 4, PAPER)]


def books(thick=52):
    """Everything I knew nothing about. Stands on (0, 0); the top half isn't stable."""
    def one(i):
        name, w, dx, c = BOOKS[i]
        ink, y = (PAPER if c == INK else INK), -(i + 1) * thick
        out = f'<rect x="{f(dx - w / 2)}" y="{y}" width="{w}" height="{thick}" rx="7" fill="{c}" stroke="{INK}" stroke-width="5"/>'
        out += "".join(line(f"M{f(dx + k * (w / 2 - 13))} {y + 5}v{thick - 10}", 4, ink) for k in (-1, 1))
        return out + text(name, dx, y + thick / 2 + 8, 23, ink, "loud", .5)
    return "".join(map(one, range(3))) + f'<g transform="translate(0 {-3 * thick})"><g class="sway"><g transform="translate(0 {3 * thick})">' + "".join(map(one, range(3, 6))) + "</g></g></g>"


def cover(small):
    w, h = (640, 860) if small else (1200, 540)
    size = 208 if small else 256
    cap = size * TYPE["loud"]["cap"] / 1000
    sub = ["Cofounder of Audexis and SunnySideUp.", "Ex rifle shooter. Will be back."]
    if small:
        art = f'<path d="M0 440L640 372V860H0Z" fill="{POP}"/><path d="M0 440L640 372V860H0Z" fill="url(#t1)" opacity=".35"/>' + line("M0 440L640 372", 6)
        art += text("ANGAD", 24, 36 + cap, size, cut="loud") + text("KOHLI", 24, 58 + 2 * cap, size, cut="loud")
        cx, cy, s, foot, pile = 324, 652, 1.1, 742, 520
    else:
        art = f'<path d="M848 0H1200V540H770Z" fill="{POP}"/><path d="M848 0H1200V540H770Z" fill="url(#t1)" opacity=".35"/>' + line("M848 0L770 540", 6)
        art += text("ANGAD", 34, 40 + cap, size, cut="loud") + text("KOHLI", 34, 66 + 2 * cap, size, cut="loud")
        cx, cy, s, foot, pile = 902, 420, 1.14, 511, 1092
    art += line(f"M{cx - 90} {foot}H{f(pile + 98)}", 6) + f'<g transform="translate({pile} {foot - 3})">{books()}</g>'
    art += me(cx, cy, s, "smug", left="M-32-14Q-62 4-36 22", right="M32-14Q58 2 88-18", look=3)
    says = ["How hard", "can it be?"]
    if small:
        art += bubble(says, 128, 560, (246, 584), 31) + caption(sub, 24, 770, 25)
    else:
        art += bubble(says, 980, 92, (930, 184), 30) + caption(sub, 40, 446, 25)
    return page(w, h, art, "Angad Kohli. Cofounder of Audexis and SunnySideUp. Ex rifle shooter, will be back. Leaning on a tower of books about astronomy, electronics, satellites, hacking, markets and guitar, saying: how hard can it be?", BLINK + SWAY)


def commits(data, small):
    w, h = (640, 700) if small else (1200, 460)
    months, keys = data["months"], list(data["months"])
    base, tall, left = h - 58, (230 if small else 200), 22
    pitch = (w - 2 * left) / len(keys)
    recent = keys[-14:]
    star = max(recent, key=lambda m: months[m])
    peak = max(months.values())
    art = f'<rect width="{w}" height="{h}" fill="url(#t1)" opacity=".22"/>'
    lane = keys.index("2025-11")
    for i, m in enumerate(keys):
        t = months[m] / peak * tall
        if t:
            art += f'<rect x="{f(left + i * pitch + 1)}" y="{f(base - t)}" width="{f(pitch - 2)}" height="{f(t)}" fill="{POP if i >= lane else INK}" stroke="{INK}" stroke-width="{2 if small else 3}"/>'
        if m.endswith("-01"):
            art += text(m[:4] if not small else "'" + m[2:4], left + i * pitch, h - 22, 22 if small else 20)
    art += line(f"M0 {base}H{w}", 5)
    x = left + (keys.index(star) + .5) * pitch
    y = base - tall * months[star] / peak
    s = .66 if small else .6
    x = min(x, w - 84 * s)
    art += f'<g class="bob">{me(x, y - 80 * s, s, "fire", left="M-32-16L-66-60", right="M32-16L64-62")}</g>'
    say = f"{months[star]} in {date.fromisoformat(star + '-01').strftime('%B')}!"
    art += bubble([say], x - (150 if small else 205), y - (262 if small else 130) * s, (x - 48 * s, y - (200 if small else 128) * s), 25)
    stats = [(f"{data['last_year']:,}", "contributions in 12 months"), (f"{data['total']:,}", f"since {START}"), (f"{data['stars']}", "stars")]
    if small:
        art += text(stats[0][0], 24, 176, 92, POP, "loud", 0, f'stroke="{INK}" stroke-width="9" stroke-linejoin="round" paint-order="stroke"') + text(stats[0][1], 26, 226, 25)
        art += text(stats[1][0], 26, 298, 50, cut="loud") + text(stats[1][1], 26, 328, 23) + text(stats[2][0], 200, 298, 50, cut="loud") + text(stats[2][1], 200, 328, 23)
        art += text("busy, see above", left + 36 * pitch, base - 26, 23, anchor=.5)
    else:
        art += text(stats[0][0], 400, 166, 128, POP, "loud", 0, f'stroke="{INK}" stroke-width="12" stroke-linejoin="round" paint-order="stroke"') + text(stats[0][1], 404, 220, 25)
        art += text(stats[1][0], 404, 298, 60, cut="loud") + text(stats[1][1], 406, 328, 23) + text(stats[2][0], 610, 298, 60, cut="loud") + text(stats[2][1], 612, 328, 23)
        art += text("busy, see above", left + 42 * pitch, base - 24, 22, anchor=.5)
    art += caption(["Meanwhile, on GitHub"], 20, 20)
    return page(w, h, art, f"{data['last_year']:,} contributions in the last 12 months, {data['total']:,} since {START}, {data['stars']} stars. Best recent month: {say}", BOB + BLINK)


def main():
    path = HERE / "numbers.json"
    if "--fetch" in sys.argv:
        try:
            path.write_text(json.dumps(fetch(), indent=1) + "\n", "utf-8", newline="\n")
        except Exception as e:
            print(f"::warning::couldn't refresh, using saved numbers: {e}")
    data = json.loads(path.read_text("utf-8"))
    out = HERE / "manga"
    out.mkdir(exist_ok=True)
    files = {k: fn() for k, fn in PANELS.items()}
    files |= strips()
    count = (HERE.parent / "README.md").read_text("utf-8").count("<code>")
    files |= {"bag": bag(count, False), "bag-small": bag(count, True)}
    files |= {"cover": cover(False), "cover-small": cover(True), "commits": commits(data, False), "commits-small": commits(data, True)}
    for k, v in files.items():
        (out / f"{k}.svg").write_text(v, "utf-8", newline="\n")


if __name__ == "__main__":
    main()
