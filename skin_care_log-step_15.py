# === Stage 15: Поиск дубликатов ===
# Project: SkinCareLog
def normalize_name(value):
    text = (value or "").strip()
    text = text.strip(" .,-_")
    parts = text.split()
    parts = [part for part in parts if part]
    return " ".join(parts).lower()


def normalize_date(value):
    text = (value or "").strip()
    if not text:
        return ""
    variants = [
        text,
        text.replace(".", "/"),
        text.replace(" г.", ""),
        text.replace(" года", ""),
        text.replace("г.", ""),
        text.replace("й", "и"),
    ]
    for variant in variants:
        cleaned = "".join(ch for ch in variant if ch.isdigit() or ch in "-/./")
        if cleaned.isdigit():
            return cleaned
    return ""


def normalize_type(value):
    text = (value or "").strip().lower()
    aliases = {
        "крем": "cream",
        "гель": "gel",
        "тоник": "toner",
        "сыворотка": "serum",
        "масло": "oil",
        "маска": "mask",
        "спрей": "spray",
        "пенка": "foam",
        "эмульсия": "emulsion",
        "лосьон": "lotion",
    }
    return aliases.get(text, text)


def normalize_expiration(value):
    text = (value or "").strip()
    if not text:
        return ""
    digits = "".join(ch for ch in text if ch.isdigit())
    if digits:
        return digits
    return ""


def normalize_product(product):
    if not product:
        return None
    normalized = {
        "name": normalize_name(product.get("name")),
        "type": normalize_type(product.get("type")),
        "opened": normalize_date(product.get("opened")),
        "expiration": normalize_expiration(product.get("expiration")),
    }
    return normalized


def find_duplicate_products(products):
    if not products:
        return []
    normalized_list = [normalize_product(product) for product in products]
    normalized_list = [item for item in normalized_list if item]
    seen = {}
    for item in normalized_list:
        key = (item["name"], item["type"], item["opened"], item["expiration"])
        if key not in seen:
            seen[key] = []
        seen[key].append(item)
    duplicates = [group for group in seen.values() if len(group) > 1]
    return duplicates
