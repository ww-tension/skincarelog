# === Stage 19: Статусы записей ===
# Project: SkinCareLog
LIFE_CYCLE_STATUS = {
    "opened": "opened",
    "in_use": "in_use",
    "expired": "expired",
    "discarded": "discarded",
}

TRANSITIONS = {
    "opened": {"in_use", "discarded"},
    "in_use": {"expired", "discarded"},
    "expired": {"discarded"},
    "discarded": set(),
}

def is_valid_transition(current, target):
    return target in TRANSITIONS.get(current, set())
