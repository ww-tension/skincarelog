# === Stage 34: Что требует внимания ===
# Project: SkinCareLog
from datetime import date, timedelta


class NeedsAttention:
    """Summarizes skincare records that require attention."""

    def __init__(self, products, applications):
        self.products = products
        self.applications = applications

    @property
    def expired_products(self):
        expired = []
        for product in self.products:
            if product.expiration_date and product.opened_date:
                if product.expiration_date < product.opened_date:
                    expired.append(product)
        return expired

    @property
    def stuck_applications(self):
        stuck = []
        for application in self.applications:
            if application.product and application.start_date:
                if application.end_date is None:
                    stuck.append(application)
        return stuck

    @property
    def incomplete_records(self):
        incomplete = []
        for application in self.applications:
            if not (application.product and application.start_date):
                incomplete.append(application)
        return incomplete

    def summary(self):
        lines = []
        lines.append("Records requiring attention:")
        lines.append("")
        lines.append(f"Expired products: {len(self.expired_products)}")
        for product in self.expired_products:
            lines.append(f"  - {product.name} (opened {product.opened_date})")
        lines.append("")
        lines.append(f"Stuck applications: {len(self.stuck_applications)}")
        for application in self.stuck_applications:
            lines.append(f"  - {application.product.name} (since {application.start_date})")
        lines.append("")
        lines.append(f"Incomplete records: {len(self.incomplete_records)}")
        for application in self.incomplete_records:
            missing = []
            if not application.product:
                missing.append("product")
            if not application.start_date:
                missing.append("start date")
            lines.append(f"  - missing {', '.join(missing)}")
        return "\n".join(lines)


class Product:
    def __init__(self, name, product_type, opened_date, expiration_date):
        self.name = name
        self.type = product_type
        self.opened_date = opened_date
        self.expiration_date = expiration_date


class Application:
    def __init__(self, product, start_date, end_date):
        self.product = product
        self.start_date = start_date
        self.end_date = end_date
