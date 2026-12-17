import os

ROOT = "/home/claude/tako-brand"
with open(f"{ROOT}/scripts/wordmark_path.txt") as f:
    WORDMARK_D = f.read().strip()

CORAL = "#ff552e"
EMERALD = "#10b981"
INK = "#0b0c14"
PAPER = "#f4f4f5"

UPM = 2048
ASCENT = 1984
DESCENT = -494
TEXT_H = ASCENT - DESCENT  # 2478
TEXT_W = 4346.12

def mark_body(stroke=CORAL, emerald=EMERALD):
    """The hex-node mark, transparent background, as shipped in tako-logo.tsx."""
    return f'''<polygon points="50,6 90,28 90,72 50,94 10,72 10,28" fill="none" stroke="{stroke}" stroke-width="6" stroke-linejoin="miter"/>
<line x1="50" y1="50" x2="50" y2="6" stroke="{stroke}" stroke-width="5"/>
<line x1="50" y1="50" x2="90" y2="72" stroke="{stroke}" stroke-width="5"/>
<line x1="50" y1="50" x2="10" y2="72" stroke="{stroke}" stroke-width="5"/>
<circle cx="50" cy="6" r="6" fill="{stroke}"/>
<circle cx="90" cy="72" r="6" fill="{emerald}"/>
<circle cx="10" cy="72" r="6" fill="{stroke}"/>
<rect x="41" y="41" width="18" height="18" rx="3" fill="{stroke}"/>'''

def mark_mono(color):
    """Single-color mark (for 1-color print, stamping, watermarks)."""
    return f'''<polygon points="50,6 90,28 90,72 50,94 10,72 10,28" fill="none" stroke="{color}" stroke-width="6" stroke-linejoin="miter"/>
<line x1="50" y1="50" x2="50" y2="6" stroke="{color}" stroke-width="5"/>
<line x1="50" y1="50" x2="90" y2="72" stroke="{color}" stroke-width="5"/>
<line x1="50" y1="50" x2="10" y2="72" stroke="{color}" stroke-width="5"/>
<circle cx="50" cy="6" r="6" fill="{color}"/>
<circle cx="90" cy="72" r="6" fill="{color}"/>
<circle cx="10" cy="72" r="6" fill="{color}"/>
<rect x="41" y="41" width="18" height="18" rx="3" fill="{color}"/>'''

def mark_badge():
    """Bolder filled-square variant used as favicon/app-icon/launcher source (app/icon.svg)."""
    return f'''<rect width="100" height="100" rx="20" fill="{CORAL}"/>
<polygon points="50,16 78,33 78,67 50,84 22,67 22,33" fill="none" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>
<circle cx="50" cy="16" r="8" fill="{EMERALD}"/>'''

def mark_badge_fg():
    """Foreground-only artwork for the badge (no rounded-square bg), for Android adaptive icons."""
    return f'''<polygon points="50,16 78,33 78,67 50,84 22,67 22,33" fill="none" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>
<circle cx="50" cy="16" r="8" fill="{EMERALD}"/>'''

def svg(w, h, viewbox, body, extra_attrs=""):
    return f'''<svg width="{w}" height="{h}" viewBox="{viewbox}" fill="none" xmlns="http://www.w3.org/2000/svg"{extra_attrs}>
{body}
</svg>
'''

def write(path, content):
    full = f"{ROOT}/{path}"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)
    print("wrote", path)

# ---- 1. Standalone mark (transparent bg, line style) ----
write("svg/logo-mark.svg", svg(100, 100, "0 0 100 100", mark_body()))

# ---- 2. Mono variants ----
write("svg/logo-mark-mono-black.svg", svg(100, 100, "0 0 100 100", mark_mono(INK)))
write("svg/logo-mark-mono-white.svg", svg(100, 100, "0 0 100 100", mark_mono("#ffffff")))

# ---- 3. Badge / favicon / app-icon source ----
write("svg/logo-badge.svg", svg(100, 100, "0 0 100 100", mark_badge()))

# ---- 4. Wordmark only ----
def wordmark_svg(color):
    return svg(round(TEXT_W/40), round(TEXT_H/40), f"0 0 {TEXT_W:.2f} {TEXT_H:.2f}",
        f'<g transform="translate(0,{ASCENT}) scale(1,-1)"><path d="{WORDMARK_D}" fill="{color}"/></g>')

write("svg/wordmark-light.svg", wordmark_svg(INK))
write("svg/wordmark-dark.svg", wordmark_svg(PAPER))

# ---- 5. Horizontal lockup: mark + wordmark ----
MARK_H = 64.0
MARK_SCALE = MARK_H / 100.0
GAP = 22.0
TEXT_TARGET_H = 46.0
TEXT_SCALE = TEXT_TARGET_H / TEXT_H
TEXT_W_SCALED = TEXT_W * TEXT_SCALE
TEXT_X = MARK_H + GAP
TEXT_Y = (MARK_H - TEXT_TARGET_H) / 2
TOTAL_W = TEXT_X + TEXT_W_SCALED
TOTAL_H = MARK_H

