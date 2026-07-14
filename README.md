# Taskly Pro — تطبيق موبايل (Capacitor)

## 🚀 عايز APK جاهز تدوس عليه وتثبته على طول؟ (من غير ما تثبت أي حاجة عندك)

المشروع فيه GitHub Actions مظبوط، يعني السيرفر بتاع GitHub هو اللي هيبني الـ APK بدالك مجانًا. الخطوات:

1. اعمل حساب على [github.com](https://github.com) لو معندكش.
2. اعمل Repository جديد (خاص أو عام، مش فارق) — من غير أي ملفات جواه.
3. ارفع محتوى المجلد ده كله فيه، إما بالسحب والإفلات من على الموقع (Upload files)، أو عن طريق:
   ```bash
   cd taskly-app
   git init
   git add .
   git commit -m "Taskly Pro mobile app"
   git branch -M main
   git remote add origin https://github.com/USERNAME/REPO_NAME.git
   git push -u origin main
   ```
4. روح لتاب **Actions** فوق في صفحة الـ Repository — هتلاقي عملية اسمها "Build Taskly APK" شغالة تلقائيًا (بتاخد 3-5 دقايق).
5. لما تخلص (علامة ✔️ خضراء)، ادخلها ونزّل من تحت **Artifacts** ملف اسمه `taskly-pro-apk`.
6. فك الضغط عنه، هتلاقي جواه `app-debug.apk` — ده الملف اللي تدوس عليه على موبايلك وتثبته على طول (لازم تفعّل "السماح بالتثبيت من مصادر غير معروفة" أول مرة).

بعد كده أي تعديل تعمله وترفعه (`git push`) هيبني APK جديد تلقائيًا كل مرة.

---

## طريقة بديلة: تبنيه بنفسك على جهازك (Android Studio)

المشروع اتظبط بالكامل كـ Capacitor project، وجاهز يتحول APK حقيقي.

## المميزات اللي اتضافت (native.js)
- ✅ **اهتزاز حقيقي (Haptics)** عند إكمال/حذف مهمة وفتح المودالات.
- ✅ **إشعارات محلية حقيقية** — بتتجدول تلقائيًا لكل مهمة ليها تاريخ تسليم (الساعة 9 الصبح)، وبتتلغي لو المهمة اتعملها Done أو اتحذفت.
- ✅ **زر الرجوع بتاع الأندرويد** بيتحكم صح: يقفل المودال المفتوح → يقفل لوحة التنبيهات → يقفل القائمة الجانبية → يقفل التطبيق.
- ✅ **Splash Screen وأيقونة مخصصين** بنفس هوية Taskly (بنفسجي/كحلي) — اتولدت لكل أحجام الشاشات (mdpi → xxxhdpi).
- ✅ **Offline كامل 100%** — الخطوط (Cairo, Space Grotesk, Inter) بقت داخل التطبيق نفسه بدل ما تتحمل من Google Fonts، فالتطبيق شغال بره النت تمامًا زي ما هو جوه.
- كل كود التطبيق الأصلي (index.html, script.js, style.css) **متلمسش خالص** — الإضافات كلها في ملف منفصل `native.js` بيتفعّل بس لو التطبيق شغال native (مش هيأثر لو حد فتح نفس الملفات كموقع عادي في المتصفح).

## هيا تبنيه إزاي عندك (5 دقائق)

### المتطلبات
1. **Node.js** (18+) — https://nodejs.org
2. **Android Studio** — https://developer.android.com/studio (فيه الـ Android SDK جواه تلقائي)

### الخطوات
```bash
# 1. فك الضغط عن المشروع وادخل المجلد
cd taskly-app

# 2. ثبّت المكتبات
npm install

# 3. افتح مشروع الأندرويد في Android Studio
npx cap open android
```

في Android Studio:
- سيبه يعمل Gradle Sync أول مرة (ياخد شوية وقت أول مرة بس).
- من فوق: **Run ▶** لتجربة التطبيق على محاكي أو موبايل حقيقي متوصل بالـ USB.
- لعمل APK جاهز للتوزيع: **Build → Build Bundle(s) / APK(s) → Build APK(s)**.
- الملف هيطلع في: `android/app/build/outputs/apk/debug/app-debug.apk`

### لو عدّلت أي حاجة في index.html / script.js / style.css بعدين
لازم تعمل sync تاني عشان التعديلات تتنقل لمشروع الأندرويد:
```bash
npx cap sync android
```

## لو عايز تغيّر اسم التطبيق أو الـ Package ID
غيّرهم في `capacitor.config.json`، وبعدين شغّل `npx cap sync android`.

## ملاحظة عن الإشعارات على أندرويد 13+
أول مرة تفتح فيها التطبيق هيطلب صلاحية الإشعارات تلقائيًا (الكود بيعمل ده لوحده أول ما تضيف مهمة بتاريخ تسليم).
