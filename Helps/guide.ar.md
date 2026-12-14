<div dir="rtl">

# دليل التثبيت والاستخدام — خيّام

الإصدار ٠٫٣١٣ · [العودة إلى README](../README.ar.md)

## سطح المكتب

| النظام | الخطوات |
|---|---|
| ويندوز | `fonts/ttf` أو `fonts/otf` ← تحديد الكل ← Install for all users |
| ماك | اسحب TTF أو OTF إلى Font Book |
| لينكس | انسخ TTF/OTF إلى `~/.local/share/fonts/Khayyam` ثم `fc-cache -f` |

## الويب

1. ضع مجلد `Webfonts` في جذر الملفات الثابتة.
2. حمّل النمط:

```html
<link rel="stylesheet" href="/Webfonts/khayyam.css">
```

3. اضبط `font-family: var(--font-khayyam);`
4. اختياري: حمّل مسبقًا وزن Regular بنفس `?v=` الموجود في CSS.

## اختبار

افتح `Webfonts/webfont-test.html` في المتصفح.

## اللغات

- فارسی: [README.md](../README.md) · [guide.fa.md](guide.fa.md)
- English: [README.en.md](../README.en.md) · [guide.en.md](guide.en.md)
- العربية: [README.ar.md](../README.ar.md)

</div>
