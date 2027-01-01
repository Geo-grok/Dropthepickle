#!/usr/bin/env python3
"""Serve Inter's and Oswald's currency symbols from a small on-demand font.

A single prize amount such as ₹25,000 otherwise makes the browser download the whole Inter latin-ext font (or Oswald latin-ext font, for headings).
The original latin-ext file stays published unchanged and still serves every other extended character.
Run again after replacing either latin-ext font. Needs: pip install fonttools brotli
"""
import pathlib, re
from fontTools.ttLib import TTFont
from fontTools import subset

FONT_DIR = pathlib.Path(__file__).resolve().parent.parent / "assets" / "fonts"
SYMBOLS = set(range(0x20A0, 0x20C5)) - {0x20AC}  # € belongs to the basic latin font

def parse(r):
    out = set()
    for part in r.split(","):
        a, _, b = part.strip()[2:].partition("-")
        out.update(range(int(a, 16), int(b or a, 16) + 1))
    return out

def fmt(chars):
    out = []
    for c in sorted(chars):
        if out and out[-1][1] + 1 == c:
            out[-1][1] = c
        else:
            out.append([c, c])
    return ",".join(f"U+{a:04X}" if a == b else f"U+{a:04X}-{b:04X}" for a, b in out)

def weight(line):
    return re.search(r"font-weight:([^;}]+)", line).group(1)

def unicode_range(line):
    return parse(re.search(r"unicode-range:([^;}]+)", line).group(1))

css_path = FONT_DIR / "fonts.css"
lines = css_path.read_text().splitlines()

for fam in ("inter", "oswald"):
    EXT = f"/fonts/{fam}-latin-ext.woff2"
    CURRENCY = f"/fonts/{fam}-currency.woff2"
    ranges = {}
    for line in lines:
        if EXT in line or CURRENCY in line:
            ranges.setdefault(weight(line), set()).update(unicode_range(line))
    if not ranges:
        raise SystemExit(f"No {fam} latin-ext @font-face rules found")

    f = TTFont(FONT_DIR / f"{fam}-latin-ext.woff2")
    o = subset.Options()
    o.flavor = "woff2"
    o.layout_features = ["*"]
    o.name_IDs = ["*"]
    o.name_languages = ["*"]
    o.name_legacy = True
    o.notdef_outline = True
    sub = subset.Subsetter(options=o)
    sub.populate(unicodes=set(f.getBestCmap()) & SYMBOLS)
    sub.subset(f)
    f.flavor = "woff2"
    dest = FONT_DIR / f"{fam}-currency.woff2"
    f.save(dest)

    out = []
    for line in lines:
        if CURRENCY in line:
            continue
        if EXT not in line:
            out.append(line)
            continue
        chars = ranges[weight(line)]
        out.append(re.sub(r"unicode-range:[^;}]+", "unicode-range:" + fmt(chars - SYMBOLS), line))
        currency = re.sub(r"unicode-range:[^;}]+", "unicode-range:" + fmt(chars & SYMBOLS), line.replace(EXT, CURRENCY))
        out.append(currency)
    lines = out
    print(f"{dest.name}: {dest.stat().st_size} bytes")

css_path.write_text("\n".join(lines) + "\n")
