from collections import defaultdict
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
import re

HEADERS = ("Metric", "Period", "Currency", "Unit", "Amount")
SCALES = {"rupees": 1, "thousand": 1_000, "lakh": 100_000, "crore": 10_000_000}


@dataclass(frozen=True)
class Fact:
    metric: str
    period: str
    currency: str
    source: str
    location: str
    reported: str
    unit: str
    amount: Decimal


def fact_from_row(values, source, location):
    metric, period, currency, unit, reported = (str(v).strip() if v is not None else "" for v in values)
    if not metric or not re.fullmatch(r"\d{4}-\d{2}", period):
        raise ValueError(f"{location}: missing metric or invalid financial year")
    year, end = period.split("-")
    if int(end) != (int(year) + 1) % 100:
        raise ValueError(f"{location}: inconsistent financial year")
    if currency != "INR" or unit not in SCALES:
        raise ValueError(f"{location}: unsupported currency or unit")
    if not re.fullmatch(r"[+-]?\d{1,18}(?:\.\d{1,8})?", reported):
        raise ValueError(f"{location}: expected a plain decimal amount")
    try:
        amount = Decimal(reported) * SCALES[unit]
    except InvalidOperation as exc:
        raise ValueError(f"{location}: invalid amount") from exc
    return Fact(metric, period, currency, source, location, reported, unit, amount)


def reconcile(facts, sources):
    grouped = defaultdict(list)
    for fact in facts:
        grouped[(fact.metric, fact.period, fact.currency)].append(fact)
    findings = []
    for (metric, period, currency), rows in sorted(grouped.items()):
        present = {r.source for r in rows}
        missing = sorted(set(sources) - present)
        amounts = {r.amount for r in rows}
        if len(present) != len(rows):
            status = "ambiguous"
        elif len(amounts) > 1:
            status = "discrepancy"
        elif len(present) == 1:
            status = "single_source"
        elif missing:
            status = "partial_agreement"
        else:
            status = "agreement"
        findings.append({
            "metric": metric, "period": period, "currency": currency, "status": status,
            "missing_from_supplied_documents": missing,
            "evidence": [{"source": r.source, "location": r.location, "reported": r.reported,
                          "unit": r.unit, "amount_in_rupees": format(r.amount, "f")} for r in rows],
        })
    return findings
