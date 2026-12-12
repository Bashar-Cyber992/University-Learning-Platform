#!/usr/bin/env python3
"""
=============================================================================
SECOD PLATFORM - INTERACTIVE LECTURE HEADER GENERATOR & TRANSFORMER
Transforms all 13 lecture pages with the advanced SECOD Interactive Header
Brand: SECOD — Understand. Learn. Apply.
Author: SECOD Design & Engineering Team (Bashar Zblh)
=============================================================================
"""

import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

COURSES_CONFIG = {
    "Cloud-Computing": {
        "key": "cloud-computing",
        "nameAr": "الحوسبة السحابية",
        "nameEn": "CLOUD COMPUTING",
        "icon": "☁️",
        "portal": "index.html",
        "statusPill": "CLOUD INFRA // NODES: 12 ACTIVE",
        "svgType": "cloud"
    },
    "Digital-Forensics": {
        "key": "digital-forensics",
        "nameAr": "التحقيق الجنائي الرقمي",
        "nameEn": "DIGITAL FORENSICS",
        "icon": "🔎",
        "portal": "index.html",
        "statusPill": "EVIDENCE ACQUISITION // HASH: SHA-256",
        "svgType": "forensics"
    },
    "IT-Project-Management": {
        "key": "it-project-management",
        "nameAr": "إدارة مشاريع IT",
        "nameEn": "IT PROJECT MANAGEMENT",
        "icon": "📊",
        "portal": "index.html",
        "statusPill": "WORKFLOW MATRIX // SPRINT VELOCITY 94%",
        "svgType": "pm"
    },
    "Security-Software-Design": {
        "key": "security-software-design",
        "nameAr": "تصميم البرمجيات الآمنة",
        "nameEn": "SECURITY SOFTWARE DESIGN",
        "icon": "🛡️",
        "portal": "index.html",
        "statusPill": "DEFENSE IN DEPTH // ZERO TRUST ACTIVE",
        "svgType": "security"
    },
    "Software-Development-Fundamentals": {
        "key": "software-development-fundamentals",
        "nameAr": "أساسيات تطوير البرمجيات",
        "nameEn": "SOFTWARE DEVELOPMENT FUNDAMENTALS",
        "icon": "💻",
        "portal": "index.html",
        "statusPill": "CODE REPOSITORY // BUILD: PASSING",
        "svgType": "code"
    },
    "Systems-Analysis-and-Design": {
        "key": "systems-analysis-and-design",
        "nameAr": "تحليل وتصميم النظم",
        "nameEn": "SYSTEMS ANALYSIS AND DESIGN",
        "icon": "📐",
        "portal": "index.html",
        "statusPill": "SYSTEM ARCHITECTURE // DFD LEVEL-0",
        "svgType": "systems"
    }
}

