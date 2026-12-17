import subprocess, os

ROOT = "/home/claude/tako-brand"
AND = f"{ROOT}/android"

DENSITIES = {
    "mdpi": 1.0,
    "hdpi": 1.5,
    "xhdpi": 2.0,
    "xxhdpi": 3.0,
    "xxxhdpi": 4.0,
}

def rsvg(src, out, size):
    subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), "-o", out, src], check=True)

for density, mult in DENSITIES.items():
    d = f"{AND}/mipmap-{density}"
    os.makedirs(d, exist_ok=True)
    # adaptive icon layers: 108dp canvas
    px108 = round(108 * mult)
    rsvg(f"{AND}/src/ic_launcher_foreground.svg", f"{d}/ic_launcher_foreground.png", px108)
    rsvg(f"{AND}/src/ic_launcher_background.svg", f"{d}/ic_launcher_background.png", px108)
    rsvg(f"{AND}/src/ic_launcher_monochrome.svg", f"{d}/ic_launcher_monochrome.png", px108)
    # legacy launcher icon (square): 48dp base
    px48 = round(48 * mult)
    rsvg(f"{AND}/src/ic_launcher_legacy.svg", f"{d}/ic_launcher.png", px48)
    rsvg(f"{AND}/src/ic_launcher_legacy.svg", f"{d}/ic_launcher_round.png", px48)

# Play Store listing icon: 512x512, full bleed, flat PNG (no transparency expected by Play Console)
rsvg(f"{ROOT}/svg/logo-badge.svg", f"{AND}/playstore-icon-512.png", 512)

print("android export done")
