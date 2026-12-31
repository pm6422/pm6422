"""Draws the GitHub activity of a user as SVG images, in the style of the header.

    GITHUB_TOKEN=... python3 scripts/stats.py <login> <output folder>

Needs only the standard library. STATS_JSON=<file> reads a saved answer instead of asking GitHub.
"""

import json
import math
import os
import sys
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path

from lettering import text, width

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount contributionLevel } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      nodes {
        stargazerCount
        languages(first: 20, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } }
      }
    }
  }
}
"""

# Markup and build files say little about what somebody programs in.
IGNORED_LANGUAGES = {"HTML", "CSS", "SCSS", "Less", "Dockerfile", "Shell", "Batchfile", "Makefile", "FreeMarker", "Mustache"}
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
THEMES = {
    "dark": {
        "ink": "#f0f6fc", "muted": "#9198a1", "accent": "#ffa24d", "shade": (0.74, 0.52),
        "levels": ["#1b2538", "#23468f", "#2f5fc4", "#4d82ea", "#9cc0ff"],
        "languages": ["#9cc0ff", "#4d82ea", "#2f5fc4", "#23468f", "#5b6675"],
    },
    "light": {
        "ink": "#1f2328", "muted": "#59636e", "accent": "#e06c00", "shade": (0.88, 0.76),
        "levels": ["#e7edf8", "#c2d5ff", "#8fb2f7", "#5f8dec", "#2f5fc4"],
        "languages": ["#23468f", "#3a68cc", "#6d9ff5", "#a9c5fb", "#b4bcc6"],
    },
}
WEEK, DAY = (15, 5), (-12, 6)  # how far one week and one day move on the image
MAX_HEIGHT = 56


def fetch(login):
    if os.environ.get("STATS_JSON"):
        return json.loads(Path(os.environ["STATS_JSON"]).read_text())
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        answer = json.load(response)
    if answer.get("errors"):
        raise SystemExit(f"GitHub answered with errors: {answer['errors']}")
    return answer


def longest_streak(days):
    longest = current = 0
    for day in days:
        current = current + 1 if day["contributionCount"] else 0
        longest = max(longest, current)
    return longest


def languages(repositories):
    sizes = Counter()
    for repository in repositories:
        for edge in repository["languages"]["edges"]:
            if edge["node"]["name"] not in IGNORED_LANGUAGES:
                sizes[edge["node"]["name"]] += edge["size"]
    total = sum(sizes.values())
    if not total:
        return []
    top = [(name, size / total) for name, size in sizes.most_common(4)]
    rest = 1 - sum(share for _, share in top)
    return top + ([("Other", rest)] if rest >= 0.005 else [])


def darken(color, factor):
    return "#" + "".join(f"{round(int(color[i:i + 2], 16) * factor):02x}" for i in (1, 3, 5))


def skyline(weeks, busiest, x0, y0):
    peak = max(busiest["contributionCount"], 1)
    bars = []
    for w, week in enumerate(weeks):
        for day in week["contributionDays"]:
            count = day["contributionCount"]
            height = 2 + math.sqrt(count / peak) * MAX_HEIGHT if count else 2
            css = "a" if count and day is busiest else f"l{LEVELS.index(day['contributionLevel'])}"
            d = day["weekday"]
            x, y = x0 + w * WEEK[0] + d * DAY[0], y0 + w * WEEK[1] + d * DAY[1]
            (ux, uy), (vx, vy) = [(a * 0.84, b * 0.84) for a, b in (WEEK, DAY)]
            top = y - height
            bars.append(
                f'<path class="{css}s" d="M{x + vx:.1f} {top + vy:.1f}l{ux:.1f} {uy:.1f}v{height:.1f}l{-ux:.1f} {-uy:.1f}z"/>'
                f'<path class="{css}r" d="M{x + ux:.1f} {top + uy:.1f}l{vx:.1f} {vy:.1f}v{height:.1f}l{-vx:.1f} {-vy:.1f}z"/>'
                f'<path class="{css}" d="M{x:.1f} {top:.1f}l{ux:.1f} {uy:.1f}l{vx:.1f} {vy:.1f}l{-ux:.1f} {-uy:.1f}z"/>'
            )
    return "".join(bars)


def language_bar(shares, x, y, length, columns):
    parts, position = [text("Languages in public repositories", x, y, 15.5, 500, "ink")], x
    for i, (_, share) in enumerate(shares):
        size = share * length
        parts.append(f'<rect class="g{i}" x="{position:.1f}" y="{y + 14}" width="{max(size - 2, 1):.1f}" height="9" rx="2"/>')
        position += size
    left, line = x, y + 46
    for i, (name, share) in enumerate(shares):
        if i and i % columns == 0:
            left, line = x, line + 24
        label = f"{name} {share:.0%}"
        parts.append(f'<rect class="g{i}" x="{left:.1f}" y="{line - 9}" width="9" height="9" rx="2"/>' + text(label, left + 15, line, 14.5, 400, "muted"))
        left += 15 + width(label, 14.5, 400) + 18
    return "".join(parts)


def draw(theme, data, small):
    colors = THEMES[theme]
    calendar = data["contributionsCollection"]["contributionCalendar"]
    repositories = data["repositories"]["nodes"]
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
    busiest = max(days, key=lambda day: day["contributionCount"])
    shares = languages(repositories)
    figures = [
        (f"{calendar['totalContributions']:,}", "contributions"),
        (f"{sum(1 for day in days if day['contributionCount'])}", "active days"),
        (f"{longest_streak(days)}", "days in a row"),
        (f"{sum(repository['stargazerCount'] for repository in repositories):,}", "stars"),
    ]
    when = date.fromisoformat(busiest["date"])
    note = f"Busiest day: {when.day} {when:%B}, {busiest['contributionCount']} contributions"

    if small:
        size, weeks = "0 0 560 560", calendar["weeks"][-31:]
        places = [(3 + i % 2 * 270, 44 + i // 2 * 82) for i in range(4)]
        ground, bar, bar_length, columns, note_at = (90, 236), (3, 474), 520, 5, (3, 440)
    else:
        size, weeks = "0 0 1000 425", calendar["weeks"]
        places = [(x, 44) for x in (512, 654, 772, 912)]
        ground, bar, bar_length, columns, note_at = (92, 86), (3, 318), 420, 5, (3, 394)

    fills = {**{f"l{i}": color for i, color in enumerate(colors["levels"])}, "a": colors["accent"]}
    front, side = colors["shade"]
    css = "".join(
        f".{name}{{fill:{color}}}.{name}s{{fill:{darken(color, front)}}}.{name}r{{fill:{darken(color, side)}}}"
        for name, color in fills.items()
    )
    css += "".join(f".g{i}{{fill:{color}}}" for i, color in enumerate(colors["languages"]))
    css += f".ink{{fill:{colors['ink']}}}.muted{{fill:{colors['muted']}}}"
    body = skyline(weeks, busiest, *ground)
    for (value, label), (x, y) in zip(figures, places):
        body += text(value, x, y, 40, 700, "ink", -0.8) + text(label, x + 1, y + 24, 15.5, 400, "muted")
    if shares:
        body += language_bar(shares, *bar, bar_length, columns)
    x, y = note_at
    if busiest["contributionCount"]:
        body += f'<rect class="a" x="{x}" y="{y - 9}" width="9" height="9" rx="2"/>' + text(note, x + 15, y, 14.5, 400, "muted")
    title = "GitHub activity of the last year: " + ", ".join(f"{value} {label}" for value, label in figures)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{size}" role="img"><title>{title}</title><style>{css}</style>{body}</svg>'


def main():
    login, folder = sys.argv[1], Path(sys.argv[2])
    data = fetch(login)["data"]["user"]
    folder.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        for small in (False, True):
            (folder / f"stats-{theme}{'-small' if small else ''}.svg").write_text(draw(theme, data, small))


if __name__ == "__main__":
    main()
