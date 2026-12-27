# === Stage 35: Сериализация ===
# Project: SkinCareLog
import json
from datetime import date

FORMAT_VERSION = 1


class SkincareSerializer:
    @staticmethod
    def serialize_product(product):
        return {
            "version": FORMAT_VERSION,
            "type": "product",
            "name": product["name"],
            "category": product["category"],
            "opened_on": product["opened_on"].isoformat(),
            "expiry": product["expiry"].isoformat(),
        }

    @staticmethod
    def serialize_application(application):
        return {
            "version": FORMAT_VERSION,
            "type": "application",
            "product_id": application["product_id"],
            "date": application["date"].isoformat(),
            "steps": application["steps"],
            "reaction": application["reaction"],
        }

    @staticmethod
    def serialize_record(record):
        return {
            "version": FORMAT_VERSION,
            "type": "record",
            "products": [SkincareSerializer.serialize_product(p) for p in record["products"]],
            "applications": [SkincareSerializer.serialize_application(a) for a in record["applications"]],
        }

    @staticmethod
    def deserialize_record(data):
        if data.get("version") != FORMAT_VERSION:
            raise ValueError("Unsupported format version: {}".format(data.get("version")))
        products = [SkincareSerializer._deserialize_product(p) for p in data["products"]]
        applications = [SkincareSerializer._deserialize_application(a) for a in data["applications"]]
        return {"products": products, "applications": applications}

    @staticmethod
    def _deserialize_product(data):
        return {
            "name": data["name"],
            "category": data["category"],
            "opened_on": date.fromisoformat(data["opened_on"]),
            "expiry": date.fromisoformat(data["expiry"]),
        }

    @staticmethod
    def _deserialize_application(data):
        return {
            "product_id": data["product_id"],
            "date": date.fromisoformat(data["date"]),
            "steps": data["steps"],
            "reaction": data["reaction"],
        }

    @staticmethod
    def load_from_file(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def save_to_file(record, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(SkincareSerializer.serialize_record(record), f, ensure_ascii=False, indent=2)
