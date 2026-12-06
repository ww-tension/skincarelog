# === Stage 5: Связанная сущность ===
# Project: SkinCareLog
from datetime import date


class Application:
    """A single use of a skincare product, linked to it by its id."""

    def __init__(self, product_id, note=""):
        self.id = None
        self.product_id = product_id
        self.note = note
        self.added_at = date.today()

    def set_id(self, value):
        self.id = value

    def to_dict(self):
        return {
            "id": self.id,
            "product_id": self.product_id,
            "note": self.note,
            "added_at": self.added_at.isoformat(),
        }


APPLICATIONS = []
_NEXT_APPLICATION_ID = 1


def add_application(product_id, note=""):
    """Create an Application record and return the new object."""
    global _NEXT_APPLICATION_ID
    record = Application(product_id, note)
    record.set_id(_NEXT_APPLICATION_ID)
    _NEXT_APPLICATION_ID += 1
    APPLICATIONS.append(record)
    return record


def get_application(application_id):
    for record in APPLICATIONS:
        if record.id == application_id:
            return record
    return None


def list_applications():
    return list(APPLICATIONS)
