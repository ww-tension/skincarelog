# === Stage 6: Связи между сущностями ===
# Project: SkinCareLog
from datetime import date


class SkincareEntity:
    def __init__(self, name):
        self.name = name
        self._applications = []

    def add_application(self, application):
        self._applications.append(application)

    def get_applications(self):
        return list(self._applications)


def validate_application(app):
    if app is None:
        return False
    if not isinstance(app, dict):
        return False
    if not app.get("product_id"):
        return False
    if not app.get("date"):
        return False
    return True


def get_applications_for_product(product, applications):
    product_id = product.get("id")
    if not product_id:
        raise ValueError("Product must have an id")

    result = []
    for app in applications:
        if not validate_application(app):
            continue
        if app.get("product_id") == product_id:
            result.append(app)
    return result


def check_integrity(product, applications):
    product_id = product.get("id")
    if not product_id:
        return {"valid": False, "reason": "Product has no id"}

    total = len(applications)
    matched = len(get_applications_for_product(product, applications))
    orphaned = [app for app in applications if not validate_application(app)]

    return {
        "valid": matched > 0,
        "product_id": product_id,
        "matched": matched,
        "total": total,
        "orphaned": len(orphaned),
    }


if __name__ == "__main__":
    sample_product = {"id": "SKU001", "name": "Moisturizer"}
    sample_applications = [
        {"product_id": "SKU001", "date": "2024-01-15"},
        {"product_id": "SKU002", "date": "2024-01-16"},
        {"product_id": "SKU001", "date": "2024-02-01"},
        {"product_id": "SKU001", "date": ""},
    ]

    applications = get_applications_for_product(sample_product, sample_applications)
    for app in applications:
        print(app)

    integrity = check_integrity(sample_product, sample_applications)
    print(integrity)
