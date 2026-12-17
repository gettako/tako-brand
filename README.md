# TAKO Brand Assets

Logo, icon, and app-icon assets for [TAKO](https://gettako.dev) — a lighter,
self-hosted alternative to Dokploy/Coolify.

The mark is the **Hex Node** design: a hexagon (container) wrapping a
three-node graph, with one node fixed to the emerald "healthy" telemetry
color used across the console's status badges. It is the same mark shipped
in `gettako/tako` as `console/components/ui/tako-logo.tsx`.

## Colors

| Role               | Hex       | Usage                                   |
| ------------------- | --------- | ---------------------------------------- |
| Primary (coral)      | `#ff552e` | Mark strokes, wordmark accent, badge bg   |
| Telemetry (emerald)  | `#10b981` | The one fixed "healthy node" dot          |
| Ink (dark neutral)   | `#0b0c14` | Dark-bg lockups, badge outline, dark text |
| Paper (light neutral)| `#f4f4f5` | Wordmark color on dark backgrounds        |

## What's here

```
svg/                         Vector masters — edit these, regenerate the rest
  logo-mark.svg               Icon only, transparent bg, line style (primary mark)
  logo-mark-mono-black.svg    Single-color mark, black (print, stamps, watermarks)
  logo-mark-mono-white.svg    Single-color mark, white (dark/photo backgrounds)
  logo-badge.svg              Filled rounded-square badge (favicon / app-icon source)
  wordmark-light.svg          "tako" wordmark alone, dark ink (Inter ExtraBold, outlined)
  wordmark-dark.svg           "tako" wordmark alone, light paper
  logotype-horizontal-light.svg   Mark + wordmark side by side, for light backgrounds
  logotype-horizontal-dark.svg    Mark + wordmark side by side, for dark backgrounds
  logotype-stacked-light.svg      Mark above wordmark, centered, for light backgrounds
  logotype-stacked-dark.svg       Mark above wordmark, centered, for dark backgrounds
  favicon.svg                  Same as logo-badge.svg, kept as the favicon source name
  github-org-avatar.svg        Full-bleed coral square, artwork padded to survive a circular crop

png/
  mark/        logo-mark-{16..1024}.png, mono variants (transparent bg)
  badge/       logo-badge-{16..1024}.png (filled square, transparent corners)
  logotype/    horizontal + stacked lockups at a few useful widths/heights
  avatar/      github-org-avatar-{460,500,512,1024}.png (solid bg, no transparent corners)
  favicon/     favicon.ico (16/32/48), favicon-16x16.png, favicon-32x32.png,
               apple-touch-icon.png (180), android-chrome-192x192.png,
               android-chrome-512x512.png, site.webmanifest

android/
  src/                         The 3 adaptive-icon layers as SVG (edit these)
  mipmap-{m,h,x,xx,xxx}hdpi/    Legacy + adaptive PNGs at every density
  mipmap-anydpi-v26/            ic_launcher.xml / ic_launcher_round.xml (API 26+ adaptive icon)
  values/ic_launcher_background.xml   Background color resource
  playstore-icon-512.png        Play Console listing icon (512x512, full bleed)

scripts/                      Regenerate every PNG/Android asset from the SVG masters
  extract_wordmark.py          Extracts "tako" letterform outlines from Inter ExtraBold
  gen_svgs.py                  Builds every file under svg/ and android/src/
  gen_png.py                   Rasterizes svg/ into png/
  gen_android.py                Rasterizes android/src/ into every mipmap density
```

## Using it

- **Website / console UI**: `svg/logo-mark.svg` for the icon alone (sidebar, loading
  screen — same as `tako-logo.tsx`); `svg/logotype-horizontal-*.svg` where the
  wordmark should ship with it (marketing pages, README headers, docs).
- **Favicon**: drop the contents of `png/favicon/` next to your `app/` or `public/`
  folder; it already matches what `gettako/tako`'s `console/app/favicon.ico` ships.
- **Android app (tako-mobile)**: copy `android/mipmap-*/`, `android/mipmap-anydpi-v26/`,
  and `android/values/ic_launcher_background.xml` straight into
  `android/app/src/main/res/`. `playstore-icon-512.png` is for the Play Console
  listing, not the APK.
- **GitHub org avatar**: `png/avatar/github-org-avatar-500.png` (GitHub's org
  settings accept up to 1024px, but shows a crop/zoom tool, so 500px is the
  comfortable baseline). It's a full-bleed solid square — no rounded or
  transparent corners — with the mark padded inward so it still reads if
  GitHub (or anywhere else) masks it to a circle.
- **Dark vs light**: the mark's own stroke colors (coral/emerald) don't change
  between backgrounds — only the wordmark's ink flips between `#0b0c14` and
  `#f4f4f5`. Use the `-dark` variant on anything `#0b0c14` or darker.

## Regenerating assets

If the brand colors or the mark's geometry ever change, edit the Python
builders under `scripts/`, which hold the shape data as plain coordinates
(matching `tako-logo.tsx`'s SVG paths), then:

```bash
python3 scripts/extract_wordmark.py   # only needed if the wordmark text/font/tracking changes
python3 scripts/gen_svgs.py           # rebuilds svg/ and android/src/
python3 scripts/gen_png.py            # rebuilds png/
python3 scripts/gen_android.py        # rebuilds android/mipmap-*/
```

Requires `rsvg-convert`, Pillow, and `fonttools` (for the wordmark text-to-path
step only). The wordmark is Inter ExtraBold converted to outlines, so it
renders identically everywhere without depending on a font being installed.

## Don'ts

- Don't recolor the mark to anything outside coral/emerald/ink — the emerald
  node is load-bearing: it's the same color as a "healthy" status badge
  elsewhere in the product, and the logo quotes it on purpose.
- Don't stretch the mark non-uniformly; its hexagon keeps a 1:1 aspect ratio.
- Don't drop the badge's rounded corners when using it as a flat app icon —
  `logo-badge.svg` is already the "favicon-safe" bolder redraw (thicker
  strokes, fewer nodes) made specifically to stay legible at 16px; the
  thin-line `logo-mark.svg` was tried first and found unreadable that small.
