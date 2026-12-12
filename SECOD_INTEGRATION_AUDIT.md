# تقرير التدقيق والتحليل المعماري لمنصة SECOD (Project Audit)

**التاريخ:** 2026-12-11  
**المهمة:** تحليل بنية منصة SECOD وتجهيز دمج مقرر **أمن وتطوير الويب (Web Security and Development)**

---

## 1. البنية الحالية للمشروع (Project Structure)

```text
SECOD-Platform/
├── index.html                           # الصفحة الرئيسية للمنصة (تعرض 6 مقررات حالياً)
├── courses.html                         # دليل المقررات الشامل مع البحث والتصفية والفرز
├── about.html                           # صفحة عن المنصة
├── favicon.ico
├── assets/
│   ├── brand/                           # الشعار الرسمي وأيقونات Favicon
│   ├── css/
│   │   ├── main.css                     # الملف المجمّع الرئيسي (@import لجميع ملفات الأنماط)
│   │   ├── variables.css                # رموز التصميم (Design Tokens: الألوان، الخطوط، الأحجام)
│   │   ├── reset.css
│   │   ├── layout.css
│   │   ├── components.css
│   │   ├── lecture-header.css           # أنماط الترويسة التفاعلية للمحاضرات
│   │   ├── lecture-widgets.css
│   │   ├── lecture-design-system.css
│   │   └── responsive.css
│   └── js/
│       ├── main.js                      # إدارة المظهر (Theme)، شريط التقدم، Scroll Spy
│       ├── components.js                # حزمة المكونات المشتركة (التذييل الموحد + كشف المسار الفرعي)
│       ├── course-portal.js             # محرك البحث والتصفية والفرز في دليل المقررات وبوابات المقررات
│       ├── lecture-header.js            # تحكم ترويسة المحاضرة (الحفظ، المشاركة، التكبير، القراءة، ملء الشاشة)
│       └── quiz.js                      # محرك الاختبارات التفاعلية
├── components/
│   ├── header.js                        # منطق الهيدر المشترك
│   └── footer.js                        # منطق الفوتر المشترك
├── Cloud-Computing/                     # مقرر الحوسبة السحابية (index.html + Lecture-01..04.html)
├── Digital-Forensics/                   # مقرر التحقيق الجنائي الرقمي (index.html + Lecture-01.html)
├── IT-Project-Management/               # مقرر إدارة مشاريع IT (index.html + Lecture-01..02.html)
├── Security-Software-Design/            # مقرر تصميم البرمجيات الآمنة (index.html + Lecture-01..04.html)
├── Software-Development-Fundamentals/   # مقرر أساسيات تطوير البرمجيات (index.html + Lecture-01..05.html)
├── Systems-Analysis-and-Design/         # مقرر تحليل وتصميم النظم (index.html + Lecture-01..04.html)
└── Web Security and Development/        # المجلد المكتشف للمقرر الجديد (يحتاج إعادة تسمية إلى Web-Security-and-Development)
    ├── Lecture-01.html
    ├── Lecture-02.html
    ├── Lecture-03.html
    └── Lecture-04.html
```

---

## 2. المقررات التي تمت مراجعتها (Reviewed Courses)

تم فحص مقررين مرجعيين بالكامل:
1. **`Cloud-Computing/`** (مقرر مشترك: الأمن السيبراني وتقنية المعلومات):
   - `Cloud-Computing/index.html`: بوابة المقرر، تحتوي على شريط التنقل الموحد `nav.site-navbar`، وقسم `header.course-hero-header` مع مسار التصفح `breadcrumbs-trail`، وإحصائيات المقرر `stats-summary-grid`، وأهداف ومفردات المقرر `overview-grid`، وقسم المحاضرات `course-lectures-section` مع شريط البحث `lectureSearch` وأزرار التصفية `filterLectures` وبطاقات `.lecture-card`.
   - `Cloud-Computing/Lecture-01.html`: صفحة محاضرة معيارية تعتمد `../assets/css/main.css` و`../assets/js/main.js` و`../components/footer.js` و`../assets/js/components.js` و`../assets/js/lecture-header.js`.
2. **`Security-Software-Design/`** (مقرر تخصصي: الأمن السيبراني):
   - `Security-Software-Design/index.html`: نفس البنية القياسية لبوابة المقرر مع تخصيص سمة `data-course="security-software-design"`.