LECTURES_DATA = {
    "Cloud-Computing/Lecture-01.html": {
        "num": "01",
        "titleAr": "المحاضرة الأولى: مفاهيم وتأسيس الحوسبة السحابية",
        "titleEn": "Cloud Computing Concepts, NIST & Microsoft Definitions, and Core Characteristics",
        "desc": "التعريفات المعيارية (NIST & Microsoft)، تحليل صيغة Cloud + Computing، تطبيقات السحابة في المؤسسات، الفوائد والعيوب، والخصائص الجوهرية ونموذج الدفع حسب الاستخدام (Pay-Per-Use).",
        "professor": "أ.د. عبده ناصر شويه (Prof. Abdo Nasser Shewia)",
        "departments": "الأمن السيبراني وشبكات • تقنية المعلومات",
        "source": "السلايدات الرسمية (37 شريحة) + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "القاعدة الذهبية للسحابة",
            "summary": "السحابة ليست مجرد كمبيوتر شخص آخر، بل نموذج خدمي يوفّر موارد مرنة حسب الطلب دون إدارة البنية التحتية الفيزيائية.",
            "full": "«السحابة ليست مجرد كمبيوتر شخص آخر، بل نموذج خدمي يوفّر موارد مرنة حسب الطلب دون إدارة البنية التحتية الفيزيائية. التحول من السيرفرات المادية (On-Premises) إلى السحابة ينقل نفقات تكنولوجيا المعلومات من تكاليف رأسمالية ضخمة (CapEx) إلى تكاليف تشغيلية مرنة (OpEx) تعتمد كلياً على نموذج الدفع حسب الاستهلاك الفعلي (Pay-Per-Use).»"
        },
        "prev": None,
        "next": {"href": "Lecture-02.html", "label": "المحاضرة التالية (02) ←"}
    },
    "Cloud-Computing/Lecture-02.html": {
        "num": "02",
        "titleAr": "المحاضرة الثانية: نماذج الخدمات ونماذج النشر وتحديات السحابة",
        "titleEn": "Cloud Service Models (IaaS, PaaS, SaaS), Deployment Models & Cloud Challenges",
        "desc": "دراسة تفصيلية لنماذج الخدمات السحابية (IaaS, PaaS, SaaS) ونماذج النشر (Public, Private, Hybrid, Community) والتحديات والمخاطر الأمنية والتشغيلية في السحابة.",
        "professor": "أ.د. عبده ناصر شويه (Prof. Abdo Nasser Shewia)",
        "departments": "الأمن السيبراني وشبكات • تكنولوجيا المعلومات",
        "source": "السلايدات الرسمية + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "قاعدة هرم الخدمات والمسؤولية الأمنية",
            "summary": "كلما صعدت في هرم الخدمات السحابية زادت راحة المستخدم وقل تحكمه، وكلما نزلت زاد تحكمه ومسؤوليته الأمنية!",
            "full": "«كلما صعدت في هرم الخدمات السحابية زادت راحة المستخدم وقل تحكمه (مثل SaaS حيث يتولى المزود كل شيء)، وكلما نزلت في الهرم (مثل IaaS) زاد تحكم المستخدم في العتاد الافتراضي ونظام التشغيل وزادت تبعاً لذلك مسؤوليته الأمنية وإدارته المباشرة للأنظمة.»"
        },
        "prev": {"href": "Lecture-01.html", "label": "→ المحاضرة السابقة (01)"},
        "next": {"href": "Lecture-03.html", "label": "المحاضرة التالية (03) ←"}
    },
    "Cloud-Computing/Lecture-03.html": {
        "num": "03",
        "titleAr": "المحاضرة الثالثة: البنية التقنية للحوسبة السحابية والمحاكاة الافتراضية",
        "titleEn": "Cloud Computing Architecture, Data Centers & Virtualization Technology",
        "desc": "معمارية مراكز البيانات السحابية، المحاكاة الافتراضية (Virtualization)، دور الـ Hypervisor، وتقسيم الموارد الفيزيائية بكفاءة وأمان.",
        "professor": "أ.د. عبده ناصر شويه (Prof. Abdo Nasser Shewia)",
        "departments": "الأمن السيبراني والشبكات • تكنولوجيا المعلومات (IT)",
        "source": "السلايدات الرسمية + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "معجزة المحاكاة الافتراضية",
            "summary": "المحاكاة الافتراضية (Virtualization) هي المحرك البرمجي المعجز الذي حوّل الخوادم الفيزيائية الصامتة إلى سحابة حية ومرنة!",
            "full": "«المحاكاة الافتراضية (Virtualization) هي المحرك البرمجي المعجز الذي حوّل الخوادم الفيزيائية الصامتة إلى سحابة حية ومرنة؛ تقسم الموارد وتوزعها في ثوانٍ، وتمنح آلاف المستخدمين تجربة حاسوبية مستقلة وآمنة تماماً على خادم مادي واحد دون تداخل أو هدر للموارد.»"
        },
        "prev": {"href": "Lecture-02.html", "label": "→ المحاضرة السابقة (02)"},
        "next": None
    },
    "Digital-Forensics/Lecture-01.html": {
        "num": "01",
        "titleAr": "المحاضرة الأولى: مقدمة علم الأدلة الجنائية الرقمية",
        "titleEn": "Introduction to Digital Forensics, Chain of Custody & Evidence Science",
        "desc": "التأسيس الأكاديمي والعملي لعلم الأدلة الجنائية الرقمية (Digital Forensics)، سلسلة الحفظ (Chain of Custody)، استخلاص البيانات المتقلبة، النسخ الجنائي الدقيق (Bitstream Copy)، خوارزميات التجزئة المشفرة (Hashing)، وتجنب الأخطاء القاتلة في مسرح الجريمة.",
        "professor": "د. ضياء الحق القدمي (Dr. Dheya Al-Haq Al-Qadami) • إشراف أ. أفنان الشرفي",
        "departments": "الأمن السيبراني وشبكات • تقنية المعلومات",
        "source": "السلايدات الرسمية (31 شريحة) + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "قدسية الدليل الرقمي وسلسلة الحفظ",
            "summary": "الدليل الرقمي حساس كبصمة الإصبع.. أي لمسة خاطئة تدمره للأبد. العمل دائماً على نسخة، وسلسلة الحفظ غير قابلة للتفاوض!",
            "full": "«الدليل الرقمي حساس كبصمة الإصبع.. أي لمسة خاطئة تدمره للأبد. العمل دائماً على نسخة مطابقة تماماً (Bitstream Copy)، واستخدام أدوات معتمدة تقنياً، وتوثيق سلسلة الحفظ (Chain of Custody) بدقة مطلقة لضمان قبوله أمام المحاكم والجهات القضائية.»"
        },
        "prev": None,
        "next": None
    },
    "IT-Project-Management/Lecture-01.html": {
        "num": "01",
        "titleAr": "المحاضرة الأولى: مدخل إلى إدارة مشاريع تقنيات المعلومات",
        "titleEn": "Introduction to Information Technology Project Management (ITPM)",
        "desc": "مفهوم المشروع التقني وخصائصه، أسباب فشل ونجاح مشاريع IT، المثلث الحديدي (Iron Triangle: النطاق، الوقت، التكلفة)، والمهارات القيادية والتقنية لمدير المشروع الناجح.",
        "professor": "أ.د. عبده ناصر شويه (Prof. Abdo Nasser Shewia)",
        "departments": "تكنولوجيا المعلومات • الأمن السيبراني والشبكات",
        "source": "السلايدات الرسمية + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "الحقيقة الجوهرية في نجاح المشاريع التقنية",
            "summary": "التكنولوجيا وحدها لا تصنع النجاح؛ بل التخطيط والتنظيم والقيادة والرقابة هي التي تحول الملايين إلى قيمة حقيقية!",
            "full": "«التكنولوجيا وحدها لا تصنع النجاح؛ بل التخطيط والتنظيم والقيادة والرقابة هي التي تحول الملايين إلى قيمة حقيقية، والفشل في إدارة الوقت والنطاق هو المقبرة الأولى للمشاريع التقنية. مدير المشروع المحترف يقود الفريق ويدير التوقعات وليس مجرد الجداول الزمنية.»"
        },
        "prev": None,
        "next": {"href": "Lecture-02.html", "label": "المحاضرة التالية (02) ←"}
    },
    "IT-Project-Management/Lecture-02.html": {
        "num": "02",
        "titleAr": "المحاضرة الثانية: دورة حياة مشروع تكنولوجيا المعلومات ومراحله الأساسية",
        "titleEn": "IT Project Life Cycle & Project Management Phases (SDLC vs PMLC)",
        "desc": "المراحل الخمس لإدارة المشاريع (Initiation, Planning, Execution, Monitoring & Controlling, Closing)، والتكامل المنهجي بين دورة حياة إدارة المشروع (PMLC) ودورة حياة تطوير البرمجيات (SDLC).",
        "professor": "أ.د. عبده ناصر شويه (Prof. Abdo Nasser Shewia)",
        "departments": "تكنولوجيا المعلومات • الأمن السيبراني والشبكات",
        "source": "السلايدات الرسمية + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "رحلة المشروع التقني المتكامل",
            "summary": "المشروع التقني الناجح لا ينتهي عند كتابة الأكواد؛ بل هو رحلة تبدأ من وثيقة التأسيس وتتوج بالإغلاق المنهجي والدروس المستفادة.",
            "full": "«المشروع التقني الناجح لا ينتهي عند كتابة الأكواد؛ بل هو رحلة تبدأ من وثيقة التأسيس (Project Charter) وتمر بالتخطيط الصارم وتتوج بالإغلاق المنهجي والدروس المستفادة. التوثيق والمتابعة الدورية هما صمام الأمان لضمان تسليم مخرجات تحقق الجدوى الاقتصادية والتقنية.»"
        },
        "prev": {"href": "Lecture-01.html", "label": "→ المحاضرة السابقة (01)"},
        "next": None
    },
    "Security-Software-Design/Lecture-01.html": {
        "num": "01",
        "titleAr": "المحاضرة الأولى: أمن البرمجيات وخصائص البرمجيات الآمنة",
        "titleEn": "Software Security Fundamentals & Characteristics of Secure Software",
        "desc": "بناء برمجيات آمنة لحماية البيانات والأنظمة، المفاهيم التأسيسية لأمن البرمجيات، مثلث الحماية (CIA Triad)، والفرق الجوهري بين البرمجيات الموثوقة (Reliable) والبرمجيات الآمنة (Secure).",
        "professor": "د. عبدالرزاق الأهدل & أ. وليد الشراعي",
        "departments": "الأمن السيبراني والشبكات",
        "source": "المصادر الأكاديمية المعتمدة + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "الأمن ضرورة بنائية وليس ميزة إضافية",
            "summary": "ليس كل برنامج يعمل بصورة صحيحة برنامجاً آمناً — الأمن ليس خياراً بل ضرورة لبناء مستقبل رقمي آمن!",
            "full": "«ليس كل برنامج يعمل بصورة صحيحة برنامجاً آمناً — فالأمان ليس ميزة إضافية نضعها في نهاية المشروع؛ الأمان يبدأ من أول سطر برمجي وأول فكرة تصميمية معمارية. البرمجيات الآمنة تصمد أمام الهجمات وتستمر في أداء وظائفها الحيوية حتى في ظل بيئة معادية.»"
        },
        "prev": None,
        "next": {"href": "Lecture-02.html", "label": "المحاضرة التالية (02) ←"}
    },
    "Security-Software-Design/Lecture-02.html": {
        "num": "02",
        "titleAr": "المحاضرة الثانية: مبادئ وإرشادات المعمارية الأمنية",
        "titleEn": "Security Architecture: Principles, Guidelines & Defense-in-Depth",
        "desc": "دراسة المبادئ المعمارية الـ 12 للأمان البرمجي: أقل الامتيازات (Least Privilege)، الدفاع في العمق (Defense in Depth)، الفصل بين المهام، وتأمين نقاط الاتصال والحدود.",
        "professor": "د. عبدالرزاق الأهدل & أ. وليد الشراعي",
        "departments": "الأمن السيبراني والشبكات",
        "source": "المصادر الأكاديمية المعتمدة + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "المعمارية الأمنية متعددة الطبقات",
            "summary": "المعمارية الأمنية الجيدة تضمن عدم تحول خطأ برمجي واحد إلى اختراق شامل للنظام!",
            "full": "«المعمارية الأمنية الجيدة تعني أن نصمم النظام بحيث يحصل كل مستخدم ومكون برمجي على ما يحتاجه فقط (Least Privilege)، وتكون كل الاتصالات والعمليات محمية وموثقة، وتوجد طبقات دفاعية متعددة (Defense-in-Depth) تمنع تحول خطأ واحد إلى اختراق شامل لكامل المنظومة.»"
        },
        "prev": {"href": "Lecture-01.html", "label": "→ المحاضرة السابقة (01)"},
        "next": {"href": "Lecture-03.html", "label": "المحاضرة التالية (03) ←"}
    },
    "Security-Software-Design/Lecture-03.html": {
        "num": "03",
        "titleAr": "المحاضرة الثالثة: الأمن خلال دورة التطوير ودورة حياة الثغرات",
        "titleEn": "Security in the SDLC & Vulnerability Life Cycle",
        "desc": "دمج الأمن في كافة مراحل دورة حياة تطوير البرمجيات (SSDLC)، تحليل الثغرات الأمنية ومراحل اكتشافها ومعالجتها ونمذجة التهديدات (Threat Modeling).",
        "professor": "د. عبدالرزاق الأهدل & أ. وليد الشراعي",
        "departments": "الأمن السيبراني والشبكات",
        "source": "المصادر الأكاديمية المعتمدة + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "قاعدة الإزاحة الأمنية لليسار (Shift Left)",
            "summary": "كلما اكتشفنا المشكلة الأمنية مبكراً في دورة التطوير، كان إصلاحها أسهل وأقل تكلفة — والوقاية دائماً أفضل من العلاج.",
            "full": "«كلما اكتشفنا المشكلة الأمنية مبكراً في دورة التطوير (Shift-Left Security)، كان إصلاحها أسهل وأقل تكلفة بعشرات المرات مقارنة باكتشافها في مرحلة الإنتاج أو بعد استغلالها من قبل المهاجمين — والوقاية الهندسية دائماً أفضل وأرخص من العلاج الطارئ.»"
        },
        "prev": {"href": "Lecture-02.html", "label": "→ المحاضرة السابقة (02)"},
        "next": None
    },
    "Software-Development-Fundamentals/Lecture-01.html": {
        "num": "01",
        "titleAr": "المحاضرة الأولى: بيئة التطوير الاحترافية وأدوات المطور",
        "titleEn": "Professional Development Environment, Git & Developer Tooling",
        "desc": "مقدمة في تطوير البرمجيات وإعداد بيئة التطوير المتكاملة (IDE)، منظومة التحكم بالإصدارات Git، وأدوات المطور الأساسية لإدارة وصيانة المشاريع البرمجية الحديثة.",
        "professor": "د. عبدالرزاق الأهدل & أ. وليد الشراعي",
        "departments": "الأمن السيبراني والشبكات • تكنولوجيا المعلومات",
        "source": "المصادر الأكاديمية المعتمدة + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "بيئة المطور أساس جودة المنتج",
            "summary": "الأدوات المناسبة تصنع مطوراً محترفاً ومشاريع ناجحة — بيئة التطوير هي أساس نجاح المشروع البرمجي.",
            "full": "«الأدوات المناسبة والمهيأة بدقة تصنع مطوراً محترفاً ومشاريع هندسية ناجحة. استيعاب أدوات التحكم بالإصدار (Git)، وبيئات العمل الافتراضية، ومحررات الأكواد الحديثة يختصر مئات ساعات العمل ويمنع فقدان البيانات ويضمن اتساق الشيفرة البرمجية.»"
        },
        "prev": None,
        "next": {"href": "Lecture-02.html", "label": "المحاضرة التالية (02) ←"}
    },
    "Software-Development-Fundamentals/Lecture-02.html": {
        "num": "02",
        "titleAr": "المحاضرة الثانية: الشيفرة النظيفة وإعادة الهيكلة",
        "titleEn": "Clean Code, Refactoring Principles & Human-Readable Code",
        "desc": "كتابة شيفرة مقروءة ومعيارية وتحسين بنيتها دون إفساد سلوكها (Clean Code & Refactoring)، قواعد تسمية الدوال والمتغيرات، وتبسيط البنى الشرطية لتسهيل الصيانة.",
        "professor": "د. عبدالرزاق الأهدل & أ. وليد الشراعي",
        "departments": "الأمن السيبراني والشبكات • تكنولوجيا المعلومات",
        "source": "المصادر الأكاديمية المعتمدة + إعداد م. بشار زبله",
        "keyConcept": {
            "title": "البرمجة للبشر أولاً",
            "summary": "أي مطور يستطيع كتابة شيفرة يفهمها الحاسوب، لكن المطور المحترف يكتب شيفرة يفهمها البشر!",
            "full": "«أي مطور مبتدئ يستطيع كتابة شيفرة يفهمها الحاسوب وينفذها، لكن المطور المحترف والمهندس الحقيقي يكتب شيفرة نظيفة، معيارية، وسهلة الفهم والصيانة للبشر الذين سيعملون على تطويرها لاحقاً!»"
        },
        "prev": {"href": "Lecture-01.html", "label": "→ المحاضرة السابقة (01)"},
        "next": None
    },
    "Systems-Analysis-and-Design/Lecture-01.html": {
        "num": "01",
        "titleAr": "المحاضرة الأولى: أساسيات ونظم المعلومات",
        "titleEn": "Fundamentals of Systems & Computer-Based Information Systems",
        "desc": "مدخل تأسيسي شامل لمفهوم النظام، عناصره وحدوده وبيئته، النموذج العام للأنظمة، النظم الفرعية، تصنيفات النظم، ومكونات وغايات نظم المعلومات المحوسبة.",
        "professor": "أ. أفنان الشرفي",
        "departments": "تكنولوجيا المعلومات • الأمن السيبراني والشبكات",
        "source": "المصادر الأكاديمية المعتمدة + إعداد م. بشار زبله",
        "keyConcept": None,
        "prev": None,
        "next": {"href": "Lecture-02.html", "label": "المحاضرة التالية (02) ←"}
    },
    "Systems-Analysis-and-Design/Lecture-02.html": {
        "num": "02",
        "titleAr": "المحاضرة الثانية: محلل النظام وتطوير نظم المعلومات",
        "titleEn": "The Systems Analyst & Information Systems Development (SDLC)",
        "desc": "دراسة شاملة لعملية تحليل النظم، الأدوار التخصصية لمحلل النظم، منهجيات التحليل (التصاعدي والتنازلي)، والمراحل الأربع لدورة حياة تطوير النظام (SDLC).",
        "professor": "أ. أفنان الشرفي",
        "departments": "تكنولوجيا المعلومات • الأمن السيبراني والشبكات",
        "source": "المصادر الأكاديمية المعتمدة + إعداد م. بشار زبله",
        "keyConcept": None,
        "prev": {"href": "Lecture-01.html", "label": "→ المحاضرة السابقة (01)"},
        "next": None
    }
}

