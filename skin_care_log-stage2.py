# === Stage 2: Проверка полей ===
# Project: SkinCareLog
import datetime


def normalize_input(raw, field_name, valid_types=None):
    """Normalize a raw user input into a clean string value."""
    value = raw.strip()
    if not value:
        return ""
    result = ""
    for ch in value:
        if ch.isalnum():
            result += ch
        else:
            result += " "
    return result.title()


def normalize_date(raw, field_name, default=None):
    """Normalize a date input to a date object or return default."""
    if not raw or raw.strip().lower() in ("", "none", "n/a", "-"):
        return default
    text = raw.strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(
        f"Invalid date format for {field_name}. Use YYYY-MM-DD, DD.MM.YYYY, or MM/DD/YYYY."
    )


VALID_SKIN_CARE_TYPES = (
    "Cleanser",
    "Toner",
    "Serum",
    "Moisturizer",
    "Sunscreen",
    "Exfoliant",
    "Mask",
    "Oil",
    "Essence",
    "Eye Care",
)


def validate_skincare_type(raw, field_name="type"):
    """Validate and normalize a skincare type, returning an error message on failure."""
    normalized = normalize_input(raw, field_name).lower()
    if not normalized:
        return f"{field_name} cannot be empty."
    if normalized not in VALID_SKIN_CARE_TYPES:
        return (
            f"Invalid {field_name}. Choose one of: "
            + ", ".join(VALID_SKIN_CARE_TYPES)
        )
    return normalized


def validate_product_name(raw, field_name="name", min_length=1, max_length=100):
    """Validate a product name, returning an error message on failure."""
    normalized = normalize_input(raw, field_name)
    if not normalized:
        return f"{field_name} cannot be empty."
    if len(normalized) < min_length:
        return f"{field_name} must be at least {min_length} character(s)."
    if len(normalized) > max_length:
        return f"{field_name} must be at most {max_length} character(s)."
    return normalized


def validate_expiration_date(raw, field_name="expiration_date", min_days=0):
    """Validate an expiration date, ensuring it is not too far in the past."""
    today = datetime.date.today()
    parsed = normalize_date(raw, field_name, default=None)
    if parsed is None:
        return f"{field_name} cannot be empty."
    if parsed < today:
        return f"{field_name} cannot be in the past."
    delta = (parsed - today).days
    if delta < min_days:
        return f"{field_name} must be at least {min_days} day(s) away."
    return parsed


def validate_opened_date(raw, field_name="opened_date", min_days=0):
    """Validate an opened date, ensuring it is not too far in the future."""
    today = datetime.date.today()
    parsed = normalize_date(raw, field_name, default=None)
    if parsed is None:
        return f"{field_name} cannot be empty."
    if parsed > today:
        return f"{field_name} cannot be in the future."
    delta = (today - parsed).days
    if delta < min_days:
        return f"{field_name} must be at least {min_days} day(s) ago."
    return parsed


def validate_skincare_entity(data):
    """
    Validate a skincare entity dict.
    Returns a tuple (is_valid, error_message).
    Expects keys: name, type, opened_date, expiration_date.
    """
    name = validate_product_name(data.get("name"), field_name="name")
    if not name:
        return False, "Product name is required."

    type_value = validate_skincare_type(data.get("type"))
    if not type_value:
        return False, "Product type is required."

    opened = validate_opened_date(data.get("opened_date"))
    if not opened:
        return False, "Opened date is required."

    expiration = validate_expiration_date(data.get("expiration_date"))
    if not expiration:
        return False, "Expiration date is required."

    if expiration < opened:
        return False, "Expiration date must be on or after the opened date."

    return True, None
