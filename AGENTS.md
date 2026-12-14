# AGENTS.md

Instructions for AI coding agents. Part 1 is for agents **using** Khayyam in a project. Part 2 is for agents **working on this repository**.

Khayyam (خیام) is a Persian and Latin UI typeface under the [SIL OFL 1.1](OFL.txt). It is derived from [Dastkhat](https://github.com/dastyar-io/dastkhat-font) (itself from [Vazirmatn](https://github.com/rastikerdar/vazirmatn)).

---

## Part 1: Using Khayyam in a project

### Pick the right file

| Situation | Use |
|---|---|
| Website or web app | `Webfonts/khayyam.css` plus `Webfonts/fonts/*.{woff2,woff}` |
| Design tool or desktop | `fonts/ttf/*.ttf` or `fonts/otf/*.otf` |

### Weights

| Weight | Value | Default for |
|---|---|---|
| Regular | 400 | Body and most UI |
| Medium | 500 | Nav, labels, emphasis |
| Bold | 700 | Headings and primary actions |

### Web setup

```html
<link rel="stylesheet" href="/Webfonts/khayyam.css">
<style>
  body { font-family: var(--font-khayyam); }
</style>
<html lang="fa" dir="rtl">
```

Do **not** apply `letter-spacing` to Persian runs; it breaks joining.

### Digits

- Persian digits `۰-۹` (U+06F0–U+06F9) and Arabic-Indic `٠-٩` (U+0660–U+0669) are tabular.
- Latin `0-9` are tabular at their own width.
- Persian zero stays the small hollow circle from Dastkhat.

---

## Part 2: Working on this repository

### Layout

| Path | Role |
|---|---|
| `tools/build.py` | Derive Khayyam from Dastkhat masters, write UFO, compile |
| `sources/` | UFO masters and the Google Fonts builder config |
| `tools/fetch_upstream.py` | Download Dastkhat v1.220 |
| `tools/check.py` | Names, shaping, kinks, digit metrics |
| `fonts/ttf` | Desktop output |
| `Webfonts` | Web output |
| `README.md` / `.en.md` / `.ar.md` | User docs (fa / en / ar) |

### Rules

- Keep changes under OFL; never import commercial outlines.
- After glyph changes: `build.py` then `check.py`.
- Update `FONTLOG.txt` for visible changes.
- Docs: keep Persian, English and Arabic READMEs in sync on behaviour and version.
- Do not commit `.venv/` or `upstream/` (see `.gitignore`).
