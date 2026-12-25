# === Stage 32: Ключевые метрики ===
# Project: SkinCareLog
from datetime import date


def _as_date(value):
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        return date.fromisoformat(value.strip())
    return None


def _as_int(value, default=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def compute_metrics(uses):
    if not uses:
        return {
            "total_applications": 0,
            "active_products": 0,
            "expired_products": 0,
            "average_applications_per_product": 0,
            "most_used_product": None,
            "products_needing_replacement": [],
        }

    total_applications = 0
    active_products = 0
    expired_products = 0
    applications_by_product = {}
    products_needing_replacement = []

    for use in uses:
        product_name = use.get("product_name")
        if not product_name:
            continue

        applications_by_product[product_name] = \
            applications_by_product.get(product_name, 0) + 1

        opened = _as_date(use.get("opened_date"))
        expiry = _as_date(use.get("expiry_date"))
        if opened and expiry and expiry < opened:
            expired_products += 1
        elif opened and expiry and expiry > date.today():
            active_products += 1

        remaining_days = None
        if opened and expiry:
            remaining_days = (expiry - opened).days
        if remaining_days is not None and 0 < remaining_days <= 30:
            products_needing_replacement.append(product_name)

    total_products = len(applications_by_product)
    average = round(
        total_applications / total_products, 2
    ) if total_products else 0

    most_used = None
    most_used_count = -1
    for name, count in applications_by_product.items():
        if count > most_used_count:
            most_used = name
            most_used_count = count

    return {
        "total_applications": total_applications,
        "active_products": active_products,
        "expired_products": expired_products,
        "average_applications_per_product": average,
        "most_used_product": most_used,
        "products_needing_replacement": sorted(products_needing_replacement),
    }


def print_metrics(metrics):
    print("SkinCareLog Project Metrics")
    print("===========================")
    print(f"Total applications .... {metrics['total_applications']}")
    print(f"Active products ....... {metrics['active_products']}")
    print(f"Expired products ...... {metrics['expired_products']}")
    print(f"Avg per product ....... {metrics['average_applications_per_product']}")
    print(f"Most used product ..... {metrics['most_used_product']}")
    if metrics["products_needing_replacement"]:
        print("Replace soon ......... ", ", ".join(
            metrics["products_needing_replacement"]
        ))
    else:
        print("Replace soon ......... none")
    print("===========================")
