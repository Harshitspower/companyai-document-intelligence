# How the system processes evidence

## CompanyAI document review

The document service accepts financial statements, Board's Reports and Auditor's Reports. A reviewer can submit a single document or combine documents in one checklist review.

```mermaid
flowchart LR
    A[Documents supplied by reviewer] --> B[Upload admission and file checks]
    B --> C{Document format}
    C -->|Workbook| D[Read worksheet rows and cell values]
    C -->|Word or PDF| E[Extract document text]
    E -->|Scanned content| F[OCR when needed]
    D --> G[Combine text with document labels]
    E --> G
    F --> G
    G --> H[Model reviews supplied documents together]
    H --> I[Stream report to reviewer]
```

The Excel import route and the checklist route serve different purposes. Import needs structured values for downstream software. The checklist route combines the supplied texts and streams a narrative review. Their shared input formats do not imply identical checks.

### A safeguard for numeric imports

A model can return a plausible number which never appeared in the visible rows. The published P&L helper normalizes numeric strings, builds a set of the values present in the supplied rows and clears extracted numeric values it cannot find. Its tests cover accounting parentheses, zero, date fields and a fabricated amount. The excerpt uses the original functions with a local import for the number normalizer. [Read the code](../grounding/ground-profit-loss.cjs).

A number can occur in the wrong row or year. Membership in that set alone cannot establish what the number represents. The Python case demonstrates a complementary check using a metric, reporting period, unit and precise source location. It is an independent reference implementation.

## Regulatory retrieval

ComplyRelax also runs a retrieval system for regulatory material. Connectors discover publications, an ingestion pipeline prepares text, and the embedding and retrieval services support search over that collection. Discovery and document review have different purposes and may run at different times.

```mermaid
flowchart LR
    S[Official sources] --> C[Source connectors]
    C --> Q[Queued ingestion]
    Q --> T[Extract and split text]
    T --> E[Create embeddings]
    E --> V[(Vector index)]
    U[Retrieval request] --> R[Retrieval service]
    V --> R
    R --> P[Ranked source passages]
```

Reviewers can evaluate retrieval by checking the relevance and date of a returned source, then checking whether its text supports the claim. A relevant document title alone cannot establish legal applicability. The diagrams summarize application components observed in December 2026. They omit operational configuration.