def generate_svg(svg_type):
    if svg_type == "cloud":
        return """<svg class="secod-cyber-svg" viewBox="0 0 460 340" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="cloudGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00F6E4" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#00F6E4" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="cloudCyanGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00F6E4"/>
      <stop offset="100%" stop-color="#2563EB"/>
    </linearGradient>
  </defs>
  <g opacity="0.15">
    <path d="M40 0V340M120 0V340M200 0V340M280 0V340M360 0V340M420 0V340" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
    <path d="M0 60H460M0 130H460M0 200H460M0 270H460" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
  </g>
  <circle cx="230" cy="155" r="110" fill="url(#cloudGlow)"/>
  <path d="M60 270H160L200 230H260L300 270H400" stroke="#00F6E4" stroke-width="1.5" stroke-opacity="0.4" fill="none"/>
  <path class="secod-trace-pulse" d="M60 270H160L200 230H260L300 270H400" stroke="#00F6E4" stroke-width="2" fill="none"/>
  <path d="M230 45V105M140 100L190 135M320 100L270 135" stroke="rgba(255,255,255,0.2)" stroke-width="1.5" stroke-dasharray="3 3"/>
  <path d="M175 180H285C305 180 320 166 320 148C320 132 308 119 292 117C290 95 272 78 250 78C236 78 224 85 217 96C212 93 206 91 200 91C183 91 170 104 168 120C152 123 140 137 140 154C140 169 155 180 175 180Z" stroke="url(#cloudCyanGrad)" stroke-width="2.5" fill="rgba(16, 40, 59, 0.6)"/>
  <rect x="185" y="125" width="90" height="14" rx="3" fill="#001C32" stroke="#00F6E4" stroke-width="1"/>
  <circle cx="195" cy="132" r="2.5" fill="#00F6E4"/>
  <circle cx="205" cy="132" r="2.5" fill="#2563EB"/>
  <line x1="220" y1="132" x2="265" y2="132" stroke="rgba(255,255,255,0.4)" stroke-width="1.5"/>
  <rect x="185" y="146" width="90" height="14" rx="3" fill="#001C32" stroke="#00F6E4" stroke-width="1"/>
  <circle cx="195" cy="153" r="2.5" fill="#00F6E4"/>
  <circle cx="205" cy="153" r="2.5" fill="#16A34A"/>
  <line x1="220" y1="153" x2="265" y2="153" stroke="rgba(255,255,255,0.4)" stroke-width="1.5"/>
  <g class="secod-node-glow">
    <circle cx="85" cy="95" r="7" fill="#001C32" stroke="#00F6E4" stroke-width="2"/>
    <circle cx="85" cy="95" r="3" fill="#00F6E4"/>
    <circle cx="375" cy="95" r="7" fill="#001C32" stroke="#00F6E4" stroke-width="2"/>
    <circle cx="375" cy="95" r="3" fill="#00F6E4"/>
    <circle cx="110" cy="225" r="6" fill="#001C32" stroke="#2563EB" stroke-width="1.5"/>
    <circle cx="110" cy="225" r="2.5" fill="#00F6E4"/>
    <circle cx="350" cy="225" r="6" fill="#001C32" stroke="#2563EB" stroke-width="1.5"/>
    <circle cx="350" cy="225" r="2.5" fill="#00F6E4"/>
  </g>
  <path d="M85 102L150 145M375 102L310 145" stroke="#00F6E4" stroke-width="1.5" stroke-dasharray="4 4" opacity="0.6"/>
  <rect x="155" y="240" width="150" height="22" rx="4" fill="rgba(7,26,43,0.85)" stroke="rgba(0,246,228,0.4)" stroke-width="1.5"/>
  <text x="230" y="255" text-anchor="middle" fill="#00F6E4" font-family="'Inter', monospace" font-size="9" font-weight="700" letter-spacing="1.5">HYPERVISOR CLUSTER 01</text>
</svg>"""

    elif svg_type == "forensics":
        return """<svg class="secod-cyber-svg" viewBox="0 0 460 340" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="forensicsGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00F6E4" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#00F6E4" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <g opacity="0.12">
    <path d="M40 0V340M120 0V340M200 0V340M280 0V340M360 0V340M420 0V340" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
    <path d="M0 60H460M0 130H460M0 200H460M0 270H460" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
  </g>
  <circle cx="230" cy="160" r="105" fill="url(#forensicsGlow)"/>
  <circle cx="230" cy="160" r="90" stroke="rgba(0, 246, 228, 0.25)" stroke-width="1.5" stroke-dasharray="6 6"/>
  <circle cx="230" cy="160" r="65" stroke="#00F6E4" stroke-width="2" stroke-opacity="0.6"/>
  <circle cx="230" cy="160" r="35" stroke="#2563EB" stroke-width="1.5"/>
  <line x1="230" y1="40" x2="230" y2="280" stroke="#00F6E4" stroke-width="1.2" stroke-dasharray="8 6" opacity="0.6"/>
  <line x1="110" y1="160" x2="350" y2="160" stroke="#00F6E4" stroke-width="1.2" stroke-dasharray="8 6" opacity="0.6"/>
  <g class="secod-radar-sweep">
    <line x1="230" y1="160" x2="315" y2="85" stroke="#00F6E4" stroke-width="2"/>
    <polygon points="230,160 315,85 330,115" fill="rgba(0, 246, 228, 0.12)"/>
  </g>
  <g font-family="'Inter', monospace" font-size="8" fill="rgba(0, 246, 228, 0.5)">
    <text x="65" y="90">0x7F 0x45 0x4C 0x46</text>
    <text x="65" y="105">SHA256: 9f86d081...</text>
    <text x="315" y="90">EVIDENCE_IMG.E01</text>
    <text x="315" y="105">BITSTREAM: VERIFIED</text>
  </g>
  <rect x="195" y="142" width="70" height="36" rx="6" fill="#001C32" stroke="#00F6E4" stroke-width="1.5"/>
  <text x="230" y="157" text-anchor="middle" fill="#FFFFFF" font-family="'Inter', monospace" font-size="9" font-weight="800">SHA-256</text>
  <text x="230" y="170" text-anchor="middle" fill="#00F6E4" font-family="'Inter', monospace" font-size="8">EVIDENCE OK</text>
  <circle cx="140" cy="220" r="6" fill="#001C32" stroke="#00F6E4" stroke-width="1.5" class="secod-node-glow"/>
  <circle cx="320" cy="220" r="6" fill="#001C32" stroke="#00F6E4" stroke-width="1.5" class="secod-node-glow"/>
  <path class="secod-trace-pulse" d="M140 220H200L230 250H290L320 220" stroke="#00F6E4" stroke-width="1.5" fill="none"/>
</svg>"""

    elif svg_type == "pm":
        return """<svg class="secod-cyber-svg" viewBox="0 0 460 340" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="pmGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00F6E4" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="#00F6E4" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <g opacity="0.12">
    <path d="M40 0V340M120 0V340M200 0V340M280 0V340M360 0V340M420 0V340" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
    <path d="M0 60H460M0 130H460M0 200H460M0 270H460" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
  </g>
  <circle cx="230" cy="160" r="110" fill="url(#pmGlow)"/>
  <path d="M65 170L145 105L245 105L325 170L395 170" stroke="#2563EB" stroke-width="2" fill="none"/>
  <path d="M65 170L145 235L245 235L325 170" stroke="rgba(255,255,255,0.25)" stroke-width="1.5" stroke-dasharray="4 4" fill="none"/>
  <path class="secod-trace-pulse" d="M65 170L145 105L245 105L325 170L395 170" stroke="#00F6E4" stroke-width="2.5" fill="none"/>
  <g class="secod-node-glow">
    <circle cx="65" cy="170" r="10" fill="#001C32" stroke="#00F6E4" stroke-width="2"/>
    <circle cx="65" cy="170" r="4" fill="#00F6E4"/>
    <polygon points="145,95 155,105 145,115 135,105" fill="#001C32" stroke="#00F6E4" stroke-width="2"/>
    <polygon points="245,95 255,105 245,115 235,105" fill="#001C32" stroke="#00F6E4" stroke-width="2"/>
    <polygon points="145,225 155,235 145,245 135,235" fill="#001C32" stroke="#2563EB" stroke-width="1.5"/>
    <polygon points="245,225 255,235 245,245 235,235" fill="#001C32" stroke="#2563EB" stroke-width="1.5"/>
    <circle cx="395" cy="170" r="12" fill="#001C32" stroke="#00F6E4" stroke-width="2.5"/>
    <circle cx="395" cy="170" r="5" fill="#16A34A"/>
  </g>
  <rect x="170" y="145" width="120" height="12" rx="3" fill="rgba(0, 246, 228, 0.15)" stroke="#00F6E4" stroke-width="1"/>
  <rect x="190" y="165" width="90" height="12" rx="3" fill="rgba(37, 99, 235, 0.25)" stroke="#2563EB" stroke-width="1"/>
  <text x="65" y="198" text-anchor="middle" fill="#CBD5E1" font-family="'Inter', sans-serif" font-size="8" font-weight="600">CHARTER</text>
  <text x="145" y="85" text-anchor="middle" fill="#00F6E4" font-family="'Inter', sans-serif" font-size="8" font-weight="700">PLAN</text>
  <text x="245" y="85" text-anchor="middle" fill="#00F6E4" font-family="'Inter', sans-serif" font-size="8" font-weight="700">EXECUTE</text>
  <text x="395" y="198" text-anchor="middle" fill="#4ade80" font-family="'Inter', sans-serif" font-size="8" font-weight="700">DELIVER</text>
</svg>"""

    elif svg_type == "security":
        return """<svg class="secod-cyber-svg" viewBox="0 0 460 340" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="secGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00F6E4" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#00F6E4" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="shieldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00F6E4"/>
      <stop offset="50%" stop-color="#2563EB"/>
      <stop offset="100%" stop-color="#001C32"/>
    </linearGradient>
  </defs>
  <g opacity="0.12">
    <path d="M40 0V340M120 0V340M200 0V340M280 0V340M360 0V340M420 0V340" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
    <path d="M0 60H460M0 130H460M0 200H460M0 270H460" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
  </g>
  <circle cx="230" cy="160" r="115" fill="url(#secGlow)"/>
  <circle cx="230" cy="160" r="120" stroke="rgba(0, 246, 228, 0.2)" stroke-width="1" stroke-dasharray="8 6"/>
  <circle cx="230" cy="160" r="95" stroke="rgba(37, 99, 235, 0.35)" stroke-width="1.5" stroke-dasharray="12 4"/>
  <g class="secod-radar-sweep">
    <line x1="230" y1="160" x2="140" y2="70" stroke="#00F6E4" stroke-width="2"/>
    <polygon points="230,160 140,70 120,95" fill="rgba(0, 246, 228, 0.14)"/>
  </g>
  <path d="M230 75L295 105V170C295 215 265 248 230 262C195 248 165 215 165 170V105L230 75Z" fill="url(#shieldGrad)" fill-opacity="0.35" stroke="#00F6E4" stroke-width="2.5"/>
  <rect x="214" y="150" width="32" height="26" rx="4" fill="#001C32" stroke="#00F6E4" stroke-width="1.5"/>
  <path d="M220 150V141C220 137.5 224.5 134 230 134C235.5 134 240 137.5 240 141V150" stroke="#00F6E4" stroke-width="2" fill="none"/>
  <circle cx="230" cy="160" r="3" fill="#00F6E4"/>
  <line x1="230" y1="163" x2="230" y2="169" stroke="#00F6E4" stroke-width="2"/>
  <g class="secod-node-glow">
    <circle cx="105" cy="120" r="6" fill="#001C32" stroke="#00F6E4" stroke-width="1.5"/>
    <circle cx="355" cy="120" r="6" fill="#001C32" stroke="#00F6E4" stroke-width="1.5"/>
    <circle cx="105" cy="205" r="6" fill="#001C32" stroke="#00F6E4" stroke-width="1.5"/>
    <circle cx="355" cy="205" r="6" fill="#001C32" stroke="#00F6E4" stroke-width="1.5"/>
  </g>
  <path class="secod-trace-pulse" d="M105 120H170L195 145" stroke="#00F6E4" stroke-width="1.5" fill="none"/>
  <path class="secod-trace-pulse-reverse" d="M355 120H290L265 145" stroke="#00F6E4" stroke-width="1.5" fill="none"/>
</svg>"""

    elif svg_type == "code":
        return """<svg class="secod-cyber-svg" viewBox="0 0 460 340" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="codeGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00F6E4" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="#00F6E4" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <g opacity="0.12">
    <path d="M40 0V340M120 0V340M200 0V340M280 0V340M360 0V340M420 0V340" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
    <path d="M0 60H460M0 130H460M0 200H460M0 270H460" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
  </g>
  <circle cx="230" cy="160" r="110" fill="url(#codeGlow)"/>
  <rect x="80" y="65" width="300" height="195" rx="10" fill="rgba(7, 26, 43, 0.9)" stroke="#00F6E4" stroke-width="1.5"/>
  <path d="M80 75C80 69.5 84.5 65 90 65H370C375.5 65 380 69.5 380 75V95H80V75Z" fill="#001C32"/>
  <circle cx="98" cy="80" r="4" fill="#DC2626"/>
  <circle cx="112" cy="80" r="4" fill="#F59E0B"/>
  <circle cx="126" cy="80" r="4" fill="#16A34A"/>
  <text x="230" y="83" text-anchor="middle" fill="#94A3B8" font-family="'Inter', monospace" font-size="8.5" font-weight="600">secod-engine.ts — Clean Architecture</text>
  <g font-family="'JetBrains Mono', 'Inter', monospace" font-size="9.5">
    <text x="100" y="118" fill="#00F6E4" font-weight="700">class</text>
    <text x="140" y="118" fill="#FFFFFF" font-weight="700">SecureModule</text>
    <text x="235" y="118" fill="#00F6E4">{</text>
    <text x="120" y="140" fill="#94A3B8">// Clean Code &amp; SOLID Principles</text>
    <text x="120" y="162" fill="#2563EB" font-weight="700">readonly</text>
    <text x="180" y="162" fill="#E2E8F0">architecture = </text>
    <text x="275" y="162" fill="#4ade80">"MODULAR"</text>
    <text x="350" y="162" fill="#E2E8F0">;</text>
    <text x="120" y="184" fill="#00F6E4" font-weight="700">execute</text>
    <text x="175" y="184" fill="#E2E8F0">(): </text>
    <text x="195" y="184" fill="#2563EB">Promise</text>
    <text x="245" y="184" fill="#E2E8F0">&lt;void&gt; {</text>
    <text x="140" y="206" fill="#00F6E4">return</text>
    <text x="185" y="206" fill="#E2E8F0">buildHumanReadableCode();</text>
    <text x="120" y="228" fill="#00F6E4">}</text>
    <text x="100" y="246" fill="#00F6E4">}</text>
  </g>
  <path class="secod-trace-pulse" d="M60 285H180L210 310H300L330 285H400" stroke="#00F6E4" stroke-width="2" fill="none"/>
  <circle cx="180" cy="285" r="5" fill="#001C32" stroke="#00F6E4" stroke-width="2"/>
  <circle cx="210" cy="310" r="5" fill="#001C32" stroke="#2563EB" stroke-width="2"/>
  <circle cx="300" cy="310" r="5" fill="#001C32" stroke="#2563EB" stroke-width="2"/>
  <circle cx="330" cy="285" r="5" fill="#001C32" stroke="#16A34A" stroke-width="2"/>
</svg>"""

    elif svg_type == "systems":
        return """<svg class="secod-cyber-svg" viewBox="0 0 460 340" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="sadGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00F6E4" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="#00F6E4" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <g opacity="0.12">
    <path d="M40 0V340M120 0V340M200 0V340M280 0V340M360 0V340M420 0V340" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
    <path d="M0 60H460M0 130H460M0 200H460M0 270H460" stroke="#00F6E4" stroke-width="1" stroke-dasharray="4 6"/>
  </g>
  <circle cx="230" cy="160" r="110" fill="url(#sadGlow)"/>
  <rect x="90" y="55" width="280" height="210" rx="12" fill="none" stroke="rgba(0, 246, 228, 0.3)" stroke-width="1.5" stroke-dasharray="6 6"/>
  <text x="105" y="75" fill="#94A3B8" font-family="'Inter', sans-serif" font-size="8" font-weight="700" letter-spacing="1">SYSTEM BOUNDARY</text>
  <rect x="25" y="135" width="55" height="45" rx="4" fill="#001C32" stroke="#00F6E4" stroke-width="1.5"/>
  <text x="52" y="157" text-anchor="middle" fill="#FFFFFF" font-family="'Inter', sans-serif" font-size="8" font-weight="700">ENTITY</text>
  <text x="52" y="169" text-anchor="middle" fill="#00F6E4" font-family="'Inter', sans-serif" font-size="7">SOURCE</text>
  <path class="secod-trace-pulse" d="M80 157H135" stroke="#00F6E4" stroke-width="2" fill="none"/>
  <circle cx="175" cy="157" r="38" fill="rgba(16, 40, 59, 0.9)" stroke="#00F6E4" stroke-width="2"/>
  <line x1="140" y1="140" x2="210" y2="140" stroke="rgba(0,246,228,0.4)" stroke-width="1"/>
  <text x="175" y="133" text-anchor="middle" fill="#00F6E4" font-family="'Inter', sans-serif" font-size="8" font-weight="700">1.0</text>
  <text x="175" y="155" text-anchor="middle" fill="#FFFFFF" font-family="'Inter', sans-serif" font-size="8" font-weight="700">PROCESS</text>
  <text x="175" y="167" text-anchor="middle" fill="#94A3B8" font-family="'Inter', sans-serif" font-size="7">DATA FLOW</text>
  <path class="secod-trace-pulse" d="M213 157H267" stroke="#00F6E4" stroke-width="2" fill="none"/>
  <circle cx="305" cy="157" r="38" fill="rgba(16, 40, 59, 0.9)" stroke="#2563EB" stroke-width="2"/>
  <line x1="270" y1="140" x2="340" y2="140" stroke="rgba(37,99,235,0.4)" stroke-width="1"/>
  <text x="305" y="133" text-anchor="middle" fill="#2563EB" font-family="'Inter', sans-serif" font-size="8" font-weight="700">2.0</text>
  <text x="305" y="155" text-anchor="middle" fill="#FFFFFF" font-family="'Inter', sans-serif" font-size="8" font-weight="700">SUBSYSTEM</text>
  <text x="305" y="167" text-anchor="middle" fill="#94A3B8" font-family="'Inter', sans-serif" font-size="7">ANALYST</text>
  <path class="secod-trace-pulse" d="M343 157H380" stroke="#00F6E4" stroke-width="2" fill="none"/>
  <rect x="380" y="135" width="55" height="45" rx="4" fill="#001C32" stroke="#00F6E4" stroke-width="1.5"/>
  <text x="407" y="157" text-anchor="middle" fill="#FFFFFF" font-family="'Inter', sans-serif" font-size="8" font-weight="700">ENTITY</text>
  <text x="407" y="169" text-anchor="middle" fill="#16A34A" font-family="'Inter', sans-serif" font-size="7">SINK</text>
  <path d="M190 225H290M190 245H290M190 225V245" stroke="#00F6E4" stroke-width="1.5" fill="none"/>
  <text x="240" y="238" text-anchor="middle" fill="#00F6E4" font-family="'Inter', sans-serif" font-size="8" font-weight="700">D1 | DATA STORE</text>
  <path d="M240 195V225" stroke="#00F6E4" stroke-width="1.5" stroke-dasharray="3 3"/>
</svg>"""
    return ""

