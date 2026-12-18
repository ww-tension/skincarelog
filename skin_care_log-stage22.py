# === Stage 22: Общая сводка ===
# Project: SkinCareLog
from collections import Counter


def summarize_products(products):
    """Return a summary of all products: total count, distribution by type,
    and the most recent records (by open date).

    Args:
        products: iterable of product dicts with keys 'name', 'type',
                  'opened' (date string), and optionally 'expiry'.

    Returns:
        dict with keys 'total', 'by_type', and 'latest' (list of records).
    """
    total = len(products)
    by_type = Counter(p.get("type", "unknown") for p in products)
    latest = sorted(products, key=lambda p: p.get("opened", ""), reverse=True)
    return {"total": total, "by_type": dict(by_type), "latest": latest}