def horizontal_lockup(text_color):
    return svg(round(TOTAL_W), round(TOTAL_H), f"0 0 {TOTAL_W:.2f} {TOTAL_H:.2f}",
        f'''<g transform="scale({MARK_SCALE})">
{mark_body()}
</g>
<g transform="translate({TEXT_X:.3f},{TEXT_Y:.3f}) scale({TEXT_SCALE:.6f})">
<g transform="translate(0,{ASCENT}) scale(1,-1)"><path d="{WORDMARK_D}" fill="{text_color}"/></g>
</g>''')

write("svg/logotype-horizontal-light.svg", horizontal_lockup(INK))
write("svg/logotype-horizontal-dark.svg", horizontal_lockup(PAPER))

# ---- 6. Stacked lockup: mark above wordmark, centered ----
S_MARK_H = 72.0
S_MARK_SCALE = S_MARK_H / 100.0
S_GAP = 18.0
S_TEXT_TARGET_H = 40.0
S_TEXT_SCALE = S_TEXT_TARGET_H / TEXT_H
S_TEXT_W_SCALED = TEXT_W * S_TEXT_SCALE
S_TOTAL_W = max(S_MARK_H, S_TEXT_W_SCALED)
S_TOTAL_H = S_MARK_H + S_GAP + S_TEXT_TARGET_H
MARK_X = (S_TOTAL_W - S_MARK_H) / 2
TEXT_X2 = (S_TOTAL_W - S_TEXT_W_SCALED) / 2
TEXT_Y2 = S_MARK_H + S_GAP

def stacked_lockup(text_color):
    return svg(round(S_TOTAL_W), round(S_TOTAL_H), f"0 0 {S_TOTAL_W:.2f} {S_TOTAL_H:.2f}",
        f'''<g transform="translate({MARK_X:.3f},0) scale({S_MARK_SCALE})">
{mark_body()}
</g>
<g transform="translate({TEXT_X2:.3f},{TEXT_Y2:.3f}) scale({S_TEXT_SCALE:.6f})">
<g transform="translate(0,{ASCENT}) scale(1,-1)"><path d="{WORDMARK_D}" fill="{text_color}"/></g>
</g>''')

write("svg/logotype-stacked-light.svg", stacked_lockup(INK))
write("svg/logotype-stacked-dark.svg", stacked_lockup(PAPER))

# ---- 7. Favicon source (reuse badge, standard 32x32 target handled at render time) ----
write("svg/favicon.svg", svg(100, 100, "0 0 100 100", mark_badge()))

# ---- 8. Android adaptive icon layers ----
# Background: full-bleed coral, 108x108dp canvas (no safe-zone shrink needed for a flat color)
write("android/src/ic_launcher_background.svg", svg(108, 108, "0 0 108 108", f'<rect width="108" height="108" fill="{CORAL}"/>'))
# Foreground: mark artwork centered inside the 66dp safe zone of a 108dp canvas
FG_SAFE = 66.0
FG_SCALE = FG_SAFE / 100.0
FG_OFFSET = (108 - FG_SAFE) / 2
write("android/src/ic_launcher_foreground.svg", svg(108, 108, "0 0 108 108",
    f'<g transform="translate({FG_OFFSET:.3f},{FG_OFFSET:.3f}) scale({FG_SCALE:.6f})">{mark_badge_fg()}</g>'))
# Monochrome (Android 13+ themed icon layer): single-color silhouette of the foreground
write("android/src/ic_launcher_monochrome.svg", svg(108, 108, "0 0 108 108",
    f'<g transform="translate({FG_OFFSET:.3f},{FG_OFFSET:.3f}) scale({FG_SCALE:.6f})">'
    f'<polygon points="50,16 78,33 78,67 50,84 22,67 22,33" fill="none" stroke="#ffffff" stroke-width="11" stroke-linejoin="round"/>'
    f'<circle cx="50" cy="16" r="8" fill="#ffffff"/></g>'))
# Legacy flat launcher (square/round masks applied by the OS from this single image)
write("android/src/ic_launcher_legacy.svg", svg(108, 108, "0 0 108 108",
    f'<g transform="translate(4,4) scale(1.0)">{mark_badge()}</g>'))

print("TOTAL_W horizontal", TOTAL_W, "TOTAL_H", TOTAL_H)
print("S_TOTAL_W", S_TOTAL_W, "S_TOTAL_H", S_TOTAL_H)

# ---- 9. GitHub org avatar: full-bleed square, solid bg, safe-zone padded for circular crop ----
AV_SAFE = 72.0  # artwork stays inside this circle-safe zone within the 100x100 canvas
AV_SCALE = AV_SAFE / 100.0
AV_OFFSET = (100 - AV_SAFE) / 2
write("svg/github-org-avatar.svg", svg(100, 100, "0 0 100 100",
    f'<rect width="100" height="100" fill="{CORAL}"/>'
    f'<g transform="translate({AV_OFFSET:.3f},{AV_OFFSET:.3f}) scale({AV_SCALE:.6f})">{mark_badge_fg()}</g>'))
print("github org avatar written")
