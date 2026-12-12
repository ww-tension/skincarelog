# === Stage 12: Группировка ===
# Project: SkinCareLog
from collections import Counter


def group_by_type(products):
    grouped = {}
    for product in products:
        product_type = product.get("type")
        grouped.setdefault(product_type, []).append(product)
    return grouped


def count_by_type(products):
    return Counter(product.get("type") for product in products)


def summary(products):
    counts = count_by_type(products)
    total = len(products)
    print(f"Total products: {total}")
    for product_type, count in sorted(counts.items()):
        print(f"  {product_type}: {count}")
    return counts
