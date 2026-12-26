# === Stage 33: Активность по дням недели ===
# Project: SkinCareLog
from collections import Counter


def activity_map_by_weekday(uses):
    """Return a text map of how many applications happened on each weekday.

    Accepts an iterable of application records. Each record must expose a
    ``weekday`` attribute (an int 0-6, Monday-Sunday) or a ``day`` attribute
    that is a strftime-style ``%a``/``%A`` string. The output lines are
    ordered Monday through Sunday and pad each count to a fixed width.

    Records that lack usable weekday information are skipped silently.
    """
    counts = Counter()
    for use in uses:
        try:
            if isinstance(use, dict):
                raw = use.get("weekday", use.get("day"))
            else:
                raw = getattr(use, "weekday", None) or getattr(use, "day", None)
        except Exception:
            continue

        if raw is None:
            continue

        if isinstance(raw, str):
            key = raw.strip().lower().capitalize()
        else:
            try:
                key = _weekdays[raw]
            except KeyError:
                continue

        if key in _weekdays:
            counts[key] += 1

    lines = []
    for day in _weekdays:
        lines.append(f"{day:<10} {counts.get(day, 0):>3}x")
    return "\n".join(lines)


_weekdays = {
    0: "Monday",
    1: "Tuesday",
    2: "Wednesday",
    3: "Thursday",
    4: "Friday",
    5: "Saturday",
    6: "Sunday",
    "monday": "Monday",
    "tuesday": "Tuesday",
    "wednesday": "Wednesday",
    "thursday": "Thursday",
    "friday": "Friday",
    "saturday": "Saturday",
    "sunday": "Sunday",
}
