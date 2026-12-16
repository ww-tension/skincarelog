# === Stage 20: Смена статуса ===
# Project: SkinCareLog
ALLOWED_TRANSITIONS = {
    "open": ["in_use", "finished", "discarded"],
    "in_use": ["finished", "discarded", "paused"],
    "paused": ["in_use", "finished", "discarded"],
    "finished": [],
    "discarded": [],
}


def change_status(item, new_status, reason):
    if item.status not in ALLOWED_TRANSITIONS:
        raise ValueError(f"Unknown current status: {item.status!r}")
    if new_status not in ALLOWED_TRANSITIONS[item.status]:
        raise ValueError(
            f"Cannot transition from {item.status!r} to {new_status!r}"
        )
    if not reason or not reason.strip():
        raise ValueError("Reason must be a non-empty string")
    item.status = new_status
    item.status_reason = reason.strip()
    item.status_changed = datetime.now().date()
    return item.status, item.status_reason
