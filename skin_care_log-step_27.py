# === Stage 27: Срок годности ===
# Project: SkinCareLog
from datetime import date


def find_expiring_products(products, target_date=None):
    """Return products whose expiration date has arrived or will arrive soon.

    A product is considered expiring if its expiration date is on or before
    the target date. If target_date is None, the current date is used.
    """
    if target_date is None:
        target_date = date.today()

    expiring = []
    for product in products:
        expiration = product.get("expiration_date")
        if expiration and expiration <= target_date:
            expiring.append(product)
    return expiring


def format_expiration_report(expiring_products, target_date=None):
    """Build a human-readable text report of expiring products."""
    if target_date is None:
        target_date = date.today()

    lines = []
    lines.append("Products expiring on or before {}".format(target_date))
    lines.append("=" * 40)
    if not expiring_products:
        lines.append("No products are expiring.")
    else:
        for product in expiring_products:
            name = product.get("name", "Unknown")
            product_type = product.get("type", "Unknown")
            expiration = product.get("expiration_date")
            lines.append("{} ({}) expires: {}".format(name, product_type, expiration))
    return "\n".join(lines)


if __name__ == "__main__":
    demo_products = [
        {"name": "Moisturizer A", "type": "cream", "opened": date(2023, 1, 1), "expiration_date": date(2024, 6, 15)},
        {"name": "Serum B", "type": "serum", "opened": date(2023, 5, 10), "expiration_date": date(2025, 1, 1)},
        {"name": "Cleanser C", "type": "cleanser", "opened": date(2022, 11, 5), "expiration_date": date(2023, 3, 20)},
    ]

    report = format_expiration_report(find_expiring_products(demo_products))
    print(report)
