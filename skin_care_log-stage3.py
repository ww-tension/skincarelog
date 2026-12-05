# === Stage 3: Хранилище в памяти ===
# Project: SkinCareLog
import uuid
from datetime import datetime


class Product:
    def __init__(self, name, product_type, opened_date, expiry_date):
        self.id = str(uuid.uuid4())
        self.name = name
        self.product_type = product_type
        self.opened_date = opened_date
        self.expiry_date = expiry_date

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "product_type": self.product_type,
            "opened_date": self.opened_date,
            "expiry_date": self.expiry_date,
        }

    def __repr__(self):
        return f"Product(id={self.id}, name={self.name!r}, product_type={self.product_type!r})"


class ProductStore:
    def __init__(self):
        self._products = {}

    def add_product(self, name, product_type, opened_date, expiry_date):
        if not name:
            raise ValueError("Product name must not be empty")
        if not opened_date:
            raise ValueError("opened_date is required")
        if not expiry_date:
            raise ValueError("expiry_date is required")
        product = Product(name, product_type, opened_date, expiry_date)
        self._products[product.id] = product
        return product

    def get_product(self, product_id):
        if product_id not in self._products:
            raise KeyError(f"Product with id {product_id!r} not found")
        return self._products[product_id]

    def list_products(self):
        return list(self._products.values())

    def clear(self):
        self._products.clear()


if __name__ == "__main__":
    store = ProductStore()
    p1 = store.add_product("CeraVe Cleanser", "cleanser",
                           "2024-01-01", "2025-01-01")
    p2 = store.add_product("Hyaluronic Serum", "serum",
                           "2024-02-01", "2025-02-01")
    print("Added:", p1.id, p2.id)
    print("Count:", len(store.list_products()))
    print("First:", store.get_product(p1.id).name)
    print("Expired?", datetime.now().date() >
          datetime.strptime("2025-01-01", "%Y-%m-%d").date())
    try:
        store.get_product("missing")
    except KeyError as exc:
        print("Handled:", exc)
