# === Stage 37: Импорт из JSON ===
# Project: SkinCareLog
import json


class ImportReport:
    def __init__(self):
        self.accepted = 0
        self.rejected = 0
        self.rejections = []

    def accept(self):
        self.accepted += 1

    def reject(self, message):
        self.rejected += 1
        self.rejections.append(message)

    def summary(self):
        return {
            "accepted": self.accepted,
            "rejected": self.rejected,
            "rejections": self.rejections,
        }


def _validate_entry(entry):
    errors = []

    if not isinstance(entry, dict):
        return ["entry must be a mapping"]

    name = entry.get("name")
    if not isinstance(name, str) or not name.strip():
        errors.append("missing or invalid name")

    product_type = entry.get("product_type")
    if product_type not in ("cleanser", "toner", "serum", "moisturizer", "sunscreen"):
        errors.append("invalid product_type")

    opened_at = entry.get("opened_at")
    if not isinstance(opened_at, str):
        errors.append("opened_at must be a string")

    expiry_date = entry.get("expiry_date")
    if not isinstance(expiry_date, str):
        errors.append("expiry_date must be a string")

    return errors


def import_from_json(json_string):
    report = ImportReport()

    try:
        data = json.loads(json_string)
    except json.JSONDecodeError as exc:
        report.reject(f"invalid json: {exc}")
        return report.summary()

    if not isinstance(data, list):
        report.reject("expected a list of entries")
        return report.summary()

    for index, entry in enumerate(data):
        errors = _validate_entry(entry)
        if errors:
            report.reject(f"entry {index}: {'; '.join(errors)}")
        else:
            report.accept()

    return report.summary()