---

## 3. الأنماط التصميمية المستخرجة (Design Standards)

- **لوحة الألوان الرسمية (`assets/css/variables.css`):**
  - Primary Navy: `#001C32`
  - Accent Cyan: `#00F6E4`
  - Deep Navy: `#071A2B`
  - Surface Dark: `#10283B`
  - Tech Blue: `#2563EB`
  - Success Green: `#16A34A` / Warning Amber: `#F59E0B` / Error Red: `#DC2626`
  - Light Background: `#F5F8FA` / Border: `#DCE5EC` / Secondary Text: `#64748B`
- **الخطوط (Typography):**
  - العربية: `IBM Plex Sans Arabic` مع بديل `Cairo`.
  - الإنجليزية والأرقام: `Inter`.
  - الأكواد البرمجية: `JetBrains Mono`.
- **الاتجاه والتجاوب:**
  - `<html lang="ar" dir="rtl">` مع دعم `dir="ltr"` للأكواد والمصطلحات الإنجليزية.
  - دعم الوضعين النهاري والليلي عبر `data-theme="light"` / `data-theme="dark"` على عنصر `<html>` والمحفوظ في `localStorage` تحت المفتاح `theme`.
  - تصميم متجاوب من `320px` إلى `1920px`.

---

## 4. آلية التنقل والربط (Navigation & Routing)

1. **من الصفحة الرئيسية (`index.html`):** بطاقات `.clean-course-card` داخل `.clean-courses-grid` تشير إلى `[Course-Folder]/index.html`.
2. **من دليل المقررات (`courses.html`):** بطاقات `.course-card` داخل `#coursesGrid` تحمل سمات `data-course-id` و`data-dept` (`shared cyber it`) و`data-lectures` لتعمل مع فلاتر `course-portal.js` والفرز والبحث، مع تحديث أعداد المقررات في أزرار التصفية (`all`, `shared`, `cyber`, `it`) والعداد الافتراضي.
3. **من صفحة المقرر (`[Course-Folder]/index.html`):**
   - `nav.site-navbar` + `#mobileDrawer`: روابط نسبية `../index.html`، `../courses.html`، `../about.html`.
   - `header.course-hero-header`: مسار تنقل `Breadcrumbs` + أزرار الوصول السريع للمحاضرات.
   - `.lectures-list`: بطاقات `.lecture-card` تشير إلى `Lecture-01.html` .. `Lecture-04.html`.
   - `#site-footer`: يُولَّد تلقائياً عبر `../components/footer.js` و`../assets/js/components.js`.
4. **داخل صفحات المحاضرات (`Lecture-01..04.html`):**
   - `.secod-platform-nav`: شعار SECOD يربط إلى `../index.html`، ورابط المقرر يربط إلى `index.html`.
   - `.secod-lecture-nav-strip`: شريط التنقل الداخلي بين المحاضرات (المحاضرة السابقة، فهرس المقرر `index.html`، المحاضرة التالية)، مع تعطيل "السابقة" في `Lecture-01` وتعطيل "التالية" في `Lecture-04`.
   - `#site-footer`: استبدال التذييلات الثابتة المتباينة بنقطة الربط الموحدة `<div id="site-footer"></div>` مع سكربتات المنصة (`../assets/js/main.js`, `../components/footer.js`, `../assets/js/components.js`) لضمان التطابق الكامل مع تذييل SECOD الرسمي.

---

## 5. المخاطر والتعارضات المكتشفة (Risks & Conflicts)

1. **تسمية المجلد الحالي:** المجلد موجود باسم `Web Security and Development` (بمسافات)، بينما نمط المنصة القياسي هو الشرطات (`-`) لتوافق الروابط النظيفة على Vercel (`Web-Security-and-Development`). يجب إعادة تسمية المجلد إلى `Web-Security-and-Development`.
2. **التعرف على المجلد الفرعي في سكربتات المنصة المشتركة:**
   - تحتوي الملفات `components/header.js`، `components/footer.js`، و`assets/js/components.js` على تعبير نمطي (Regex) يحصر المجلدات الفرعية للمقررات الستة القديمة فقط! عدم إضافة `Web-Security-and-Development` إليها سيتسبب في كسر روابط الشعار والعودة للرئيسية في الفوتر وتفعيل رابط المقررات في الهيدر.
