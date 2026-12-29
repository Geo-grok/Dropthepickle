#!/usr/bin/env python3
"""Split the preloaded Inter and Oswald latin fonts into a common-character core and an on-demand remainder.

The core holds ASCII plus the punctuation and symbols used on most pages. Every other character stays available
in the remainder file, which the browser downloads only when a page needs one of those characters.
The original latin files are left unchanged so previously cached stylesheets keep working.
Run again after changing the original latin fonts. Needs: pip install fonttools brotli
"""
import pathlib, re
from fontTools.ttLib import TTFont
from fontTools import subset

FONT_DIR = pathlib.Path(__file__).resolve().parent.parent / "assets" / "fonts"
FAMILIES = ("inter", "oswald")
CORE = set(range(0x20, 0x7F)) | {0x00A0} | set(map(ord, "©·→›–—¹³“”‘’−…™®°•"))

def parse(r):
    out = set()
    for part in r.split(","):
        part = part.strip()[2:]
        a, _, b = part.partition("-")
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

def make(src, chars, dest):
    f = TTFont(src)
    o = subset.Options()
    o.flavor = "woff2"
    o.layout_features = ["*"]
    o.name_IDs = ["*"]
    o.name_languages = ["*"]
    o.name_legacy = True
    o.notdef_outline = True
    s = subset.Subsetter(options=o)
    s.populate(unicodes=chars)
    s.subset(f)
    f.flavor = "woff2"
    f.save(dest)
    print(f"{dest.name}: {dest.stat().st_size} bytes")

css_path = FONT_DIR / "fonts.css"
lines = css_path.read_text().splitlines()
out = []
split_ranges = {}
for fam in FAMILIES:
    src = FONT_DIR / f"{fam}-latin.woff2"
    # On reruns, recover the original range by combining the two existing subsets.
    ranges = set()
    for line in lines:
        if re.search(r"/fonts/" + re.escape(fam) + r"-latin(?:-core|-rest)?\.woff2", line):
            ranges |= parse(re.search(r"unicode-range:([^;}]+)", line).group(1))
    if not ranges:
        raise SystemExit(f"No @font-face rules found for {fam}")
    split_ranges[fam] = ranges
    cmap = set(TTFont(src).getBestCmap())
    make(src, cmap & CORE, FONT_DIR / f"{fam}-latin-core.woff2")
    make(src, cmap - CORE, FONT_DIR / f"{fam}-latin-rest.woff2")

for line in lines:
    if re.search(r"/fonts/(?:inter|oswald)-latin-rest\.woff2", line):
        continue
    m = re.search(r"/fonts/(inter|oswald)-latin(?:-core)?\.woff2", line)
    if not m:
        out.append(line)
        continue
    fam = m.group(1)
    ranges = split_ranges[fam]
    for suffix, chars in (("core", ranges & CORE), ("rest", ranges - CORE)):
        new = re.sub(r"/fonts/" + fam + r"-latin(?:-core)?\.woff2", f"/fonts/{fam}-latin-{suffix}.woff2", line)
        new = re.sub(r"unicode-range:[^;}]+", "unicode-range:" + fmt(chars), new)
        out.append(new)

css_path.write_text("\n".join(out) + "\n")
