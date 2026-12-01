from zipfile import ZipFile
from defusedxml import ElementTree
from openpyxl import load_workbook

from .model import HEADERS, fact_from_row


def _facts(rows, source):
    for values, location in rows:
        if any(v is not None and str(v).strip() for v in values):
            if len(values) != len(HEADERS):
                raise ValueError(f"{location}: expected {len(HEADERS)} columns")
            yield fact_from_row(values, source, location)


def read_workbook(path):
    book = load_workbook(path, read_only=True, data_only=False)
    try:
        for sheet in book.worksheets:
            if sheet.sheet_state != "visible":
                continue
            rows = iter(sheet.values)
            if tuple(next(rows, ())) != HEADERS:
                continue
            yield from _facts(((v, f"{sheet.title}!E{i}") for i, v in enumerate(rows, 2)), "financials")
    finally:
        book.close()


def read_report(path, source):
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with ZipFile(path) as package:
        part = package.getinfo("word/document.xml")
        if part.file_size > 8 * 1024 * 1024:
            raise ValueError(f"{source}: document part exceeds the demo's 8 MiB limit")
        document = ElementTree.fromstring(package.read(part))
    for n, table in enumerate(document.findall("./w:body/w:tbl", ns), 1):
        rows = iter(table.findall("w:tr", ns))
        def values(row):
            return [" ".join("".join(t.text or "" for t in p.findall(".//w:t", ns))
                             for p in cell.findall("w:p", ns)).strip()
                    for cell in row.findall("w:tc", ns)]
        first = next(rows, None)
        if first is None or tuple(values(first)) != HEADERS:
            continue
        data = ((values(row), f"Table {n}, row {i}, Amount")
                for i, row in enumerate(rows, 2))
        yield from _facts(data, source)