3. **تباين تصميم المحاضرات الأربع الحالية:**
   - المحاضرات الأربع الحالية في المجلد كانت مبنية كصفحات مستقلة (Standalone) بأنماط `<style>` مضمنة ومختلفة فيما بينها:
     - `Lecture-01.html`: ترويسة `href="#overview"` و`body.dark-mode` بدلاً من `data-theme="dark"` وتذييل نصي خاص.
     - `Lecture-02.html`: ترويسة `href="../index.html"` لكن شريط التنقل الداخلي يشير إلى `#quiz` بدلاً من `Lecture-01.html` و`Lecture-03.html`، وتذييل خاص.
     - `Lecture-03.html`: ترويسة `href="#"` وروابط تنقل معطلة في `.secod-lecture-nav-strip`، وتذييل `footer.footer` خاص.
     - `Lecture-04.html`: ترويسة `href="#top"` و`body[data-theme="dark"]` بدلاً من `html[data-theme="dark"]`، وتذييل خاص.
   - **الحل المعماري:** الحفاظ التام على المحتوى التعليمي والرسوم التوضيحية والأكواد والسكربتات التفاعلية الخاصة بكل محاضرة (Simulators / Quizzes / Flashcards / Code Copy)، مع:
     1. توحيد روابط الهيدر العلوي (`../index.html` للشعار، `index.html` لاسم المقرر، وأيقونة Favicons + الشعار الرسمي `../assets/brand/logo/secod-logo-dark.png`).
     2. توحيد شريط التنقل بين المحاضرات (`.secod-lecture-nav-strip`) ليربط فعلياً بين `Lecture-01.html` ← `Lecture-02.html` ← `Lecture-03.html` ← `Lecture-04.html` و`index.html`.
     3. توحيد التذييل (`#site-footer`) عبر تضمين `<div id="site-footer"></div>` وتحميل `../components/footer.js` و`../assets/js/components.js` و`../assets/css/components.css` (أو أنماط الفوتر الموحد) مع مزامنة تبديل المظهر `data-theme` على `<html>` في المحاضرات الأربع بحيث يعمل زر `themeToggleBtn` بسلاسة دون كسر التنسيقات التعليمية لكل محاضرة.
4. **اسم المدرس:** ورد في المحاضرات الأربع بصيغة `أ. سبأ زمام` (بينما ورد في طلب المهمة `أ. سأ زمام` بسقوط حرف الباء سهواً). سيتم اعتماد الاسم الصحيح المتطابق مع المحاضرات `أ. سبأ زمام` مع توثيق ذلك.

---

## 6. خطة الملفات المعدلة والمنشأة

### ملفات سيتم تعديلها:
- `components/header.js` (إضافة `web-security-and-development` إلى Regex المجلدات الفرعية)
- `components/footer.js` (إضافة `Web-Security-and-Development` إلى Regex المجلدات الفرعية)
- `assets/js/components.js` (إضافة `Web-Security-and-Development` إلى Regex المجلدات الفرعية)
- `index.html` (إضافة بطاقة المقرر السابع في `.clean-courses-grid`)
- `courses.html` (إضافة بطاقة المقرر السابع في `#coursesGrid` وتحديث أعداد الفلاتر: جميع المقررات 7، المشتركة 5، الأمن السيبراني 6، تكنولوجيا المعلومات 6)
- `Web-Security-and-Development/Lecture-01.html` (توحيد الهيدر، شريط التنقل بين المحاضرات، الفوتر الموحد، مزامنة الثيم، وFavicon)
- `Web-Security-and-Development/Lecture-02.html` (نفس التوحيد)
- `Web-Security-and-Development/Lecture-03.html` (نفس التوحيد)
- `Web-Security-and-Development/Lecture-04.html` (نفس التوحيد)

### ملفات سيتم إنشاؤها:
- `Web-Security-and-Development/index.html` (بوابة المقرر المتكاملة وفق معايير SECOD)
- `SECOD_INTEGRATION_AUDIT.md` (هذا التقرير)
- `SECOD_WEB_SECURITY_INTEGRATION_REPORT.md` (تقرير التنفيذ والاختبار النهائي)