def generate_header_html(rel_path):
    data = LECTURES_DATA[rel_path]
    course_dir = rel_path.split('/')[0]
    course = COURSES_CONFIG[course_dir]
    
    # Key concept HTML
    kc_html = ""
    if data["keyConcept"]:
        kc = data["keyConcept"]
        kc_html = f"""
                    <!-- Layer E: Key Concept Experience (Core Insight Accordion) -->
                    <div class="secod-key-concept-container">
                        <div class="secod-key-concept-card">
                            <button type="button" class="secod-key-concept-header" aria-expanded="false" aria-controls="keyConceptBody-{data['num']}">
                                <span class="secod-key-concept-badge">⚡ KEY CONCEPT</span>
                                <span class="secod-key-concept-title">{kc['title']}: «{kc['summary'][:75]}...»</span>
                                <span class="secod-key-concept-trigger">
                                    <span>تفاصيل</span>
                                    <svg viewBox="0 0 24 24"><path d="M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z"/></svg>
                                </span>
                            </button>
                            <div class="secod-key-concept-body" id="keyConceptBody-{data['num']}">
                                {kc['full']}
                            </div>
                        </div>
                    </div>"""

    # Navigation buttons
    prev_btn = '<span class="secod-nav-step-link disabled" aria-disabled="true"><span>← المحاضرة السابقة</span></span>'
    if data["prev"]:
        prev_btn = f'<a href="{data["prev"]["href"]}" class="secod-nav-step-link"><span>{data["prev"]["label"]}</span></a>'
        
    next_btn = '<span class="secod-nav-step-link disabled" aria-disabled="true"><span>المحاضرة التالية →</span></span>'
    if data["next"]:
        next_btn = f'<a href="{data["next"]["href"]}" class="secod-nav-step-link"><span>{data["next"]["label"]}</span></a>'

    svg_markup = generate_svg(course["svgType"])

    html = f"""    <!-- ==============================================================================
         SECOD INTERACTIVE LECTURE HEADER EXPERIENCE
         Brand: SECOD — Understand. Learn. Apply.
         Component: Platform Navigation Layer + Editorial Hero + Cyber Visual + Action Bar
         ============================================================================== -->
    <div class="secod-lecture-experience" id="secodLectureExperience">
        
        <!-- Platform Navigation Spacer (Zero CLS on sticky scroll) -->
        <div class="secod-platform-nav-spacer" id="secodNavSpacer"></div>

        <!-- Layer A: Platform Navigation Layer (Sticky / Smart Scroll) -->
        <nav class="secod-platform-nav" id="secodPlatformNav" aria-label="شريط تنقل المنصة والمحاضرة">
            <div class="secod-platform-nav-inner">
                <!-- Brand & Breadcrumb Navigation -->
                <div class="secod-nav-identity">
                    <a href="../index.html" class="secod-nav-brand" title="الرئيسية | SECOD Platform">
                        <img src="../assets/brand/logo/secod-logo-dark.png" alt="SECOD Logo" class="secod-nav-logo">
                        <span>SECOD</span>
                    </a>
                    <span class="secod-nav-sep">/</span>
                    <div class="secod-nav-breadcrumbs">
                        <a href="{course['portal']}" class="secod-nav-course-link">
                            <span>{course['icon']}</span>
                            <span>{course['nameAr']}</span>
                        </a>
                        <span class="secod-nav-sep">/</span>
                        <span class="secod-nav-current">المحاضرة {data['num']}</span>
                    </div>
                    <!-- Compact title shown while scrolling sticky -->
                    <span class="secod-nav-sticky-title">{data['titleAr']}</span>
                </div>

                <!-- Lecture Action Bar & View Controls -->
                <div class="secod-nav-actions">
                    <button type="button" class="secod-nav-btn secod-tooltip" id="secodBookmarkBtn" data-tooltip="حفظ المحاضرة في المفضلة" aria-label="حفظ في المفضلة">
                        <svg viewBox="0 0 24 24"><path d="M17 3H7c-1.1 0-2 .9-2 2v16l7-3 7 3V5c0-1.1-.9-2-2-2z"/></svg>
                        <span>حفظ</span>
                    </button>
                    <button type="button" class="secod-nav-btn secod-tooltip" id="secodShareBtn" data-tooltip="مشاركة رابط المحاضرة" aria-label="مشاركة المحاضرة">
                        <svg viewBox="0 0 24 24"><path d="M18 16.08c-.76 0-1.44.3-1.96.77L8.91 12.7c.05-.23.09-.46.09-.7s-.04-.47-.09-.7l7.05-4.11c.54.5 1.25.81 2.04.81 1.66 0 3-1.34 3-3s-1.34-3-3-3-3 1.34-3 3c0 .24.04.47.09.7L8.04 9.81C7.5 9.31 6.79 9 6 9c-1.66 0-3 1.34-3 3s1.34 3 3 3c.79 0 1.5-.31 2.04-.81l7.12 4.16c-.05.21-.08.43-.08.65 0 1.61 1.31 2.92 2.92 2.92 1.61 0 2.92-1.31 2.92-2.92s-1.31-2.92-2.92-2.92z"/></svg>
                        <span>مشاركة</span>
                    </button>
                    <button type="button" class="secod-nav-btn secod-tooltip" id="secodFontBtn" data-tooltip="تكبير أو تصغير الخط" aria-label="تغيير حجم الخط">
                        <svg viewBox="0 0 24 24"><path d="M2.5 4v3h5v12h3V7h5V4h-13zm19 5h-9v3h3v7h3v-7h3V9z"/></svg>
                        <span>الخط</span>
                    </button>
                    <button type="button" class="secod-nav-btn secod-tooltip" id="secodReadingBtn" data-tooltip="وضع القراءة الهادئ المريح" aria-label="وضع القراءة">
                        <svg viewBox="0 0 24 24"><path d="M12 4.5C7 4.5 2.73 7.61 1 12c1.73 4.39 6 7.5 11 7.5s9.27-3.11 11-7.5c-1.73-4.39-6-7.5-11-7.5zM12 17c-2.76 0-5-2.24-5-5s2.24-5 5-5 5 2.24 5 5-2.24 5-5 5zm0-8c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z"/></svg>
                        <span>قراءة</span>
                    </button>
                    <button type="button" class="secod-nav-btn secod-nav-btn-icon-only secod-tooltip" id="secodFullscreenBtn" data-tooltip="ملء الشاشة" aria-label="ملء الشاشة">
                        <svg viewBox="0 0 24 24"><path d="M7 14H5v5h5v-2H7v-3zm-2-4h2V7h3V5H5v5zm12 7h-3v2h5v-5h-2v3zM14 5v2h3v3h2V5h-5z"/></svg>
                    </button>
                    <!-- Theme Toggle Compatible with Platform Engine -->
                    <button type="button" class="theme-toggle-btn secod-nav-btn" id="themeToggleBtn" onclick="toggleTheme()" aria-label="تبديل مظهر المنصة">
                        <span id="themeIcon">🌙</span> <span id="themeText">الوضع الليلي</span>
                    </button>
                </div>
            </div>

            <!-- Layer G: Reading Progress System (Content-Aware) -->
            <div class="secod-reading-progress-track" aria-hidden="true">
                <div class="secod-reading-progress-fill" id="secodReadingProgressFill"></div>
            </div>
        </nav>

        <!-- Layer B: Interactive Lecture Hero (Editorial Layout) -->
        <header class="secod-lecture-hero">
            <!-- Subtle Watermark Numeral -->
            <div class="secod-hero-watermark" aria-hidden="true">{data['num']}</div>

            <div class="secod-hero-container">
                <!-- Information Column (Right in RTL) -->
                <div class="secod-hero-info">
                    <!-- Badges -->
                    <div class="secod-hero-badges">
                        <span class="secod-badge-course">{course['icon']} {course['nameEn']}</span>
                        <span class="secod-badge-lecture-num">LECTURE {data['num']}</span>
                        <span class="secod-badge-verified">🛡️ معتمد أكاديمياً</span>
                    </div>

                    <!-- Main Arabic Title -->
                    <h1 class="secod-hero-title-ar">{data['titleAr']}</h1>

                    <!-- Technical English Title -->
                    <div class="secod-hero-title-en">{data['titleEn']}</div>

                    <!-- Editorial Description -->
                    <p class="secod-hero-desc">{data['desc']}</p>

                    <!-- Layer D: Academic Context Layer -->
                    <div class="secod-academic-strip">
                        <div class="secod-meta-card">
                            <span class="secod-meta-icon">👨‍🏫</span>
                            <span class="secod-meta-label">أستاذ المقرر:</span>
                            <span class="secod-meta-value">{data['professor']}</span>
                        </div>
                        <div class="secod-meta-card">
                            <span class="secod-meta-icon">👥</span>
                            <span class="secod-meta-label">القسم:</span>
                            <span class="secod-meta-value">{data['departments']}</span>
                        </div>
                        <div class="secod-meta-card">
                            <span class="secod-meta-icon">📑</span>
                            <span class="secod-meta-label">المصدر:</span>
                            <span class="secod-meta-value">{data['source']}</span>
                        </div>
                    </div>{kc_html}
                </div>

                <!-- Layer C: Interactive Cyber Visual Column -->
                <div class="secod-cyber-visual-col">
                    <div class="secod-cyber-card" id="secodCyberCard">
                        <div class="secod-cyber-ambient-glow" aria-hidden="true"></div>
                        {svg_markup}
                        <div class="secod-visual-status-pill">
                            <span class="secod-live-dot"></span>
                            <span>{course['statusPill']}</span>
                        </div>
                    </div>
                </div>
            </div>
        </header>

        <!-- Layer I: Lecture Navigation Strip -->
        <div class="secod-lecture-nav-strip">
            <div class="secod-lecture-nav-inner">
                {prev_btn}
                <a href="{course['portal']}" class="secod-nav-step-link">
                    <span>📚 فهرس مقرر {course['nameAr']}</span>
                </a>
                {next_btn}
            </div>
        </div>

    </div>
"""
    return html

