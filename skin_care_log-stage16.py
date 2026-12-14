# === Stage 16: Слияние записей ===
# Project: SkinCareLog
def merge_products(products, strategy):
    """
    Merge two product records by choosing a winner for each field.
    """
    if len(products) != 2:
        raise ValueError("Exactly two products are required for merging")

    field_names = ("name", "type", "open_date", "expiry_date")
    merged = {}

    for field in field_names:
        winner = choose_field(products[0], products[1], field, strategy)
        merged[field] = winner

    return merged


def choose_field(first, second, field, strategy):
    """
    Decide which value to keep for a given field.
    """
    if strategy == "first":
        return first.get(field)
    if strategy == "second":
        return second.get(field)
    if strategy == "prefer_open":
        return prefer_open(first, second, field)
    if strategy == "prefer_expiry":
        return prefer_expiry(first, second, field)
    if strategy == "manual":
        return manual_choice(field)
    raise ValueError("Unknown merge strategy: " + str(strategy))


def prefer_open(first, second, field):
    """
    Keep the product that was opened earlier.
    """
    first_date = first.get(field)
    second_date = second.get(field)
    if first_date is None:
        return second_date
    if second_date is None:
        return first_date
    return first_date if first_date <= second_date else second_date


def prefer_expiry(first, second, field):
    """
    Keep the product with the later expiry date.
    """
    first_date = first.get(field)
    second_date = second.get(field)
    if first_date is None:
        return second_date
    if second_date is None:
        return first_date
    return first_date if first_date >= second_date else second_date


def manual_choice(field):
    """
    Prompt the user to pick a winner for the field.
    """
    print("Field: " + field)
    print("1) first")
    print("2) second")
    option = input("Choose an option: ").strip()
    if option == "1":
        return first.get(field)
    if option == "2":
        return second.get(field)
    raise ValueError("Invalid manual choice: " + str(option))
