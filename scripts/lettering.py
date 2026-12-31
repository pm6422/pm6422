"""Draws text as SVG outlines, because images on GitHub cannot load web fonts."""

import json
import re
from pathlib import Path

FONT = json.loads((Path(__file__).parent / "font/space-grotesk.json").read_text())


def number(value):
    return f"{value:.1f}".rstrip("0").rstrip(".")


def width(text, size, weight, track=0):
    font = FONT[str(weight)]
    return sum(font["glyphs"][c][0] * size / font["em"] + track for c in text)


def text(value, x, y, size, weight, css, track=0):
    font = FONT[str(weight)]
    scale = size / font["em"]
    path = []
    for char in value:
        advance, commands = font["glyphs"][char]
        for command, args in re.findall(r"([MLHVQCZ])([^MLHVQCZ]*)", commands):
            values = [float(v) for v in re.findall(r"-?\d+", args)]
            if command == "H":
                points = [x + v * scale for v in values]
            elif command == "V":
                points = [y - v * scale for v in values]
            else:
                points = [x + v * scale if i % 2 == 0 else y - v * scale for i, v in enumerate(values)]
            path.append(command + " ".join(number(p) for p in points))
        x += advance * scale + track
    return f'<path class="{css}" d="{"".join(path)}"/>'
