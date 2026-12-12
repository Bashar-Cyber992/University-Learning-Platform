# تقرير تنفيذ دمج مقرر أمن وتطوير الويب (Web Security and Development) في منصة SECOD

**التاريخ:** 2026-12-11  
**المقرر:** أمن وتطوير الويب (`Web Security and Development`)  
**مدرس المقرر:** أ. سبأ زمام  
**النطاق:** مقرر مشترك بين قسمي **الأمن السيبراني (Cybersecurity)** و**تكنولوجيا المعلومات (Information Technology)**

---

## 1. ملخص التنفيذ

تم إجراء تدقيق معماري شامل لمنصة **SECOD** (وثّق في `SECOD_INTEGRATION_AUDIT.md`)، ثم نُفّذ دمج مقرر **أمن وتطوير الويب (Web Security and Development)** بصورة متكاملة مع بنية المنصة وهويتها البصرية ونظامها البرمجي دون التأثير على المقررات الستة القائمة:
- إعادة تسمية مجلد المقرر المكتشف من `Web Security and Development` إلى `Web-Security-and-Development` ليتوافق مع نمط تسمية المجلدات في المنصة ومعايير الروابط النظيفة على Vercel.
- إنشاء بوابة المقرر `Web-Security-and-Development/index.html` مطابقة تماماً لقالب بوابات المقررات في SECOD.
- دمج المقرر في الصفحة الرئيسية `index.html` وفي دليل المقررات `courses.html` مع تحديث الإحصائيات وأزرار التصفية (`الكل: 7`، `المشتركة: 5`، `الأمن السيبراني: 6`، `تكنولوجيا المعلومات: 6`).
- تحديث سكربتات المنصة المشتركة (`components/header.js`, `components/footer.js`, `assets/js/components.js`) للتعرف على المجلد الجديد `Web-Security-and-Development`.
- توحيد الهيدر العلوي، ومسارات التنقل، وشريط التنقل بين المحاضرات، والفوتر الموحد (`#site-footer`)، وأيقونات `Favicon` في المحاضرات الأربع (`Lecture-01.html` – `Lecture-04.html`) مع الحفاظ الكامل على محتواها التعليمي وعناصرها التفاعلية.

---

## 2. الملفات الجديدة

| اسم الملف | مساره | وظيفته |
|---|---|---|
| `index.html` | `Web-Security-and-Development/index.html` | البوابة الرئيسية لمقرر أمن وتطوير الويب (Hero، معلومات المقرر، الإحصائيات، الأهداف والمفردات، شريط البحث والتصفية، بطاقات المحاضرات الأربع الفعلية، التذييل الموحد) |
| `SECOD_INTEGRATION_AUDIT.md` | `SECOD_INTEGRATION_AUDIT.md` | تقرير التحليل والتدقيق المعماري للمنصة قبل الدمج |
| `SECOD_WEB_SECURITY_INTEGRATION_REPORT.md` | `SECOD_WEB_SECURITY_INTEGRATION_REPORT.md` | التقرير النهائي لتنفيذ الدمج ونتائج التحقق والاختبار |

---

## 3. الملفات المعدلة

