"""Generate a fictional case for the public walkthrough."""
from pathlib import Path
import sys

from xml.etree.ElementTree import Element, SubElement, tostring
from zipfile import ZipFile, ZIP_DEFLATED
from openpyxl import Workbook

HEADERS = ("Metric", "Period", "Currency", "Unit", "Amount")


def write_word_table(path, title, rows):
    ns = "http://schemas.openxmlformats.org/"
    word = "{" + ns + "wordprocessingml/2006/main}"
    doc = Element(word + "document")
    body = SubElement(doc, word + "body")

    def paragraph(container, text):
        run = SubElement(SubElement(container, word + "p"), word + "r")
        SubElement(run, word + "t").text = text

    paragraph(body, "Example Manufacturing | " + title)
    paragraph(body, "Fictional extract for a software demonstration.")
    table = SubElement(body, word + "tbl")
    grid = SubElement(table, word + "tblGrid")
    for _ in HEADERS:
        SubElement(grid, word + "gridCol")
    for row in rows:
        tr = SubElement(table, word + "tr")
        for value in row:
            paragraph(SubElement(tr, word + "tc"), value)
    types = Element("Types", xmlns=ns + "package/2006/content-types")
    SubElement(types, "Default", Extension="rels", ContentType="application/vnd.openxmlformats-package.relationships+xml")
    SubElement(types, "Override", PartName="/word/document.xml",
               ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml")
    rels = Element("Relationships", xmlns=ns + "package/2006/relationships")
    SubElement(rels, "Relationship", Id="rId1", Type=ns + "officeDocument/2006/relationships/officeDocument",
               Target="word/document.xml")
    with ZipFile(path, "w", ZIP_DEFLATED) as package:
        for name, root in [("[Content_Types].xml", types), ("_rels/.rels", rels), ("word/document.xml", doc)]:
            package.writestr(name, tostring(root, encoding="utf-8", xml_declaration=True))


def make_case(folder):
    folder.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "Profit and loss"
    ws.append(HEADERS)
    ws.append(("Profit after tax", "2025-26", "INR", "lakh", 62.5))
    ws.append(("Profit after tax", "2024-25", "INR", "lakh", 50))
    wb.save(folder / "financials.xlsx")
    for filename, title, unit, current, previous in [
        ("board", "Board's Report", "thousand", "6250", "5000"),
        ("auditor", "Auditor's Report", "crore", "0.620", "0.500"),
    ]:
        write_word_table(folder / f"{filename}.docx", title, [
            HEADERS, ("Profit after tax", "2025-26", "INR", unit, current),
            ("Profit after tax", "2024-25", "INR", unit, previous),
        ])


if __name__ == "__main__":
    make_case(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("examples/generated"))
