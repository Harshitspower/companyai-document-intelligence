# Review guide

## Accepted evidence

The offline example reads visible worksheets and top-level Word tables whose header row has exactly five columns in this order.

| Metric | Period | Currency | Unit | Amount |
| --- | --- | --- | --- | --- |
| Profit after tax | 2025-26 | INR | lakh | 62.5 |

Use the same metric label in each document and a consecutive financial year in `YYYY-YY` form. Supported units are `rupees`, `thousand`, `lakh` and `crore`. Use plain decimal amounts or numeric Excel cells. Blank amounts, formulas, and unsupported units need review. Put one company's documents in each run. This deliberately narrow format makes each comparison reproducible.

The CLI accepts one workbook, one Board's Report and one Auditor's Report, in any combination. It uses the source role and filename to identify each input. Each finding includes the original amount, unit, normalized INR amount, and a cell address or table location. A worksheet row or Word table must supply the metric and period together.

## Interpret a finding

| Status | Meaning |
| --- | --- |
| `agreement` | All supplied documents contain one fact each and their normalized amounts match. |
| `partial_agreement` | At least two documents agree and another supplied document omits that fact. |
| `discrepancy` | Two or more supplied documents report different normalized amounts. Inspect each cited location and consider rounding or reporting basis. |
| `single_source` | Only one source reports the fact. |
| `ambiguous` | A document reports the same metric and period more than once. Resolve which entry to use before comparing. |

Comparison uses decimal arithmetic and exact equality. The sample covers two periods and one company; it does not infer reporting basis, audit materiality, or statutory compliance. A discrepancy is a request for review. The reviewer determines whether the documents need correction.

For a complete run the CLI writes JSON to standard output and exits with status zero, including when it finds a discrepancy. An unreadable file or unsupported table produces a diagnostic and exit code 2. Use the generated case for public examples.
