"""Aggregate sales CSV data using decimal arithmetic."""
import csv
import io
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation

def analyze(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Provide CSV data.")
    reader = csv.DictReader(io.StringIO(text.strip()))
    required = {"date", "category", "revenue", "cost"}
    if not required.issubset(reader.fieldnames or []):
        raise ValueError("Required columns are date, category, revenue, cost.")
    categories, months = defaultdict(lambda: Decimal(0)), defaultdict(lambda: Decimal(0))
    revenue = cost = Decimal(0)
    count = 0
    for line, row in enumerate(reader, 2):
        try:
            day = date.fromisoformat(row["date"].strip())
            category = row["category"].strip()
            r, c = Decimal(row["revenue"]), Decimal(row["cost"])
            if not category or not r.is_finite() or not c.is_finite() or r < 0 or c < 0 or r > 10**12 or c > 10**12:
                raise ValueError()
        except (ValueError, TypeError, AttributeError, InvalidOperation):
            raise ValueError(f"Invalid data at row {line}. Use ISO dates and nonnegative amounts.")
        revenue += r
        cost += c
        categories[category] += r
        months[day.strftime("%Y-%m")] += r
        count += 1
    if not count:
        raise ValueError("CSV has no data rows.")
    money = lambda n: str(n.quantize(Decimal("0.01")))
    return {"rows": count, "revenue": money(revenue), "cost": money(cost),
            "profit": money(revenue-cost), "margin_percent": round(float((revenue-cost)/revenue*100), 2) if revenue else None,
            "categories": [{"name": k, "revenue": money(v)} for k,v in sorted(categories.items(), key=lambda x: -x[1])],
            "months": [{"name": k, "revenue": money(v)} for k,v in sorted(months.items())]}
