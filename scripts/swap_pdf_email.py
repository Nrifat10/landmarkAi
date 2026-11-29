#!/usr/bin/env python3
"""
Replace info@landmarkgulf.com with contacts@landmarkintergulf.com in the
company profile PDF (page 13 footer).

The old span: Bahnschrift 12.3pt, color #F3F4F4, bbox [448.6, 822.0, 564.3, 834.3].
The new email (30 chars) is longer, so the size is auto-fit to the column width.
"""
import fitz
import os
import subprocess

PDF = "/home/z/my-project/public/landmark-company-profile.pdf"
TMP = "/tmp/profile-email-swap.pdf"

OLD_EMAIL = "info@landmarkgulf.com"
NEW_EMAIL = "contacts@landmarkintergulf.com"
NAVY = (10 / 255, 20 / 255, 29 / 255)      # footer bg (sampled earlier)
TEXT = (0xF3 / 255, 0xF4 / 255, 0xF4 / 255)  # near-white footer text
X0 = 448.6          # column left edge (aligns with 'Email:' label above)
BASELINE_Y = 831.8  # old span baseline (top 822 + ~0.78 * 12.3)
MAX_WIDTH = 595.28 - X0 - 8  # usable width to page edge minus margin

doc = fitz.open(PDF)
page = doc[12]

# sanity: confirm the old email is where we expect
rects = page.search_for(OLD_EMAIL)
print("found old email at:", [tuple(round(v, 1) for v in r) for r in rects])
assert rects, "old email not found on page 13!"

# redact the old email (removes text layer + draws navy fill)
page.add_redact_annot(fitz.Rect(446, 819, 590, 837), fill=NAVY)
page.apply_redactions()

# auto-fit font size for the new email
size = 12.3
while size > 6 and fitz.get_text_length(NEW_EMAIL, fontname="helv", fontsize=size) > MAX_WIDTH:
    size -= 0.1
w = fitz.get_text_length(NEW_EMAIL, fontname="helv", fontsize=size)
print(f"new email size: {size:.1f}pt, width: {w:.1f}pt (max {MAX_WIDTH:.1f}pt)")

# insert the new email
page.insert_text(
    fitz.Point(X0, BASELINE_Y),
    NEW_EMAIL,
    fontname="helv",
    fontsize=size,
    color=TEXT,
)

doc.save(TMP, garbage=4, deflate=True, clean=True)
doc.close()

# verify: old gone, new present
txt = subprocess.run(["pdftotext", TMP, "-"], capture_output=True, text=True).stdout
print("old email in text layer:", txt.count(OLD_EMAIL))
print("new email in text layer:", txt.count(NEW_EMAIL))
raw = open(TMP, "rb").read()
print("old email in raw bytes:", raw.count(OLD_EMAIL.encode()))
print("size:", os.path.getsize(TMP) // 1024, "KB (was", os.path.getsize(PDF) // 1024, "KB)")

import shutil
shutil.copy2(TMP, PDF)
print("installed")