def update_lecture_file(rel_path):
    full_path = os.path.join(BASE_DIR, rel_path)
    with open(full_path, "r", encoding="utf-8") as f:
        content = f.read()

    new_header_html = generate_header_html(rel_path)

    # Pattern to match from top-bar until end of lecture-header
    # Notice: some files have <div class="top-bar">...</div> followed by <header class="lecture-header">...</header>
    pattern = re.compile(r'<!--\s*(?:Top Navigation Bar|Top Bar).*?-->\s*<div[^>]*class=["\']top-bar["\'].*?</header>', re.DOTALL)
    
    if pattern.search(content):
        content = pattern.sub(new_header_html.strip(), content, count=1)
    else:
        # Fallback search without comment
        pattern2 = re.compile(r'<div[^>]*class=["\']top-bar["\'].*?</header>', re.DOTALL)
        if pattern2.search(content):
            content = pattern2.sub(new_header_html.strip(), content, count=1)
        else:
            print(f"❌ Failed to locate header block in {rel_path}")
            return False

    # Ensure lecture-header.js is included before quiz.js or closing body
    if "lecture-header.js" not in content:
        if '<script src="../assets/js/quiz.js"></script>' in content:
            content = content.replace(
                '<script src="../assets/js/quiz.js"></script>',
                '<script src="../assets/js/lecture-header.js"></script>\n    <script src="../assets/js/quiz.js"></script>'
            )
        elif '</body>' in content:
            content = content.replace(
                '</body>',
                '    <script src="../assets/js/lecture-header.js"></script>\n</body>'
            )

    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✅ Successfully updated {rel_path}")
    return True

def main():
    print("==================================================================")
    print("🚀 Transforming all 13 lectures with SECOD Interactive Lecture Header")
    print("==================================================================")
    success = 0
    for rel_path in sorted(LECTURES_DATA.keys()):
        if update_lecture_file(rel_path):
            success += 1
    print("==================================================================")
    print(f"Finished: {success}/{len(LECTURES_DATA)} lectures transformed successfully!")
    print("==================================================================")

if __name__ == "__main__":
    main()
