<div dir="rtl">

<div align="center">

<img src="Logo/khayyam-logo-icon.svg" alt="لوگوی خیام" width="96">

<img src="Demos/images/khayyam-cover.png" alt="خیام، فونت فارسی و لاتین برای رابط کاربری و متن وب" width="100%">

# خیام (Khayyam)

**فونت فارسی و لاتین برای رابط کاربری و متن کوتاه وب، با گوشه‌های لوزی‌شکل الهام‌گرفته از آرامگاه خیام.**

[![Version](https://img.shields.io/badge/version-0.313-blue)](FONTLOG.txt)
[![License: OFL 1.1](https://img.shields.io/badge/license-SIL%20OFL%201.1-green)](OFL.txt)
[![Formats](https://img.shields.io/badge/formats-TTF%20%7C%20WOFF2-lightgrey)](#محتویات-بسته)

**فارسی** · [English](README.en.md) · [العربية](README.ar.md)

</div>

---

خیام برای پنل‌های مدیریتی، داشبورد و متن‌های کوتاه فارسی روی صفحه طراحی شده است (حدود ۹۰٪ رابط کاربری، ۱۰٪ متن بلند). در سه وزن Regular، Medium و Bold منتشر می‌شود. گوشه‌های حروف پخ کوتاه لوزی دارند؛ نقطه‌ها لوزی نرم‌اند؛ اعداد فارسی و عربی جدولی و هم‌عرض‌اند و صفر فارسی هم‌اندازهٔ دستخط مانده است.

خیام بر پایه [دستخط](https://github.com/dastyar-io/dastkhat-font) ساخته شده که خودش مشتق [وزیرمتن](https://github.com/rastikerdar/vazirmatn) است. هر سه با مجوز OFL منتشر می‌شوند.

## فهرست

- [شروع سریع](#شروع-سریع)
- [کدام فایل را انتخاب کنم؟](#کدام-فایل-را-انتخاب-کنم)
- [محتویات بسته](#محتویات-بسته)
- [نصب](#نصب)
- [استفاده در وب](#استفاده-در-وب)
- [نکات تایپوگرافی](#نکات-تایپوگرافی)
- [پیش‌نمایش](#پیش‌نمایش)
- [ساخت از روی سورس](#ساخت-از-روی-سورس)
- [مجوز استفاده](#مجوز-استفاده)
- [مشارکت](#مشارکت)
- [سازندگان](#سازندگان)

## شروع سریع

برای وب، پوشه `Webfonts` را در پروژه کپی کنید:

```html
<link rel="stylesheet" href="/Webfonts/khayyam.css">
<style>
  body { font-family: var(--font-khayyam); }
</style>
```

برای فیگما، فتوشاپ یا ایلاستریتور، فایل‌های TTF پوشه `fonts/ttf` را نصب کنید. جزئیات در [نصب](#نصب) و [راهنما.md](راهنما.md).

## کدام فایل را انتخاب کنم؟

| نیاز شما | مسیر |
|---|---|
| وب‌سایت و اپ وب | `Webfonts/` (WOFF2 + WOFF + `khayyam.css`) |
| نرم‌افزار طراحی و دسکتاپ | `fonts/ttf/` یا `fonts/otf/` |
| پیش‌نمایش و نقشه حروف | `Demos/` و `proofs/` |

| وزن | مقدار CSS | فایل |
|---|---|---|
| Regular | `400` | `Khayyam-Regular` |
| Medium | `500` | `Khayyam-Medium` |
| Bold | `700` | `Khayyam-Bold` |

## محتویات بسته

```
khayyam/
├── fonts/ttf/          سه وزن TTF برای ویندوز، مک، لینوکس و فیگما
├── fonts/otf/          همان وزن‌ها با پسوند OTF (OpenType)
├── Webfonts/           khayyam.css و fonts/*.{woff2,woff}
├── Demos/              صفحه معرفی، تست‌کننده، نقشه حروف
├── Helps/              راهنمای نصب فارسی، انگلیسی و عربی
├── Specimen/           (در انتشارهای بعدی)
├── proofs/             تصاویر مقایسه و نمونه‌نامه
├── Logo/               نشان خیام
├── License/            اطلاعیه اجزای دیگران
├── tools/              اسکریپت‌های ساخت و بررسی
├── OFL.txt             مجوز SIL OFL 1.1
├── FONTLOG.txt         تاریخچه تغییرات
├── README.md           همین فایل (فارسی)
├── README.en.md        انگلیسی
├── README.ar.md        عربی
└── راهنما.md           راهنمای کوتاه فارسی
```

## نصب

### ویندوز

۱. پوشه `fonts/ttf` را باز کنید.
۲. همه فایل‌ها را انتخاب کنید (`Ctrl+A`)، راست‌کلیک و **Install for all users**.
۳. نرم‌افزار طراحی را یک بار ببندید و باز کنید.

### مک

۱. **Font Book** را باز کنید.
۲. فایل‌های TTF را بکشید داخل پنجره.
۳. اگر هشدار تکراری دیدید، نسخه قبلی خیام را حذف کنید.

### لینوکس

```bash
mkdir -p ~/.local/share/fonts/Khayyam
cp fonts/ttf/*.ttf ~/.local/share/fonts/Khayyam/
fc-cache -f
```

## استفاده در وب

### CSS ساده

```css
body { font-family: var(--font-khayyam); }
h1, h2 { font-weight: 700; }
.nav  { font-weight: 500; }
```

متغیر `--font-khayyam` در `Webfonts/khayyam.css` تعریف شده است. همه `@font-face`ها `font-display: swap` دارند.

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
// tailwind.config.js
fontFamily: {
  sans: ['var(--font-khayyam)', 'Tahoma', 'sans-serif'],
}
```

### صفحه‌های راست‌به‌چپ

```html
<html lang="fa" dir="rtl">
```

### فرمت‌های فایل

| فرمت | کاربرد |
|---|---|
| **WOFF2** | وب؛ اولویت اول |
| **WOFF** | وب؛ مرورگرهای قدیمی‌تر |
| **TTF** | نصب سیستم و ابزار طراحی |
| **OTF** | نصب سیستم وقتی نصب‌کننده `.otf` می‌خواهد |

فرمت‌های منسوخ EOT و SVG Font منتشر نمی‌شوند.

### سرعت بارگذاری

- فقط وزنی را پیش‌بارگذاری کنید که بالای صفحه لازم است:

```html
<link rel="preload" href="/Webfonts/fonts/Khayyam-Regular.woff2?v=0.313" as="font" type="font/woff2" crossorigin>
```

آدرس باید با `?v=` داخل `khayyam.css` یکی باشد. فایل‌ها را روی سرور خودتان بگذارید. صفحه `Webfonts/webfont-test.html` را برای اطمینان باز کنید.

## نکات تایپوگرافی

| بخش | پیشنهاد |
|---|---|
| متن بدنه | ۱۵ تا ۱۸ پیکسل، فاصله خطوط ۱٫۸ تا ۲ |
| تیتر | وزن ۷۰۰، فاصله خطوط ۱٫۲ تا ۱٫۳ |
| پنل و جدول | وزن ۴۰۰ یا ۵۰۰؛ اعداد فارسی جدولی‌اند |
| متن فارسی | از `letter-spacing` استفاده نکنید؛ اتصال حروف را می‌شکند |

متن فارسی به‌خاطر نقطه‌ها و دندانه‌ها فاصله خطوط بیشتری از لاتین می‌خواهد. اگر متن فشرده است، اول فاصله خطوط را زیاد کنید.

## پیش‌نمایش

| | |
|---|---|
| <img src="Demos/images/khayyam-closeup.png" alt="نمای نزدیک حروف"> | <img src="Demos/images/khayyam-digits.png" alt="اعداد فارسی"> |
| حروف از نزدیک | اعداد فارسی |

نمونه‌های بیشتر: `Demos/index.html`، `Demos/type-tester.html`، `Demos/glyph-map.html`.

## ساخت از روی سورس

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python tools/fetch_upstream.py   # دستخط v1.220
.venv/bin/python tools/build.py            # sources/*.ufo را می‌نویسد و بعد کامپایل می‌کند
.venv/bin/python tools/check.py
```

`sources/build.sh` همان UFOها را بدون دانلود دست‌خط دوباره می‌سازد. `sources/config.yaml` تنظیم بیلدر Google Fonts است.

## مجوز استفاده

خیام **آزاد و متن‌باز** است و با مجوز [SIL Open Font License 1.1](OFL.txt) منتشر می‌شود.

- ✅ وب، اپ، چاپ، لوگو، کار مشتری و محصول تجاری
- ✅ تعبیه در نرم‌افزار و میزبانی روی سرور خودتان
- ✅ تغییر و انتشار مشتق با همین مجوز
- ❌ فروش خود فایل‌های فونت به‌تنهایی
- ❌ انتشار با مجوز دیگر
- ❌ استفاده از نام‌های محفوظ بالادست (`Vazirmatn`، `Dastkhat`) روی مشتق‌ها

جزئیات اجزای دیگران: [License/THIRD-PARTY-NOTICES.txt](License/THIRD-PARTY-NOTICES.txt).

## مشارکت

گزارش خطا، اصلاح حروف و پیشنهاد پوشش خوش‌آمد است: [CONTRIBUTING.md](CONTRIBUTING.md).

## سازندگان

- **پروژه خیام**: طراحی مشتق، مستندات و انتشار.
- **دستیار** ([dastyar.io](https://dastyar.io)): [دستخط](https://github.com/dastyar-io/dastkhat-font)، پایه مستقیم خیام.
- **صابر راستی‌کردار**: [وزیرمتن](https://github.com/rastikerdar/vazirmatn).
- حروف لاتین از مسیر وزیرمتن از Roboto (Apache 2.0) آمده‌اند.

تاریخچه کامل: [FONTLOG.txt](FONTLOG.txt).

---

<div align="center">

© ۱۴۰۵ پروژه خیام · مجوز SIL OFL 1.1

</div>

</div>
