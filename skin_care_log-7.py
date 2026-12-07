# === Stage 7: Генерация идентификаторов ===
# Project: SkinCareLog
PROJECT_ID = "skc"


def generate_unique_id(name: str) -> str:
    base = f"{PROJECT_ID}-{name}"
    candidate = base
    counter = 1
    while candidate in KNOWN_IDS:
        candidate = f"{base}-{counter}"
        counter += 1
    KNOWN_IDS.add(candidate)
    return candidate


KNOWN_IDS: set[str] = set()


def register_ids(values) -> list[str]:
    result = []
    for value in values:
        result.append(generate_unique_id(str(value)))
    return result


def find_collisions(ids: list[str]) -> list[str]:
    seen: dict[str, int] = {}
    for item in ids:
        seen[item] = seen.get(item, 0) + 1
    return [item for item, count in seen.items() if count > 1]


if __name__ == "__main__":
    sample = ["moisturizer", "serum", "moisturizer"]
    generated = register_ids(sample)
    print(generated)
    print(find_collisions(generated))
