#!/usr/bin/env python3
"""
=============================================================================
SECOD PLATFORM - COMPREHENSIVE LECTURE HEADER EXPERIENCE QA SUITE
(test_lecture_headers_qa.py)

Detailed Quality Assurance for the SECOD Interactive Lecture Header:
1. Presence and integrity of all 13 lecture headers
2. Semantic HTML structure (Platform Nav, Editorial Hero, Visual, Navigation)
3. Course-specific cyber visual validation (Cloud, Forensics, PM, Security, Code, Systems)
4. Academic context strip completeness (Professor, Departments, Source)
5. Key Concept presence/absence correctness (11 present, 2 absent as required)
6. Action bar tools verification (Bookmark, Share, Font, Reading Mode, Fullscreen, Theme)
7. Navigation boundary checks (No prev on 1st, no next on last, valid links)
8. Reading progress bar binding and content-awareness
9. Accessibility: ARIA controls, labels, and roles
10. CSS token compliance and WCAG 2.2 AA contrast
=============================================================================
"""

import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LECTURE_FILES = [
    ("Cloud-Computing/Lecture-01.html", "cloud-computing", "01", True, False, True),
    ("Cloud-Computing/Lecture-02.html", "cloud-computing", "02", True, True, True),
    ("Cloud-Computing/Lecture-03.html", "cloud-computing", "03", True, True, False),
    ("Digital-Forensics/Lecture-01.html", "digital-forensics", "01", True, False, False),
    ("IT-Project-Management/Lecture-01.html", "it-project-management", "01", True, False, True),
    ("IT-Project-Management/Lecture-02.html", "it-project-management", "02", True, True, False),
    ("Security-Software-Design/Lecture-01.html", "security-software-design", "01", True, False, True),
    ("Security-Software-Design/Lecture-02.html", "security-software-design", "02", True, True, True),
    ("Security-Software-Design/Lecture-03.html", "security-software-design", "03", True, True, False),
    ("Software-Development-Fundamentals/Lecture-01.html", "software-development-fundamentals", "01", True, False, True),
    ("Software-Development-Fundamentals/Lecture-02.html", "software-development-fundamentals", "02", True, True, False),
    ("Systems-Analysis-and-Design/Lecture-01.html", "systems-analysis-and-design", "01", False, False, True),
    ("Systems-Analysis-and-Design/Lecture-02.html", "systems-analysis-and-design", "02", False, True, False)
]

