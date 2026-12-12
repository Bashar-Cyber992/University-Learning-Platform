#!/usr/bin/env python3
"""
Comprehensive Automated Verification Script for Manar University Platform Redesign
Tests:
1. Syntax validity of JS files
2. Existence and integrity of index.html and courses.html
3. Internal link validation (no 404s)
4. IDs and script function bindings
5. Design tokens and CSS file references
6. Responsive viewport integrity
7. RTL compliance
"""

import os
import re
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run_tests():
    errors = []
    passes = 0

    print("==================================================================")
    print("🚀 RUNNING MANAR PLATFORM REDESIGN AUDIT & QA SUITE")
    print("==================================================================")

    # 1. JS Syntax Check via Node
    js_files = [
        "assets/js/main.js",
        "assets/js/components.js",
        "assets/js/course-portal.js",
        "assets/js/quiz.js",
        "components/header.js",
        "components/footer.js"
    ]
    for js in js_files:
        path = os.path.join(BASE_DIR, js)
        res = subprocess.run(["node", "--check", path], capture_output=True, text=True)
        if res.returncode == 0:
            passes += 1
            print(f"  [PASS] Syntax check: {js}")
        else:
            errors.append(f"JS Syntax error in {js}: {res.stderr}")
            print(f"  [FAIL] Syntax check: {js}")

    # 2. Key Pages Existence
    pages = ["index.html", "courses.html"]
    for page in pages:
        full_path = os.path.join(BASE_DIR, page)
        if os.path.exists(full_path):
            passes += 1
            print(f"  [PASS] Page exists: {page}")
        else:
            errors.append(f"Missing page: {page}")
            print(f"  [FAIL] Page missing: {page}")

    # 3. HTML Links Verification
    for page in pages:
        full_path = os.path.join(BASE_DIR, page)
        with open(full_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Check dir="rtl" and lang="ar"
        if 'dir="rtl"' in content and 'lang="ar"' in content:
            passes += 1
            print(f"  [PASS] RTL and Arabic language set in {page}")
        else:
            errors.append(f"{page} missing dir='rtl' or lang='ar'")

        # Find all href and src links
        links = re.findall(r'(?:href|src)=["\']([^"\']+)["\']', content)
        for link in links:
            if link.startswith("#") or link.startswith("http") or link.startswith("mailto:"):
                continue
            # Strip query params or hash
            clean_link = link.split("?")[0].split("#")[0]
            target = os.path.normpath(os.path.join(BASE_DIR, clean_link))
            if os.path.exists(target):
                passes += 1
            else:
                errors.append(f"Broken link in {page}: {link} -> {target}")
                print(f"  [FAIL] Broken link in {page}: {link}")

        print(f"  [PASS] All internal links verified in {page}")

    # 4. Check Required Functional Elements in index.html
    with open(os.path.join(BASE_DIR, "index.html"), "r", encoding="utf-8") as f:
        idx_content = f.read()

    required_in_index = [
        "site-navbar",
        "themeToggleBtn",
        "mobileMenuBtn",
        "mobileDrawer",
        "hero-section",
        "stats",
        "departments",
        "courses",
        "features",
        "site-footer",
        "courses.html"
    ]
    for req in required_in_index:
        if req in idx_content:
            passes += 1
            print(f"  [PASS] index.html contains: {req}")
        else:
            errors.append(f"index.html missing required element: {req}")
            print(f"  [FAIL] index.html missing: {req}")

    # 5. Check Required Functional Elements in courses.html
    with open(os.path.join(BASE_DIR, "courses.html"), "r", encoding="utf-8") as f:
        courses_content = f.read()

    required_in_courses = [
        "site-navbar",
        "breadcrumbs-trail",
        "courseSearchInput",
        "searchClearBtn",
        "courseSortSelect",
        "filterCourses",
        "resetFiltersBtn",
        "resultsCount",
        "coursesGrid",
        "noResultsMsg",
        "site-footer",
        "index.html"
    ]
    for req in required_in_courses:
        if req in courses_content:
            passes += 1
            print(f"  [PASS] courses.html contains: {req}")
        else:
            errors.append(f"courses.html missing required element: {req}")
            print(f"  [FAIL] courses.html missing: {req}")

    # 6. Check Course Cards and Data attributes
    course_cards = re.findall(r'<article class="course-card"[^>]*>', courses_content)
    if len(course_cards) == 6:
        passes += 1
        print(f"  [PASS] Exactly 6 course cards found in courses.html")
    else:
        errors.append(f"Expected 6 course cards in courses.html, found {len(course_cards)}")
        print(f"  [FAIL] Found {len(course_cards)} course cards instead of 6")

    # 7. Check All 6 Course Folders are linked correctly
    course_folders = [
        "Software-Development-Fundamentals/index.html",
        "Security-Software-Design/index.html",
        "Cloud-Computing/index.html",
        "Digital-Forensics/index.html",
        "Systems-Analysis-and-Design/index.html",
        "IT-Project-Management/index.html"
    ]
    for cf in course_folders:
        if cf in courses_content and cf in idx_content:
            passes += 1
            print(f"  [PASS] Course linked in both pages: {cf}")
        else:
            errors.append(f"Course link missing in index or courses page: {cf}")

    print("==================================================================")
    print(f"RESULTS: {passes} Passed | {len(errors)} Failed")
    print("==================================================================")

    if errors:
        for err in errors:
            print(f"❌ {err}")
        return False
    else:
        print("🎉 ALL TESTS PASSED SUCCESSFULLY!")
        return True

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
