# === Stage 11: Теги ===
# Project: SkinCareLog
from datetime import date


class Tag:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Tag({self.name!r})"

    def __eq__(self, other):
        return isinstance(other, Tag) and self.name == other.name

    def __hash__(self):
        return hash(self.name)


def add_tag(product, tag_name):
    tag = Tag(tag_name)
    if tag not in product.tags:
        product.tags.append(tag)
    return tag


def remove_tag(product, tag_name):
    tag = Tag(tag_name)
    if tag in product.tags:
        product.tags.remove(tag)
        return True
    return False


def search_by_tag(tags, tag_name):
    tag = Tag(tag_name)
    return [t for t in tags if t == tag]


class Product:
    def __init__(self, name, tag_name, tag_type, opened_date, expiry_date):
        self.name = name
        self.tag_name = tag_name
        self.tag_type = tag_type
        self.opened_date = opened_date
        self.expiry_date = expiry_date
        self.tags = []


if __name__ == "__main__":
    product = Product("Serum", "Vitamin", "Ingredient", date(2024, 1, 1), date(2025, 1, 1))
    add_tag(product, "Vitamin")
    print(product.tags)
    remove_tag(product, "Vitamin")
    print(product.tags)
    print(search_by_tag(product.tags, "Vitamin"))
