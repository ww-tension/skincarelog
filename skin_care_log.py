# === Stage 1: Каркас модуля ===
# Project: SkinCareLog
from dataclasses import dataclass
from datetime import date


@dataclass
class Product:
    name: str
    type: str
    opened_date: date
    expiry_date: date

    def status(self) -> str:
        if self.expiry_date < date.today():
            return "expired"
        if self.expiry_date - date.today().days < 30:
            return "expiring soon"
        return "ok"


def demo_products() -> list[Product]:
    return [
        Product("Hydrating Cream", "moisturizer", date(2025, 1, 10), date(2026, 1, 10)),
        Product("Vitamin C Serum", "serum", date(2024, 11, 5), date(2025, 2, 5)),
        Product("Sunscreen SPF 30", "sunscreen", date(2025, 3, 1), date(2026, 3, 1)),
    ]


def main() -> None:
    print("SkinCareLog - skincare diary")
    for product in demo_products():
        print(f"  - {product.name} ({product.type}): {product.status()}")


if __name__ == "__main__":
    main()