| اسم الملف | التعديل المنفذ | سبب التعديل |
|---|---|---|
| `index.html` | إضافة بطاقة المقرر السابع (`websec`) في `.clean-courses-grid` وتحديث الإحصائيات (7 مقررات، 23 محاضرة، 5 مقررات مشتركة) | إظهار المقرر الجديد في الصفحة الرئيسية بشكل متطابق مع بقية المقررات |
| `courses.html` | إضافة بطاقة المقرر في `#coursesGrid` بوسوم `data-dept="shared cyber it"` و`data-lectures="4"`، وتحديث أعداد أزرار التصفية والعداد | إظهار المقرر في دليل المقررات وتفعيل التصفية والفرز والبحث عليه |
| `components/header.js` | إضافة `web-security-and-development` إلى Regex المجلدات الفرعية | تفعيل تمييز رابط «المقررات الدراسية» عند تصفح صفحات المقرر |
| `components/footer.js` | إضافة `Web-Security-and-Development` إلى Regex المجلدات الفرعية | ضمان توليد مسارات نسبية صحيحة (`../`) للصور والروابط في الفوتر الموحد |
| `assets/js/components.js` | إضافة `Web-Security-and-Development` إلى Regex المجلدات الفرعية | اتساق كشف المجلد الفرعي في حزمة المكونات المشتركة |
| `Web-Security-and-Development/Lecture-01.html` | إضافة Favicons، تحديث `data-course`، توحيد روابط الهيدر، ربط شريط التنقل مع `index.html` و`Lecture-02.html`، وتفعيل `#site-footer` | توحيد الهوية والتنقل والعودة للمقرر والمنصة دون كسر المحتوى التعليمي |
| `Web-Security-and-Development/Lecture-02.html` | إضافة Favicons، تحديث `data-course`، توحيد روابط الهيدر، ربط شريط التنقل مع `Lecture-01.html` و`index.html` و`Lecture-03.html`، وتفعيل `#site-footer` | توحيد الهوية والتنقل والربط التسلسلي مع المحاضرات |
| `Web-Security-and-Development/Lecture-03.html` | إضافة Favicons، تحديث `data-course`، توحيد روابط الهيدر، ربط شريط التنقل مع `Lecture-02.html` و`index.html` و`Lecture-04.html`، وتفعيل `#site-footer` | توحيد الهوية والتنقل والربط التسلسلي مع المحاضرات |
| `Web-Security-and-Development/Lecture-04.html` | إضافة Favicons، تحديث `data-course`، توحيد روابط الهيدر، ربط شريط التنقل مع `Lecture-03.html` و`index.html`، وتفعيل `#site-footer` | توحيد الهوية والتنقل والربط التسلسلي مع المحاضرة الثالثة |

---

## 4. المحاضرات المكتشفة والمدمجة

1. **المحاضرة الأولى:** `Web-Security-and-Development/Lecture-01.html` — *مدخل إلى PHP وأساسياتها* (`PHP Introduction, Syntax, Variables & Operators`)
2. **المحاضرة الثانية:** `Web-Security-and-Development/Lecture-02.html` — *التحكم في سير البرنامج* (`Program Flow Control & Iteration in PHP`)
3. **المحاضرة الثالثة:** `Web-Security-and-Development/Lecture-03.html` — *المصفوفات والدوال والتعامل مع النماذج في PHP* (`PHP Arrays, Functions & Form Handling`)
4. **المحاضرة الرابعة:** `Web-Security-and-Development/Lecture-04.html` — *التحقق من بيانات النماذج وإدارة حالة المستخدم* (`Form Validation, Regular Expressions, Cookies, Sessions & Redirects`)

---

## 5. آلية الروابط والتنقل (Routing & Navigation)

- **الصفحة الرئيسية (`index.html`) ← بوابة المقرر:** عبر `Web-Security-and-Development/index.html`.
- **دليل المقررات (`courses.html`) ← بوابة المقرر:** عبر `Web-Security-and-Development/index.html`، مع دعم التصفية تحت «جميع المقررات»، «المقررات المشتركة»، «الأمن السيبراني وشبكات»، و«تكنولوجيا المعلومات».
- **بوابة المقرر (`Web-Security-and-Development/index.html`) ← المحاضرات والمنصة:**
  - العودة للرئيسية (`../index.html`) ودليل المقررات (`../courses.html`) من شريط التنقل ومسار التصفح (`Breadcrumbs`).
  - الوصول السريع وبطاقات المحاضرات تشير إلى `Lecture-01.html` .. `Lecture-04.html`.
