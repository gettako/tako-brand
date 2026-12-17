import subprocess, os

ROOT = "/home/claude/tako-brand"

def rsvg(src, out, size=None, width=None, height=None, bg=None):
    cmd = ["rsvg-convert"]
    if size:
        cmd += ["-w", str(size), "-h", str(size)]
    if width:
        cmd += ["-w", str(width)]
    if height:
        cmd += ["-h", str(height)]
    if bg:
        cmd += ["-b", bg]
    cmd += ["-o", out, src]
    subprocess.run(cmd, check=True)

os.makedirs(f"{ROOT}/png/mark", exist_ok=True)
os.makedirs(f"{ROOT}/png/badge", exist_ok=True)
os.makedirs(f"{ROOT}/png/logotype", exist_ok=True)
os.makedirs(f"{ROOT}/png/favicon", exist_ok=True)

# ---- mark (transparent, line style) at standard sizes ----
for sz in [16, 32, 48, 64, 128, 192, 256, 512, 1024]:
    rsvg(f"{ROOT}/svg/logo-mark.svg", f"{ROOT}/png/mark/logo-mark-{sz}.png", size=sz)

# ---- mono variants ----
for sz in [128, 512]:
    rsvg(f"{ROOT}/svg/logo-mark-mono-black.svg", f"{ROOT}/png/mark/logo-mark-mono-black-{sz}.png", size=sz)
    rsvg(f"{ROOT}/svg/logo-mark-mono-white.svg", f"{ROOT}/png/mark/logo-mark-mono-white-{sz}.png", size=sz)

# ---- badge (filled square, transparent corners) ----
for sz in [16, 32, 48, 64, 128, 192, 256, 512, 1024]:
    rsvg(f"{ROOT}/svg/logo-badge.svg", f"{ROOT}/png/badge/logo-badge-{sz}.png", size=sz)

# ---- logotypes at a couple of useful widths (transparent bg) ----
for width in [480, 960, 1600]:
    rsvg(f"{ROOT}/svg/logotype-horizontal-light.svg", f"{ROOT}/png/logotype/logotype-horizontal-light-{width}.png", width=width)
    rsvg(f"{ROOT}/svg/logotype-horizontal-dark.svg", f"{ROOT}/png/logotype/logotype-horizontal-dark-{width}.png", width=width)
for height in [240, 480]:
    rsvg(f"{ROOT}/svg/logotype-stacked-light.svg", f"{ROOT}/png/logotype/logotype-stacked-light-{height}.png", height=height)
    rsvg(f"{ROOT}/svg/logotype-stacked-dark.svg", f"{ROOT}/png/logotype/logotype-stacked-dark-{height}.png", height=height)

# ---- favicon pngs (favicon-safe badge) ----
for sz in [16, 32, 48, 180, 192, 512]:
    rsvg(f"{ROOT}/svg/favicon.svg", f"{ROOT}/png/favicon/favicon-{sz}.png", size=sz)

print("png export done")
