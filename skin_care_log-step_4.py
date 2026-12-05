# === Stage 4: Редактирование записей ===
# Project: SkinCareLog
EDITABLE_SKIN_FIELD = {"name", "opened_at", "expiry"}


def edit_product(product, changes):
    if product is None:
        raise ValueError("product_not_found")

    if not isinstance(changes, dict):
        raise TypeError("changes_must_be_dict")

    allowed_changes = {key: value for key, value in changes.items() if key in EDITABLE_SKIN_FIELD}
    unknown_keys = set(changes) - EDITABLE_SKIN_FIELD
    if unknown_keys:
        raise ValueError("field_not_allowed", sorted(unknown_keys))

    if not allowed_changes:
        raise ValueError("no_changes")

    if "name" in allowed_changes:
        if not isinstance(allowed_changes["name"], str):
            raise TypeError("name_must_be_string")
        if not allowed_changes["name"].strip():
            raise ValueError("name_empty")
        product["name"] = allowed_changes["name"].strip()

    if "opened_at" in allowed_changes:
        product["opened_at"] = _parse_date(allowed_changes["opened_at"], "opened_at")

    if "expiry" in allowed_changes:
        product["expiry"] = _parse_date(allowed_changes["expiry"], "expiry")

    return product


def _parse_date(value, field):
    if not isinstance(value, str):
        raise TypeError(f"{field}_must_be_string")
    try:
        return (
            int(value[:4]),
            int(value[5:7]),
            int(value[8:10]),
        )
    except (ValueError, IndexError):
        raise ValueError(f"{field}_invalid_format")
