# Install & use — Khayyam

Version 0.312 · [Back to README](../README.en.md)

## Desktop

| OS | Steps |
|---|---|
| Windows | Open `fonts/ttf` or `fonts/otf`, select all, **Install for all users** |
| macOS | Drag TTF or OTF into **Font Book** |
| Linux | Copy TTF/OTF to `~/.local/share/fonts/Khayyam`, run `fc-cache -f` |

## Web

1. Put the `Webfonts` folder on your static root.
2. Load the stylesheet:

```html
<link rel="stylesheet" href="/Webfonts/khayyam.css">
```

3. Set `font-family: var(--font-khayyam);`
4. Optional: preload Regular with the same `?v=` as in the CSS.

## Test

Open `Webfonts/webfont-test.html` in a browser. If the sample renders in Khayyam, paths are correct.

## Languages

- فارسی: [README.md](../README.md) · [guide.fa.md](guide.fa.md)
- English: [README.en.md](../README.en.md)
- العربية: [README.ar.md](../README.ar.md) · [guide.ar.md](guide.ar.md)
