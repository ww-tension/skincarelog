# === Stage 39: Импорт из CSV ===
# Project: SkinCareLog
import csv
from io import StringIO


def _normalize_header(field):
    return field.strip().lower()


def _coerce_date(value):
    value = value.strip()
    if not value:
        return None
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%d.%m.%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    return None


def import_from_csv(text, delimiter=","):
    reader = csv.reader(StringIO(text), delimiter=delimiter)
    rows = list(reader)
    if not rows:
        return []

    raw_headers = rows[0]
    header_map = {
        _normalize_header(h): i for i, h in enumerate(raw_headers)
    }

    product_fields = ["name", "type", "opened", "expires"]
    if not any(field in header_map for field in product_fields):
        raise ValueError("CSV header does not contain expected product fields")

    required = {
        "name": header_map["name"],
        "type": header_map["type"],
        "opened": header_map["opened"],
        "expires": header_map["expires"],
    }

    products = []
    for row in rows[1:]:
        if not row or all(cell.strip() == "" for cell in row):
            continue
        if len(row) <= max(required.values()):
            continue

        name = row[required["name"]].strip()
        if not name:
            continue
        products.append(
            Product(
                name=name,
                category=row[required["type"]].strip(),
                opened=_coerce_date(row[required["opened"]]),
                expires=_coerce_date(row[required["expires"]]),
            )
        )
    return products
