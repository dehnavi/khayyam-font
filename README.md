# خیام / Khayyam

فونت فارسی و لاتین برای رابط کاربری و متن کوتاه وب. سه وزن Regular، Medium و Bold. مجوز [SIL Open Font License 1.1](OFL.txt).

![نمونهٔ گلیف‌ها](proofs/glyph-specimen-Regular.png)

## نصب وب

```html
<link rel="stylesheet" href="fonts/Khayyam-font-face.css">
```

```css
body {
  font-family: "Khayyam", Tahoma, sans-serif;
}
```

فایل‌های آماده:

| مسیر | کاربرد |
|---|---|
| `fonts/webfonts/*.woff2` | وب |
| `fonts/ttf/*.ttf` | دسکتاپ و طراحی |
| `fonts/Khayyam-font-face.css` | `@font-face` |

## ساخت از منبع

خیام از [دستخط v1.220](https://github.com/dastyar-io/dastkhat-font) ساخته می‌شود که خودش مشتق [وزیرمتن](https://github.com/rastikerdar/vazirmatn) است. هر دو OFL هستند.

```bash
cd khayyam
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python tools/fetch_upstream.py
.venv/bin/python tools/build.py
.venv/bin/python tools/check.py
```

## English

Khayyam is a Persian and Latin UI typeface in Regular, Medium and Bold, released under the SIL Open Font License 1.1. It is derived from Dastkhat (itself from Vazirmatn). Corner facets follow the geometry of Omar Khayyam’s tomb in Neyshabur: short straight ribs, soft overall stroke. Tuned mostly for panels, with open counters and separated dots for occasional long text.

Free for personal and commercial use. You may modify and redistribute under the same license. Do not sell the font files by themselves, and do not use reserved upstream family names (`Vazirmatn`, `Dastkhat`) on derivatives.

## مجوز و نسب

- Copyright 2015 The Vazirmatn Project Authors
- Copyright 2026 The Dastkhat Project Authors
- Copyright 2026 The Khayyam Project Authors

جزئیات تغییرات در [FONTLOG.txt](FONTLOG.txt).
