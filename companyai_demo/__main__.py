import argparse
import json
from pathlib import Path
from zipfile import BadZipFile

from xml.etree.ElementTree import ParseError
from openpyxl.utils.exceptions import InvalidFileException

from .model import reconcile
from .readers import read_report, read_workbook


def review(paths):
    facts = []
    for source, path in paths.items():
        rows = list(read_workbook(path) if source == "financials" else read_report(path, source))
        if not rows:
            raise ValueError(f"{source}: no supported populated table found")
        facts.extend(rows)
    return {"documents": {k: p.name for k, p in paths.items()}, "findings": reconcile(facts, paths)}


def main():
    parser = argparse.ArgumentParser(description="Compare INR amounts in structured Office tables.")
    for name in ("financials", "board", "auditor"):
        parser.add_argument(f"--{name}", type=Path)
    paths = {name: path for name, path in vars(parser.parse_args()).items() if path is not None}
    if not paths:
        parser.error("supply at least one document")
    try:
        result = review(paths)
    except (OSError, ValueError, KeyError, BadZipFile, ParseError, InvalidFileException) as exc:
        parser.exit(2, f"Could not read supplied evidence: {exc}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
