# Verified CLI example

Run the bundled synthetic case from the repository root.

```sh
python examples/make_case.py examples/generated
python -m companyai_demo --financials examples/generated/financials.xlsx --board examples/generated/board.docx --auditor examples/generated/auditor.docx
```

## Output

```json
{
  "documents": {
    "financials": "financials.xlsx",
    "board": "board.docx",
    "auditor": "auditor.docx"
  },
  "findings": [
    {
      "metric": "Profit after tax",
      "period": "2024-25",
      "currency": "INR",
      "status": "agreement",
      "missing_from_supplied_documents": [],
      "evidence": [
        {
          "source": "financials",
          "location": "Profit and loss!E3",
          "reported": "50",
          "unit": "lakh",
          "amount_in_rupees": "5000000"
        },
        {
          "source": "board",
          "location": "Table 1, row 3, Amount",
          "reported": "5000",
          "unit": "thousand",
          "amount_in_rupees": "5000000"
        },
        {
          "source": "auditor",
          "location": "Table 1, row 3, Amount",
          "reported": "0.500",
          "unit": "crore",
          "amount_in_rupees": "5000000.000"
        }
      ]
    },
    {
      "metric": "Profit after tax",
      "period": "2025-26",
      "currency": "INR",
      "status": "discrepancy",
      "missing_from_supplied_documents": [],
      "evidence": [
        {
          "source": "financials",
          "location": "Profit and loss!E2",
          "reported": "62.5",
          "unit": "lakh",
          "amount_in_rupees": "6250000.0"
        },
        {
          "source": "board",
          "location": "Table 1, row 2, Amount",
          "reported": "6250",
          "unit": "thousand",
          "amount_in_rupees": "6250000"
        },
        {
          "source": "auditor",
          "location": "Table 1, row 2, Amount",
          "reported": "0.620",
          "unit": "crore",
          "amount_in_rupees": "6200000.000"
        }
      ]
    }
  ]
}
```

## Automation

`--fail-on-discrepancy` — Exit with status 1 on conflicting document amounts, after writing the complete report.
