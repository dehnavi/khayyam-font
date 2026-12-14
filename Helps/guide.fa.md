<div dir="rtl">

# راهنمای نصب و استفاده — خیام

نسخه ۰٫۳۱۳ · [بازگشت به README](../README.md)

## نصب دسکتاپ

| سیستم | کار |
|---|---|
| ویندوز | `fonts/ttf` یا `fonts/otf` → انتخاب همه → Install for all users |
| مک | Font Book ← کشیدن TTF یا OTF |
| لینوکس | کپی TTF/OTF به `~/.local/share/fonts/Khayyam` سپس `fc-cache -f` |

## وب

1. پوشه `Webfonts` را در ریشهٔ استاتیک پروژه بگذارید.
2. CSS را بارگذاری کنید:

```html
<link rel="stylesheet" href="/Webfonts/khayyam.css">
```

3. خانواده را تنظیم کنید: `font-family: var(--font-khayyam);`
4. اختیاری: فقط Regular را preload کنید با همان `?v=` داخل CSS.

## تست

فایل `Webfonts/webfont-test.html` را در مرورگر باز کنید. اگر متن با خیام دیده شد، مسیرها درست‌اند.

## زبان‌ها

- فارسی: [README.md](../README.md) · [راهنما.md](../راهنما.md)
- English: [README.en.md](../README.en.md) · [guide.en.md](guide.en.md)
- العربية: [README.ar.md](../README.ar.md) · [guide.ar.md](guide.ar.md)

</div>