- **صفحات المحاضرات (`Lecture-01..04.html`):**
  - **شريط المنصة العلوي:** شعار `SECOD` يربط إلى `../index.html`، ورابط `المقررات` إلى `../courses.html`، واسم المقرر `أمن وتطوير الويب` إلى `index.html`.
  - **شريط التنقل بين المحاضرات (`.secod-lecture-nav-strip`):**
    - `Lecture-01.html`: السابقة (معطلة) | فهرس المقرر (`index.html`) | التالية (`Lecture-02.html`)
    - `Lecture-02.html`: السابقة (`Lecture-01.html`) | فهرس المقرر (`index.html`) | التالية (`Lecture-03.html`)
    - `Lecture-03.html`: السابقة (`Lecture-02.html`) | فهرس المقرر (`index.html`) | التالية (`Lecture-04.html`)
    - `Lecture-04.html`: السابقة (`Lecture-03.html`) | فهرس المقرر (`index.html`) | التالية (معطلة)

---

## 6. نتائج الاختبارات (QA & Testing Results)

| الاختبار | الأداة / الطريقة | النتيجة | التفاصيل |
|---|---|---|---|
| فحص الروابط والأصول النسبية | سكربت Python آلي على 7 ملفات | **ناجح** | جميع روابط التنقل، الأيقونات، الشعار، CSS، وJS تشير إلى ملفات موجودة فعلياً بدون مسارات محلية مطلقة (باستثناء 5 روابط `.php` تعليمية تجريبية داخل مثال في `Lecture-03.html`). |
| فحص الصياغة البرمجية لملفات JS المعدلة | `node --check` | **ناجح** | `components/header.js`، `components/footer.js`، و`assets/js/components.js` خالية من الأخطاء النحوية. |
| محاكاة الاستضافة الثابتة (Vercel) | خادم HTTP محلي + `urllib` | **ناجح** | جميع المسارات (16 مساراً: الصفحات الرئيسية، بوابة المقرر، المحاضرات الأربع، CSS/JS، والشعار/Favicon) استجابت بحالة `200 OK`. |
| فحص المتصفح المرئي الآلي (Headless Browser) | Playwright | **غير متاح في البيئة** | مكتبة `playwright` غير مثبتة في بيئة التشغيل الحالية؛ تم التحقق البديل عبر الفحص الآلي للروابط وخادم HTTP المحلي. |

---

## 7. المشكلات المتبقية

- توجد 5 روابط تعليمية توضيحية بصيغة `.php` (`home.php`, `services.php`, `about.php`, `contact.php`, `dynamicLinks.php`) داخل قسم أمثلة الروابط والنماذج في `Lecture-03.html`؛ وهي جزء مقصود من المادة العلمية لشرح تمرير المعاملات عبر `GET` وليست روابط تنقل للمنصة.
- لم يتم تشغيل اختبار متصفح مرئي (Playwright/Chromium) بسبب عدم توفر `playwright` في بيئة التنفيذ، لذا يُنصح بمعاينة سريعة في المتصفح بعد النشر على Vercel للتأكد بصرياً من التجاوب في الوضعين الليلي والنهاري.

---

## 8. توصيات مستقبلية

1. **توحيد مصدر بيانات المقررات (Single Source of Truth):** مستقبلاً، يمكن نقل بيانات المقررات إلى ملف JSON مركزي (مثل `assets/data/courses.json`) لتوليد بطاقات `index.html` و`courses.html` وأعداد الفلاتر ديناميكياً دون تعديل يدوي في ملفين.
2. **توحيد أوراق الأنماط للمحاضرات المستقبلية:** عند إضافة محاضرات جديدة، يُنصح ببنائها مباشرةً فوق `../assets/css/main.css` و`../assets/js/lecture-header.js` بدلاً من أنماط `<style>` المضمنة لتقليل حجم الصفحات وتسهيل الصيانة.
3. **إزالة الاعتماد على Regex ثابت للمجلدات:** تحديث `components/header.js` و`components/footer.js` للاعتماد كلياً على `data-course` أو عمق المسار النسبي تلقائياً دون الحاجة لإضافة اسم كل مجلد مقرر جديد يدوياً.
