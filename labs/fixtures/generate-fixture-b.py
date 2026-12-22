#!/usr/bin/env python3
"""Generate MNCA Fixture B: legacy-draft.docx (the conversion corpus).

Deterministic fixture for the MNCA legacy-conversion lab. Contains 6+ pages,
2 tables (one with a spanning cell and a footnote), 1 figure with caption,
3 footnote-like notes, 5 bibliographic references (2 with localities cited in
text), prose requirements, one bilingual passage, and conversion traps
(mis-styled headings, an unstyled cross-reference).

Usage: python3 labs/fixtures/generate-fixture-b.py
"""
import pathlib
from docx import Document
from docx.shared import Pt, Inches
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "legacy-draft.docx"
FIG = HERE / "legacy-draft-figure.png"

# a small deterministic figure
img = Image.new("RGB", (320, 180), (245, 245, 245))
for x in range(0, 320, 20):
    img.putpixel((x, 90), (80, 80, 80))
img.save(FIG)

doc = Document()

doc.add_heading("Legacy sample standard — draft", level=0)

p = doc.add_paragraph("This draft standard is the conversion corpus for the MNCA "
                      "legacy-conversion exercise. It is authored in Word.")
p.add_run(" 1")
p.runs[-1].font.superscript = True

doc.add_heading("1 Scope", level=1)
doc.add_paragraph("This standard specifies the sample requirements of the legacy "
                  "conversion exercise. It applies to the sample domain only.")

# one of the conversion traps: a mis-styled heading (Heading 2 used for a body paragraph)
doc.add_heading("This paragraph was styled as a heading in Word although it is body text.", level=2)

doc.add_heading("2 References", level=1)
refs = [
    "[1] ISO 12345:2020, Sample reference one.",
    "[2] ISO 23456:2021, Sample reference two.",
    "[3] IEC 34567:2019, Sample reference three.",
    "[4] IHO S-100, The Universal Hydrographic Data Model.",
    "[5] Sample Guide, Edition 2, 2018.",
]
for r in refs:
    doc.add_paragraph(r)

doc.add_heading("3 Terms and definitions", level=1)
doc.add_paragraph("sample term: a term defined in the legacy draft.")
doc.add_heading("4 Requirements", level=1)
doc.add_paragraph("A requirement stated in prose: the system shall record the "
                  "sample value at the sample interval. See Section 4.2 for the "
                  "second requirement.")
doc.add_paragraph("The second requirement is stated in prose: the sample value "
                  "shall be reported with its uncertainty (see [3], clause 4.2 "
                  "and [4], Annex B).")

# conversion trap: an unstyled cross-reference written as plain text
doc.add_paragraph("See Section 4.2 for details of the reporting requirement.")

# table 1 — spanning cell + footnote
t = doc.add_table(rows=4, cols=3)
t.style = "Table Grid"
hdr = t.rows[0].cells
hdr[0].text = "Parameter"
hdr[1].text = "Value"
hdr[2].text = "Note"
t.rows[1].cells[0].text = "Sample interval"
t.rows[1].cells[1].text = "10 s"
t.rows[1].cells[2].text = "Note 1"
t.rows[2].cells[0].text = "Sample value"
t.rows[2].cells[1].text = "reported"
merged = t.rows[2].cells[1].merge(t.rows[2].cells[2])
t.rows[3].cells[0].text = "Tolerance"
t.rows[3].cells[1].text = "±1 %"
doc.add_paragraph("Note 1: this footnote belongs to the sample interval row.")

doc.add_heading("5 Sample figure", level=1)
doc.add_picture(str(FIG), width=Inches(3))
doc.add_paragraph("Figure 1 — Sample figure caption.")

# table 2
t2 = doc.add_table(rows=3, cols=2)
t2.style = "Table Grid"
t2.rows[0].cells[0].text = "Item"
t2.rows[0].cells[1].text = "Status"
t2.rows[1].cells[0].text = "First"
t2.rows[1].cells[1].text = "open"
t2.rows[2].cells[0].text = "Second"
t2.rows[2].cells[1].text = "closed"

doc.add_heading("6 Bilingual passage", level=1)
doc.add_paragraph("This is the English version of the bilingual passage.")
doc.add_paragraph("Ceci est la version française du passage bilingue.")

doc.add_heading("7 Extended content", level=1)
for i in range(1, 41):
    doc.add_paragraph(
        f"Extended clause paragraph {i}: the legacy draft contains enough "
        "filler material to span several pages, as a realistic Word draft does. "
        "It states the sample requirements in prose and refers to the tables and "
        "the figure above."
    )

doc.save(OUT)
print("wrote", OUT)
