# === Stage 43: Миграции схемы ===
# Project: SkinCareLog
from datetime import date


def v1_to_v2(records):
    """Add a 'batch' field to each product record."""
    migrated = []
    for record in records:
        new_record = dict(record)
        new_record["batch"] = record.get("batch", "")
        migrated.append(new_record)
    return migrated


def v2_to_v3(records):
    """Normalize the 'type' field to a canonical set of values."""
    canonical_types = {
        "serum": "serum",
        "cream": "cream",
        "cleanser": "cleanser",
        "moisturizer": "moisturizer",
        "toner": "toner",
    }
    migrated = []
    for record in records:
        new_record = dict(record)
        original_type = record.get("type", "").lower()
        new_record["type"] = canonical_types.get(original_type, "other")
        migrated.append(new_record)
    return migrated


def v3_to_v4(records):
    """Add a 'storage_condition' field to each product record."""
    migrated = []
    for record in records:
        new_record = dict(record)
        new_record["storage_condition"] = record.get("storage_condition", "room_temperature")
        migrated.append(new_record)
    return migrated


def v4_to_v5(records):
    """Add a 'supplier' field to each product record."""
    migrated = []
    for record in records:
        new_record = dict(record)
        new_record["supplier"] = record.get("supplier", "")
        migrated.append(new_record)
    return migrated


def v5_to_v6(records):
    """Add a 'price' field to each product record."""
    migrated = []
    for record in records:
        new_record = dict(record)
        new_record["price"] = record.get("price", 0.0)
        migrated.append(new_record)
    return migrated


def migrate_schema(records, target_version):
    """Migrate records to the target schema version.

    Args:
        records: A list of product records.
        target_version: The target schema version (integer).

    Returns:
        A list of migrated product records.
    """
    if target_version < 1:
        raise ValueError("Target version must be at least 1")

    migrated = records
    current_version = 1

    while current_version < target_version:
        if current_version == 1:
            migrated = v1_to_v2(migrated)
        elif current_version == 2:
            migrated = v2_to_v3(migrated)
        elif current_version == 3:
            migrated = v3_to_v4(migrated)
        elif current_version == 4:
            migrated = v4_to_v5(migrated)
        elif current_version == 5:
            migrated = v5_to_v6(migrated)
        else:
            raise ValueError(f"Migration to version {current_version} not implemented")
        current_version += 1

    return migrated