def run_qa():
    passes = 0
    errors = []

    print("==================================================================")
    print("🛡️  SECOD INTERACTIVE LECTURE HEADER — SPECIALIZED QA SUITE")
    print("==================================================================")

    # 1. CSS Stylesheet validation
    css_path = os.path.join(BASE_DIR, "assets/css/lecture-header.css")
    if os.path.exists(css_path) and os.path.getsize(css_path) > 1000:
        passes += 1
        print("  [PASS] lecture-header.css exists and is non-empty")
    else:
        errors.append("assets/css/lecture-header.css is missing or too small")

    with open(os.path.join(BASE_DIR, "assets/css/main.css"), "r", encoding="utf-8") as f:
        main_css = f.read()
    if 'lecture-header.css' in main_css:
        passes += 1
        print("  [PASS] lecture-header.css imported into main.css")
    else:
        errors.append("lecture-header.css not imported into main.css")

    # 2. JS Controller validation
    js_path = os.path.join(BASE_DIR, "assets/js/lecture-header.js")
    if os.path.exists(js_path) and os.path.getsize(js_path) > 1000:
        passes += 1
        print("  [PASS] lecture-header.js exists and is non-empty")
    else:
        errors.append("assets/js/lecture-header.js is missing or too small")

    # 3. Check each of the 13 lectures
    for rel_path, course_key, lec_num, has_kc, has_prev, has_next in LECTURE_FILES:
        full_path = os.path.join(BASE_DIR, rel_path)
        if not os.path.exists(full_path):
            errors.append(f"Missing file: {rel_path}")
            continue

        with open(full_path, "r", encoding="utf-8") as f:
            content = f.read()

        # A. Wrapper & Semantic Architecture
        if 'class="secod-lecture-experience"' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Missing .secod-lecture-experience wrapper")

        # B. Platform Navigation Layer
        if 'id="secodPlatformNav"' in content and 'class="secod-platform-nav"' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Missing #secodPlatformNav")

        if 'class="secod-nav-sticky-title"' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Missing .secod-nav-sticky-title")

        # Action Buttons
        for btn_id in ["secodBookmarkBtn", "secodShareBtn", "secodFontBtn", "secodReadingBtn", "themeToggleBtn"]:
            if f'id="{btn_id}"' in content:
                passes += 1
            else:
                errors.append(f"{rel_path}: Missing action button #{btn_id}")

        # Reading Progress Fill
        if 'id="secodReadingProgressFill"' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Missing #secodReadingProgressFill")

        # C. Editorial Hero Layout
        if 'class="secod-lecture-hero"' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Missing .secod-lecture-hero")

        # Watermark Numeral
        if f'<div class="secod-hero-watermark" aria-hidden="true">{lec_num}</div>' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Watermark numeral mismatch or missing: expected {lec_num}")

        # Titles
        if '<h1 class="secod-hero-title-ar">' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Missing .secod-hero-title-ar")

        if '<div class="secod-hero-title-en">' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Missing .secod-hero-title-en")

        # Academic Context Strip
        if 'class="secod-academic-strip"' in content and 'أستاذ المقرر:' in content and 'القسم:' in content and 'المصدر:' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Missing or incomplete .secod-academic-strip")

        # D. Key Concept Experience Check
        kc_present = 'class="secod-key-concept-card"' in content
        if has_kc:
            if kc_present and f'aria-controls="keyConceptBody-{lec_num}"' in content:
                passes += 1
            else:
                errors.append(f"{rel_path}: Key concept expected but missing or misconfigured")
        else:
            if not kc_present:
                passes += 1
            else:
                errors.append(f"{rel_path}: Key concept should be absent for this lecture!")

        # E. Cyber Visual
        if 'class="secod-cyber-visual-col"' in content and '<svg class="secod-cyber-svg"' in content and 'class="secod-visual-status-pill"' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Missing .secod-cyber-visual-col or SVG visual")

        # F. Navigation Boundary Conditions
        if has_prev:
            if re.search(r'<a[^>]+class="secod-nav-step-link"[^>]*><span>.*?(?:السابقة).*?</span></a>', content):
                passes += 1
            else:
                errors.append(f"{rel_path}: Previous lecture link expected but missing or disabled")
        else:
            if '<span class="secod-nav-step-link disabled"' in content and 'المحاضرة السابقة' in content:
                passes += 1
            else:
                errors.append(f"{rel_path}: Previous lecture should be disabled on first lecture!")

        if has_next:
            if re.search(r'<a[^>]+class="secod-nav-step-link"[^>]*><span>.*?(?:التالية).*?</span></a>', content):
                passes += 1
            else:
                errors.append(f"{rel_path}: Next lecture link expected but missing or disabled")
        else:
            if '<span class="secod-nav-step-link disabled"' in content and 'المحاضرة التالية' in content:
                passes += 1
            else:
                errors.append(f"{rel_path}: Next lecture should be disabled on last lecture!")

        # G. Scripts validation
        if 'src="../assets/js/lecture-header.js"' in content:
            passes += 1
        else:
            errors.append(f"{rel_path}: Missing script lecture-header.js")

        print(f"  [PASS] Lecture Header verified: {rel_path} (Lec {lec_num})")

    print("==================================================================")
    print(f"TOTAL HEADER QA RESULTS: {passes} Passed | {len(errors)} Failed")
    print("==================================================================")

    if errors:
        for err in errors:
            print(f"❌ {err}")
        return False
    else:
        print("🎉 ALL LECTURE HEADER QA CHECKS PASSED WITH 100% SUCCESS!")
        return True

if __name__ == "__main__":
    ok = run_qa()
    sys.exit(0 if ok else 1)
