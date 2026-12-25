# لوحة أصوات SR — النسخة العربية (SR-Voiceover-Roulette Arabic Fork)

نسخة عربية غير رسمية ومعدّلة من تطبيق **SR Voiceover Roulette (Android / Shizuku Virtual Mic)**.

## الحقوق والترخيص (Credits & License)
هذا المشروع مبني على كود مفتوح المصدر تحت رخصة **MIT**:
- **المشروع الأصلي (Windows):** 迟昼 (Bilibili: 缪缪缪尔赛思) — [ChiZhou6/SR-Voiceover-Roulette](https://github.com/ChiZhou6/SR-Voiceover-Roulette)
- **نسخة أندرويد (Shizuku Mic):** 于羽悠布德 — [assdazz/SR-Voiceover-Roulette--](https://github.com/assdazz/SR-Voiceover-Roulette--)
- **التعريب وتحسينات الواجهة:** Li Fawaz

> ملاحظة: حقوق **المقاطع الصوتية المدمجة (Demo Sounds)** تعود لأصحابها الأصليين ولا تشملها رخصة MIT.

## التعديلات المستهدفة في هذه النسخة
- تعريب واجهة التطبيق بالكامل ودعم اتجاه اللغة العربية (RTL).
- تحسين حذف المقاطع داخل **مكتبة الأصوات** ليتم بـ **سحبة واحدة لليسار** مع زر حذف واضح ورسالة تأكيد (بدون الحاجة للضغط المطوّل 280ms).
- إبقاء **إعدادات كل مقطع صوتي بشكل مستقل** (`SoundSettingsPanel.java`) سهلة الوصول باللغة العربية (الصوت، الحدة، السرعة).
- إبقاء وضع **دمج المايك الحقيقي مع الساوند بورد** (`常驻+ 混入真麦（实验性）`) مترجماً وواضحاً داخل تبويب المايك الوهمي.
- إضافة بناء تلقائي للـ APK عبر GitHub Actions (`.github/workflows/build.yml`) بدون الحاجة إلى Android Studio.

## طريقة بناء الـ APK تلقائياً
1. افتح تبويب **Actions** في الريبو على GitHub.
2. فعّل Workflows إذا طُلب منك.
3. بعد كل تعديل/Push على فرع `main`، سيتم بناء ملف **`SR-Soundboard-Arabic-debug`** تلقائياً داخل Artifacts للتحميل والتثبيت.
