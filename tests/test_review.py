import tempfile
import unittest
from pathlib import Path

from companyai_demo.__main__ import review
from companyai_demo.model import fact_from_row, reconcile
from examples.make_case import make_case


def fact(source, amount, unit="rupees"):
    return fact_from_row(("Revenue", "2025-26", "INR", unit, amount), source, "E2")


class ReviewTests(unittest.TestCase):
    def test_office_files_show_prior_agreement_and_current_discrepancy(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            make_case(folder)
            result = review({k: folder / v for k, v in
                            [("financials", "financials.xlsx"), ("board", "board.docx"), ("auditor", "auditor.docx")]})
        prior, current = result["findings"]
        self.assertEqual((prior["period"], prior["status"]), ("2024-25", "agreement"))
        self.assertEqual(current["status"], "discrepancy")
        self.assertEqual(current["evidence"][0]["location"], "Profit and loss!E2")
        self.assertEqual(current["evidence"][2]["location"], "Table 1, row 2, Amount")

    def test_single_document(self):
        self.assertEqual(reconcile([fact("board", "0")], ["board"])[0]["status"], "single_source")

    def test_repeated_fact(self):
        f = fact("board", "5")
        self.assertEqual(reconcile([f, f], ["board"])[0]["status"], "ambiguous")

    def test_partial_agreement(self):
        finding, = reconcile([fact("board", "-1000"), fact("auditor", "-1", "thousand")],
                             ["financials", "board", "auditor"])
        self.assertEqual(finding["status"], "partial_agreement")
        self.assertEqual(finding["missing_from_supplied_documents"], ["financials"])

    def test_unsupported_numbers(self):
        for value in ["", "NaN", "=A2+A3", "1,20", "Infinity"]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                fact("board", value)

    def test_reject_unknown_unit_and_mismatched_year(self):
        with self.assertRaises(ValueError):
            fact("board", "1", "millions")
        with self.assertRaises(ValueError):
            fact_from_row(("Revenue", "2025-31", "INR", "lakh", 1), "board", "E2")
