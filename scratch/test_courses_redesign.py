#!/usr/bin/env python3
import os
import re
import subprocess
import sys

BASE_DIR = os.path.abspath(os.path.dirname(__file__) + "/..")
passed = 0
failed = 0

def check(condition, msg):
    global passed, failed
    if condition:
        print(f"  [PASS] {msg}")
        passed += 1
    else:
        print(f"  [FAIL] {msg}")
        failed += 1

print("=" * 68)
print("🚀 RUNNING MANAR PLATFORM 6 COURSES REDESIGN AUDIT & QA SUITE")
print("=" * 68)

# 1. Check JS syntax with node
js_files = [
    "assets/js/main.js",
    "assets/js/components.js",
    "assets/js/course-portal.js",
    "assets/js/quiz.js",
    "components/header.js",
    "components/footer.js"
]

for js in js_files:
    full_path = os.path.join(BASE_DIR, js)
    res = subprocess.run(["node", "--check", full_path], capture_output=True, text=True)
    check(res.returncode == 0, f"JS Syntax check: {js}")

# 2. Check Core Pages
core_pages = ["index.html", "courses.html"]
for p in core_pages:
    path = os.path.join(BASE_DIR, p)
    check(os.path.exists(path), f"Core page exists: {p}")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            html = f.read()
        check('lang="ar"' in html and 'dir="rtl"' in html, f"RTL & Arabic language set in {p}")

# 3. Check 6 Course Landing Pages
course_pages = [
    ("Cloud-Computing/index.html", "cloud-computing", "cloud", ["Lecture-01.html", "Lecture-02.html", "Lecture-03.html"]),
    ("Digital-Forensics/index.html", "digital-forensics", "forensics", ["Lecture-01.html"]),
    ("IT-Project-Management/index.html", "it-project-management", "itpm", ["Lecture-01.html", "Lecture-02.html"]),
    ("Security-Software-Design/index.html", "security-software-design", "security", ["Lecture-01.html", "Lecture-02.html", "Lecture-03.html"]),
    ("Software-Development-Fundamentals/index.html", "software-development-fundamentals", "sfd", ["Lecture-01.html", "Lecture-02.html"]),
    ("Systems-Analysis-and-Design/index.html", "systems-analysis-and-design", "sad", ["Lecture-01.html", "Lecture-02.html"])
]

required_elements = [
    ("site-navbar", "Unified Navbar"),
    ("brand-link", "Brand emblem & Link"),
    ("nav-menu", "Desktop Nav Menu"),
    ("mobileMenuBtn", "Mobile Drawer Button"),
    ("mobileDrawer", "Mobile Off-canvas Drawer"),
    ("themeToggleBtn", "Theme Toggle Button"),
    ("course-hero-header", "Course Hero Header"),
    ("breadcrumbs-trail", "Breadcrumbs Navigation"),
    ("stats-summary-grid", "Stats Grid"),
    ("overview-grid", "Overview & Syllabus Grid"),
    ("lectureSearch", "Lecture Search Input"),
    ("lecture-toolbar", "Lecture Toolbar"),
    ("lecturesList", "Lectures List Container"),
    ("site-footer", "Footer Mount Point"),
    ("course-portal.js", "course-portal.js script included")
]

for rel_path, data_course, data_id, expected_lectures in course_pages:
    full_path = os.path.join(BASE_DIR, rel_path)
    page_dir = os.path.dirname(full_path)
    check(os.path.exists(full_path), f"Course portal exists: {rel_path}")

    if not os.path.exists(full_path):
        continue

    with open(full_path, "r", encoding="utf-8") as f:
        html = f.read()

    # RTL & Arabic
    check('lang="ar"' in html and 'dir="rtl"' in html, f"RTL & Arabic in {rel_path}")

    # Body attributes
    check(f'data-course="{data_course}"' in html, f"data-course='{data_course}' in {rel_path}")
    check(f'data-course-id="{data_id}"' in html, f"data-course-id='{data_id}' in {rel_path}")

    # Required landmarks
    for elem_id, desc in required_elements:
        check(elem_id in html, f"{rel_path} contains {desc} ({elem_id})")

    # Check internal links inside the course page
    links = re.findall(r'(?:href|src)=["\']([^"\'#][^"\']*)["\']', html)
    broken_links = []
    for link in links:
        # Strip query strings and hash anchors
        clean_link = link.split("?")[0].split("#")[0]
        if not clean_link:
            continue
        # Resolve target
        target = os.path.normpath(os.path.join(page_dir, clean_link))
        if not os.path.exists(target):
            broken_links.append(f"{link} -> {target}")

    check(len(broken_links) == 0, f"All links resolved in {rel_path} (broken: {len(broken_links)})")
    if broken_links:
        for bl in broken_links:
            print(f"    [BROKEN LINK]: {bl}")

    # Check that all expected active lectures are linked
    for l in expected_lectures:
        check(f'href="{l}"' in html, f"{rel_path} links to {l}")

print("=" * 68)
print(f"RESULTS: {passed} Passed | {failed} Failed")
print("=" * 68)

if failed == 0:
    print("🎉 ALL TESTS PASSED SUCCESSFULLY!")
    sys.exit(0)
else:
    print(f"❌ {failed} CHECKS FAILED.")
    sys.exit(1)
