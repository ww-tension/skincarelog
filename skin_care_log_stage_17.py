# === Stage 17: Массовое обновление ===
# Project: SkinCareLog
def preview_bulk_update(criteria, changes, items):
    """
    Preview bulk update of selected skincare products by criteria.
    criteria: dict with keys 'name', 'type', 'opened', 'expiry'
    changes:  dict of field -> new value
    items:    list of product dicts
    Returns tuple (matched, preview, unmatched_count)
    """
    matched = []
    for item in items:
        if _matches(item, criteria):
            matched.append(_apply(item, changes))
    unmatched = len(items) - len(matched)
    return matched, matched, unmatched


def _matches(item, criteria):
    for key, value in criteria.items():
        if item.get(key) != value:
            return False
    return True


def _apply(item, changes):
    updated = dict(item)
    for key, value in changes.items():
        updated[key] = value
    return updated


def render_preview(matched, unmatched_count):
    """Render a readable preview of the planned bulk update."""
    lines = []
    lines.append("Bulk update preview:")
    lines.append(f"Products to update: {len(matched)}")
    lines.append(f"Unmatched products: {unmatched_count}")
    lines.append("")
    for idx, item in enumerate(matched, start=1):
        lines.append(f"  {idx}. {item.get('name')} ({item.get('type')})")
        for key, value in item.items():
            if key in ('name', 'type'):
                continue
            lines.append(f"       {key}: {value}")
    lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    products = [
        {"name": "Cleanser A", "type": "cleanser", "opened": "2024-01-01", "expiry": "2025-01-01"},
        {"name": "Cleanser B", "type": "cleanser", "opened": "2024-02-01", "expiry": "2025-02-01"},
        {"name": "Serum C", "type": "serum", "opened": "2024-03-01", "expiry": "2025-03-01"},
    ]

    criteria = {"type": "cleanser"}
    changes = {"name": "Cleanser A (v2)", "opened": "2025-05-01", "expiry": "2026-05-01"}

    preview = render_preview(*preview_bulk_update(criteria, changes, products))
    print(preview)
