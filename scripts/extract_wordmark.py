import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT_PATH = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
TEXT = "tako"
LETTER_SPACING_EM = -0.02  # matches the approved logo options (-0.02em tracking)

font = TTFont(FONT_PATH)
upm = font["head"].unitsPerEm
glyf = font.getGlyphSet()
cmap = font.getBestCmap()
hmtx = font["hmtx"]

cursor = 0
paths = []
advances = []
for ch in TEXT:
    gname = cmap[ord(ch)]
    glyph = glyf[gname]
    adv, lsb = hmtx[gname]
    pen = SVGPathPen(glyf)
    tpen = TransformPen(pen, (1, 0, 0, 1, cursor, 0))
    glyph.draw(tpen)
    d = pen.getCommands()
    if d:
        paths.append(d)
    letter_spacing_units = LETTER_SPACING_EM * upm
    cursor += adv + letter_spacing_units
    advances.append(adv)

total_width = cursor - (LETTER_SPACING_EM * upm)  # remove trailing tracking
ascent = font["hhea"].ascender
descent = font["hhea"].descender

print("UPM", upm)
print("TOTAL_WIDTH", total_width)
print("ASCENT", ascent)
print("DESCENT", descent)
with open("scripts/wordmark_path.txt", "w") as f:
    f.write(" ".join(paths))
