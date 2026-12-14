<div dir="rtl">

<div align="center">

<img src="Logo/khayyam-logo-icon.svg" alt="شعار خيّام" width="96">

<img src="Demos/images/khayyam-cover.png" alt="خيّام، خط عربي فارسي ولاتيني لواجهات الاستخدام" width="100%">

# خيّام (Khayyam)

**خط عربي (فارسي) ولاتيني لواجهات الاستخدام والنصوص القصيرة على الويب، بزوايا معيّنة مستوحاة من ضريح عمر الخيّام.**

[![Version](https://img.shields.io/badge/version-0.313-blue)](FONTLOG.txt)
[![License: OFL 1.1](https://img.shields.io/badge/license-SIL%20OFL%201.1-green)](OFL.txt)
[![Formats](https://img.shields.io/badge/formats-TTF%20%7C%20WOFF2-lightgrey)](#محتويات-الحزمة)

[فارسی](README.md) · [English](README.en.md) · **العربية**

</div>

---

صُمّم خيّام أساسًا للوحات التحكم ولوحات الإدارة والنصوص القصيرة (نحو ٩٠٪ واجهة و١٠٪ قراءة طويلة). يُنشر بأوزان Regular وMedium وBold. زوايا الحروف تحمل وجهًا معيّنًا قصيرًا، والنقاط معيّنة ناعمة، والأرقام الفارسية والعربية الهندية جدولية العرض، وصفر الفارسية بحجم دستخط الأصلي.

خيّام مشتق من [دستخط](https://github.com/dastyar-io/dastkhat-font) المشتق بدوره من [وزیرمتن](https://github.com/rastikerdar/vazirmatn). الثلاثة مرخّصة بـ OFL.

## المحتويات

- [بداية سريعة](#بداية-سريعة)
- [أي الملفات؟](#أي-الملفات)
- [محتويات الحزمة](#محتويات-الحزمة)
- [التثبيت](#التثبيت)
- [الاستخدام على الويب](#الاستخدام-على-الويب)
- [نصائح طباعية](#نصائح-طباعية)
- [معاينة](#معاينة)
- [البناء من المصدر](#البناء-من-المصدر)
- [الترخيص](#الترخيص)
- [المساهمة](#المساهمة)
- [الشكر](#الشكر)

## بداية سريعة

انسخ مجلد `Webfonts` إلى مشروعك:

```html
<link rel="stylesheet" href="/Webfonts/khayyam.css">
<style>
  body { font-family: var(--font-khayyam); }
</style>
```

لتطبيقات التصميم ثبّت ملفات TTF من `fonts/ttf`. التفاصيل في [التثبيت](#التثبيت) و[Helps/guide.ar.md](Helps/guide.ar.md).

## أي الملفات؟

| الحاجة | المسار |
|---|---|
| موقع أو تطبيق ويب | `Webfonts/` (WOFF2 و WOFF) |
| أدوات التصميم وسطح المكتب | `fonts/ttf/` أو `fonts/otf/` |
| العيّنات | `Demos/` و`proofs/` |

| الوزن | CSS | الملف |
|---|---|---|
| Regular | `400` | `Khayyam-Regular` |
| Medium | `500` | `Khayyam-Medium` |
| Bold | `700` | `Khayyam-Bold` |

## محتويات الحزمة

```
khayyam/
├── fonts/ttf/          أوزان TTF لسطح المكتب
├── fonts/otf/          نفس الأوزان بصيغة OTF
├── Webfonts/           khayyam.css و fonts/*.{woff2,woff}
├── Demos/              صفحة تعريف ومختبر نص وخريطة حروف
├── Helps/              أدلة التثبيت (fa / en / ar)
├── proofs/             صور المقارنة
├── Logo/
├── License/
├── tools/
├── OFL.txt
├── FONTLOG.txt
├── README.md           الفارسية
├── README.en.md        الإنجليزية
├── README.ar.md        هذا الملف
└── راهنما.md
```

## التثبيت

### ويندوز

١. افتح `fonts/ttf`.
٢. حدّد الكل، زر أيمن، **Install for all users**.
٣. أعد تشغيل برنامج التصميم.

### ماك

١. افتح **Font Book**.
٢. اسحب ملفات TTF.
٣. احذف النسخة القديمة إن ظهر تنبيه تكرار.

### لينكس

```bash
mkdir -p ~/.local/share/fonts/Khayyam
cp fonts/ttf/*.ttf ~/.local/share/fonts/Khayyam/
fc-cache -f
```

## الاستخدام على الويب

```css
body { font-family: var(--font-khayyam); }
h1, h2 { font-weight: 700; }
```

المتغير `--font-khayyam` معرّف في `Webfonts/khayyam.css`.

للصفحات من اليمين لليسار:

```html
<html lang="ar" dir="rtl">
```

للأرقام العربية الهندية استخدم المحارف `٠-٩` (U+0660…)، وللأرقام الفارسية `۰-۹` (U+06F0…). كلا المجموعتين جدوليّ في خيّام.

### صيغ الملفات

| الصيغة | الاستخدام |
|---|---|
| **WOFF2** | الويب؛ المفضّلة |
| **WOFF** | الويب؛ المتصفحات الأقدم |
| **TTF** | تثبيت النظام وأدوات التصميم |
| **OTF** | تثبيت النظام عند طلب `.otf` |

لا تُنشر صيغ EOT وSVG القديمة.

## نصائح طباعية

| الدور | اقتراح |
|---|---|
| النص | ١٥–١٨ بكسل، تباعد أسطر ١٫٨–٢ |
| العناوين | وزن ٧٠٠ |
| الجداول | ٤٠٠ أو ٥٠٠ |
| النص المتصل | لا تستخدم `letter-spacing` |

## معاينة

| | |
|---|---|
| <img src="Demos/images/khayyam-closeup.png" alt="تقريب الحروف"> | <img src="Demos/images/khayyam-digits.png" alt="الأرقام"> |

المزيد في `Demos/`.

## البناء من المصدر

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python tools/fetch_upstream.py
.venv/bin/python tools/build.py            # يكتب sources/*.ufo ثم يبني
.venv/bin/python tools/check.py
```

`sources/build.sh` يعيد البناء من ملفات UFO دون تنزيل Dastkhat. `sources/config.yaml` هو إعداد بانٍ Google Fonts.

## الترخيص

خيّام حر ومفتوح المصدر بموجب [SIL Open Font License 1.1](OFL.txt).

- ✅ الويب والتطبيقات والطباعة والشعارات والعمل التجاري
- ✅ التضمين والاستضافة الذاتية
- ✅ التعديل وإعادة النشر بنفس الترخيص
- ❌ لا تَبِع ملفات الخط وحدها
- ❌ لا تغيّر الترخيص
- ❌ لا تستخدم أسماء العائلات المحفوظة (`Vazirmatn`، `Dastkhat`) على المشتقات

إشعارات الطرف الثالث: [License/THIRD-PARTY-NOTICES.txt](License/THIRD-PARTY-NOTICES.txt).

## المساهمة

مرحبًا بالتقارير والإصلاحات: [CONTRIBUTING.md](CONTRIBUTING.md).

## الشكر

- **مشروع خيّام**: التصميم المشتق والوثائق والنشر.
- **دستيار** ([dastyar.io](https://dastyar.io)): [دستخط](https://github.com/dastyar-io/dastkhat-font).
- **صابر راستي‌كردار**: [وزیرمتن](https://github.com/rastikerdar/vazirmatn).
- الحروف اللاتينية عبر وزیرمتن من Roboto (Apache 2.0).

التاريخ الكامل: [FONTLOG.txt](FONTLOG.txt).

---

<div align="center">

© ٢٠٢٦ مؤلفو مشروع خيّام · SIL OFL 1.1

</div>

</div>
