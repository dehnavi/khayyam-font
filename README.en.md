<div align="center">

<img src="Logo/khayyam-logo-icon.svg" alt="Khayyam logo" width="96">

<img src="Demos/images/khayyam-cover.png" alt="Khayyam, a Persian and Latin UI typeface" width="100%">

# Khayyam (خیام)

**A Persian and Latin typeface for product panels and short web text, with lozenge corners inspired by Omar Khayyam’s tomb.**

[![Version](https://img.shields.io/badge/version-0.313-blue)](FONTLOG.txt)
[![License: OFL 1.1](https://img.shields.io/badge/license-SIL%20OFL%201.1-green)](OFL.txt)
[![Formats](https://img.shields.io/badge/formats-TTF%20%7C%20WOFF2-lightgrey)](#whats-in-the-package)

[فارسی](README.md) · **English** · [العربية](README.ar.md)

</div>

---

Khayyam is tuned mostly for admin panels, dashboards and short Persian UI copy (about 90% interface, 10% long reading). It ships in Regular, Medium and Bold. Letter corners carry a short lozenge facet; dots are soft lozenges; Persian and Arabic-Indic digits are tabular; the Persian zero keeps Dastkhat’s original size.

Khayyam is derived from [Dastkhat](https://github.com/dastyar-io/dastkhat-font), itself a derivative of [Vazirmatn](https://github.com/rastikerdar/vazirmatn). All three are OFL.

## Contents

- [Quick start](#quick-start)
- [Which files?](#which-files)
- [What's in the package](#whats-in-the-package)
- [Installation](#installation)
- [Usage on the web](#usage-on-the-web)
- [Typography tips](#typography-tips)
- [Preview](#preview)
- [Build from source](#build-from-source)
- [License](#license)
- [Contributing](#contributing)
- [Credits](#credits)

## Quick start

Copy the `Webfonts` folder into your project:

```html
<link rel="stylesheet" href="/Webfonts/khayyam.css">
<style>
  body { font-family: var(--font-khayyam); }
</style>
```

For Figma, Photoshop or Illustrator, install the TTF files from `fonts/ttf`. See [Installation](#installation) and [Helps/guide.en.md](Helps/guide.en.md).

## Which files?

| Need | Path |
|---|---|
| Website / web app | `Webfonts/` (WOFF2 + WOFF + `khayyam.css`) |
| Design tools / desktop | `fonts/ttf/` or `fonts/otf/` |
| Specimens | `Demos/` and `proofs/` |

| Weight | CSS | File |
|---|---|---|
| Regular | `400` | `Khayyam-Regular` |
| Medium | `500` | `Khayyam-Medium` |
| Bold | `700` | `Khayyam-Bold` |

## What's in the package

```
khayyam/
├── fonts/ttf/          Desktop TTF weights
├── fonts/otf/          Same weights as OpenType (.otf)
├── Webfonts/           khayyam.css and fonts/*.{woff2,woff}
├── Demos/              Intro page, type tester, glyph map
├── Helps/              Install guides (fa / en / ar)
├── proofs/             Comparison images
├── Logo/               Mark
├── License/            Third-party notices
├── tools/              Build and check scripts
├── OFL.txt             SIL OFL 1.1
├── FONTLOG.txt         Change history
├── README.md           Persian
├── README.en.md        This file
├── README.ar.md        Arabic
└── راهنما.md           Short Persian guide
```

## Installation

### Windows

1. Open `fonts/ttf`.
2. Select all (`Ctrl+A`), right-click, **Install for all users**.
3. Restart your design app.

### macOS

1. Open **Font Book**.
2. Drag the TTF files in.
3. Remove any older Khayyam install if you see a duplicate warning.

### Linux

```bash
mkdir -p ~/.local/share/fonts/Khayyam
cp fonts/ttf/*.ttf ~/.local/share/fonts/Khayyam/
fc-cache -f
```

## Usage on the web

### Plain CSS

```css
body { font-family: var(--font-khayyam); }
h1, h2 { font-weight: 700; }
.nav  { font-weight: 500; }
```

`--font-khayyam` is defined in `Webfonts/khayyam.css`. All faces use `font-display: swap`.

### Next.js

```js
import localFont from 'next/font/local'

export const khayyam = localFont({
  src: [
    { path: './Khayyam-Regular.woff2', weight: '400' },
    { path: './Khayyam-Medium.woff2', weight: '500' },
    { path: './Khayyam-Bold.woff2', weight: '700' },
  ],
  variable: '--font-khayyam',
  display: 'swap',
})
```

### Tailwind CSS

```js
fontFamily: {
  sans: ['var(--font-khayyam)', 'Tahoma', 'sans-serif'],
}
```

### Right-to-left pages

```html
<html lang="fa" dir="rtl">
```

### File formats

| Format | Use |
|---|---|
| **WOFF2** | Web; preferred |
| **WOFF** | Web; older browsers |
| **TTF** | OS install and design tools |
| **OTF** | OS install when the installer expects `.otf` |

Obsolete EOT and SVG fonts are not shipped.

### Performance

```html
<link rel="preload" href="/Webfonts/fonts/Khayyam-Regular.woff2?v=0.313" as="font" type="font/woff2" crossorigin>
```

Keep the `?v=` query in sync with `khayyam.css`. Host the files yourself. Open `Webfonts/webfont-test.html` to verify loading.

## Typography tips

| Role | Suggestion |
|---|---|
| Body | 15–18px, line-height 1.8–2 |
| Headings | weight 700, line-height 1.2–1.3 |
| Panels / tables | 400 or 500; Persian digits are tabular |
| Persian text | Do not use `letter-spacing`; it breaks joining |

Persian needs more line-height than Latin because of dots and teeth. If text feels dense, raise line-height before shrinking the size.

## Preview

| | |
|---|---|
| <img src="Demos/images/khayyam-closeup.png" alt="Letter close-up"> | <img src="Demos/images/khayyam-digits.png" alt="Persian digits"> |
| Close-up | Digits |

More: `Demos/index.html`, `Demos/type-tester.html`, `Demos/glyph-map.html`.

## Build from source

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python tools/fetch_upstream.py   # Dastkhat v1.220
.venv/bin/python tools/build.py            # writes sources/*.ufo, then compiles
.venv/bin/python tools/check.py
```

`sources/build.sh` compiles the UFO masters again without downloading Dastkhat. `sources/config.yaml` is the config the Google Fonts builder reads.

## License

Khayyam is free and open source under the [SIL Open Font License 1.1](OFL.txt).

- ✅ Web, apps, print, logos, client work, commercial products
- ✅ Embed and self-host
- ✅ Modify and redistribute under the same license
- ❌ Do not sell the font files by themselves
- ❌ Do not relicense
- ❌ Do not use reserved upstream names (`Vazirmatn`, `Dastkhat`) on derivatives

Third-party notices: [License/THIRD-PARTY-NOTICES.txt](License/THIRD-PARTY-NOTICES.txt).

## Contributing

Bug reports, glyph fixes and coverage ideas are welcome: [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

- **Khayyam Project**: derivative design, docs and release.
- **Dastyar** ([dastyar.io](https://dastyar.io)): [Dastkhat](https://github.com/dastyar-io/dastkhat-font), the direct base.
- **Saber Rastikerdar**: [Vazirmatn](https://github.com/rastikerdar/vazirmatn).
- Latin glyphs arrive via Vazirmatn from Roboto (Apache 2.0).

Full history: [FONTLOG.txt](FONTLOG.txt).

---

<div align="center">

© 2026 The Khayyam Project Authors · SIL OFL 1.1

</div>
