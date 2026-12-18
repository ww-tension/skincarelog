# === Stage 24: Месячный отчёт ===
# Project: SkinCareLog
from datetime import datetime, timedelta
from collections import defaultdict


def _parse_date(value):
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d.%m.%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Unrecognized date format: {value!r}")


def summarize_month(applies, month):
    """Return aggregate statistics for a given month."""
    month = _parse_date(month)
    records = [
        a for a in applies
        if a.get("date").startswith(month.strftime("%Y-%m-%d"))
    ]
    total_applications = len(records)
    by_product = defaultdict(int)
    for record in records:
        by_product[record.get("product", "unknown")] += 1
    by_reaction = defaultdict(int)
    for record in records:
        reaction = record.get("reaction", "none")
        by_reaction[reaction] += 1
    return {
        "month": month,
        "total_applications": total_applications,
        "by_product": dict(by_product),
        "by_reaction": dict(by_reaction),
    }


def compare_with_previous_month(current_summary, applies, current_month):
    """Compare the current month summary with the previous month."""
    current_month = _parse_date(current_month)
    previous_month = current_month - timedelta(days=1)
    while previous_month.month == current_month.month:
        previous_month -= timedelta(days=1)

    previous_summary = summarize_month(applies, previous_month)

    def _safe_lookup(mapping, key):
        return mapping.get(key, 0)

    current_total = _safe_lookup(current_summary, "total_applications")
    previous_total = _safe_lookup(previous_summary, "total_applications")
    change = current_total - previous_total
    percent_change = (
        (change / previous_total * 100) if previous_total else 0.0
    )

    result = {
        "current_month": current_summary,
        "previous_month": previous_summary,
        "total_change": change,
        "percent_change": round(percent_change, 1),
    }
    return result


def most_used_products(current_summary, limit=5):
    """Return the most frequently used products during the month."""
    by_product = current_summary.get("by_product", {})
    return sorted(by_product.items(), key=lambda item: item[1], reverse=True)[:limit]


def dominant_reaction(current_summary):
    """Identify the most common skin reaction recorded during the month."""
    by_reaction = current_summary.get("by_reaction", {})
    return max(by_reaction.items(), key=lambda item: item[1])[0] if by_reaction else "none"
