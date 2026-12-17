# === Stage 21: Просмотр истории ===
# Project: SkinCareLog
from datetime import date


class ProductRecord:
    """Compact view of a single skincare product entry."""

    def __init__(self, name, product_type, opened_on, expiry_date):
        self.name = name
        self.product_type = product_type
        self.opened_on = opened_on
        self.expiry_date = expiry_date

    def age_days(self):
        if self.opened_on is None:
            return None
        return (self.opened_on - self.expiry_date).days

    def status(self):
        if self.opened_on is None:
            return "not opened"
        if self.expiry_date < self.opened_on:
            return "expired"
        remaining = (self.expiry_date - self.opened_on).days
        if remaining <= 30:
            return "use soon"
        return "ok"

    def compact_line(self):
        status = self.status()
        age = f"{self.age_days()} days" if self.age_days() is not None else "-"
        return f"{self.name} | {self.product_type} | {age} | {status}"

    def __str__(self):
        return self.compact_line()


def render_history(records):
    if not records:
        return "No product entries yet."
    lines = [f"{len(records)} product(s):"]
    for entry in records:
        lines.append(f"  {entry.compact_line()}")
    return "\n".join(lines)
