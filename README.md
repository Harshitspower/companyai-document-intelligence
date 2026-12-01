# CompanyAI | Financial document intelligence

A financial statement says profit after tax was **INR 62.5 lakh**. The Board's Report says **INR 6,250 thousand**. The Auditor's Report says **INR 0.620 crore**. Which figure should a reviewer investigate?

The first two agree. The third is **INR 50,000 lower**. This repository shows how to surface that difference and point a reviewer to the exact worksheet cell or report table. All three documents in the walkthrough are fictional.

| Explore | What you can inspect |
| --- | --- |
| [Run the case](#run-the-case) | Generate a workbook and two Word reports, compare two reporting periods, and inspect the JSON evidence. |
| [Production code excerpt](grounding/ground-profit-loss.cjs) | See how CompanyAI checks model-extracted P&L numbers against visible workbook values. |
| [Architecture and design decisions](docs/architecture.md) | Follow a CompanyAI document review and a ComplyRelax regulatory retrieval request through their respective services. |
| [Input and output guide](docs/review-guide.md) | Understand what each status means and how to reproduce a finding. |
| [ComplyRelax AI](https://ai.complyrelax.com/) | Visit the product. |

## Run the case

Use Python 3.13 or 3.14 in a virtual environment. From the repository root, run these commands. After installing dependencies the walkthrough runs offline.

```sh
python -m pip install -r requirements.txt
python examples/make_case.py
python -m companyai_demo --financials examples/generated/financials.xlsx --board examples/generated/board.docx --auditor examples/generated/auditor.docx
```

| Period | Expected result | Evidence |
| --- | --- | --- |
| 2024-25 | Agreement | Each report gives the equivalent of INR 5,000,000. |
| 2025-26 | Discrepancy | `Profit and loss!E2` and Board table 1 row 2 give INR 6,250,000. Auditor table 1 row 2 gives INR 6,200,000. |

Try one file by supplying only `--financials`. The report marks each figure as `single_source`. To reproduce a different outcome, open the generated auditor document, change `0.620` to `0.625`, save, and rerun the comparison. Both periods should now agree.

## Engineering checks

```sh
python -m unittest discover -s tests -v
node --test grounding/ground-profit-loss.test.cjs
```

The Python case demonstrates cross-document reconciliation over structured tables. The JavaScript tests exercise the numeric grounding helper taken from the application. The architecture guide describes where model-based extraction and human review fit in the deployed product. Test results describe these specific behaviors. Legal applicability, extraction accuracy on arbitrary layouts, and overall compliance require separate evaluation.

[View the verified CLI example and its output](docs/example-output.md).
