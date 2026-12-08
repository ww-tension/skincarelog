# === Stage 8: Фильтрация записей ===
# Project: SkinCareLog
from datetime import date


def filter_by_type(records, product_type):
    return [
        record for record in records
        if record.get("type") == product_type
    ]


def filter_by_date_range(records, start_date, end_date):
    return [
        record for record in records
        if start_date <= record.get("opened_date") <= end_date
    ]


def filter_by_type_and_date_range(records, product_type, start_date, end_date):
    return filter_by_type(
        filter_by_date_range(records, start_date, end_date),
        product_type,
    )
