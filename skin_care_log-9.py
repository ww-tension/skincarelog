# === Stage 9: Сортировка записей ===
# Project: SkinCareLog
def sort_by_name(records, ascending=True):
    return sorted(records, key=lambda r: r["name"], reverse=not ascending)


def sort_by_created(records, ascending=True):
    return sorted(records, key=lambda r: r["created_at"], reverse=not ascending)
