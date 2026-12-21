# BADSHAH GFX — Rebuild source

این شاخه اکنون شامل یک پروژهٔ Android/Gradle قابل‌ساخت از نو است؛ این سورس، بازیابی سورس اصلی APK نیست.

## مشخصات پروژه
- شناسهٔ برنامه: `app.badshah.gfx`
- Java 17، Android Gradle Plugin 8.7.3، Gradle 8.9
- حداقل Android: API 23؛ کامپایل و هدف: API 35
- صفحهٔ اصلی و صفحهٔ Settings
- کلیدهای Crosshair و Magic تنظیمات محلی رابط کاربری هستند و وضعیتشان ذخیره می‌شود.
- پنجره یا درخواست Subscribe در این بازسازی وجود ندارد.
- هیچ دست‌کاری حافظهٔ بازی، فایل‌های بازی، اصابت گلوله یا ضدتقلب انجام نمی‌شود.

## دارایی‌های حفظ‌شده
Workflow پیش از کامپایل تلاش می‌کند فایل‌های `MS_YT` و `MS_YT2` را از
`BADSHAH_Stage4_Data_Assets_FIXED.zip` بازیابی کند. اگر هر دو فایل پیدا نشوند،
مرحلهٔ build متوقف می‌شود تا APK ناقص تحویل نشود.

## ساخت
Workflow با نام `BADSHAH Android Build` از JDK 17 و Gradle 8.9 استفاده می‌کند
و دستور `:app:assembleDebug` را اجرا می‌کند. خروجی debug برای نصب و آزمایش است
و با کلید موقت debug محیط GitHub امضا می‌شود.

## امضای انتشار
هیچ کلید خصوصی یا رمز keystore در مخزن قرار نمی‌گیرد. امضای release را در مرحلهٔ
نهایی و با GitHub Actions Secrets یا محیط امن محلی انجام می‌دهیم.

## محدودیت مهم
این پروژه یک پوستهٔ جایگزین تمیز و قابل‌کامپایل است، نه سورس بازیابی‌شدهٔ نسخهٔ
اصلی. کد DEX کامپایل‌شدهٔ APK به‌تنهایی به سورس اصلی Kotlin/Java قابل‌کامپایل
تبدیل نمی‌شود. قابلیت‌های دیگر باید جداگانه بازنویسی و آزمایش شوند.

## Rebuild original APK from archived components

The `tools/rebuild_original_apk.py` pipeline reconstructs an installable package from the preserved original binary manifest, resource table, three DEX files, extracted UI resources/font, and the untouched `MS_YT` / `MS_YT2` payloads. The workflow publishes this separately as `badshah-original-reconstructed`. This is a binary reassembly of the preserved compiled application, not a recovered Kotlin/Java source tree.
