# === Stage 18: Избранное ===
# Project: SkinCareLog
import json
from datetime import date


class SkincareItem:
    def __init__(self, name, item_type, opened=None, expiry=None):
        self.id = None
        self.name = name
        self.type = item_type
        self.opened = opened
        self.expiry = expiry
        self.favorited = False

    @property
    def is_expired(self):
        if self.opened is None or self.expiry is None:
            return False
        return self.expiry < self.opened

    def star(self):
        self.favorited = True

    def unstar(self):
        self.favorited = False

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type,
            "opened": self.opened.isoformat() if self.opened else None,
            "expiry": self.expiry.isoformat() if self.expiry else None,
            "favorited": self.favorited,
        }

    @classmethod
    def from_dict(cls, data):
        item = cls(
            name=data["name"],
            item_type=data["type"],
            opened=date.fromisoformat(data["opened"]) if data.get("opened") else None,
            expiry=date.fromisoformat(data["expiry"]) if data.get("expiry") else None,
        )
        item.id = data.get("id")
        item.favorited = data.get("favorited", False)
        return item


class SkincareStore:
    def __init__(self):
        self.items = []
        self._id_counter = 1

    def add_item(self, name, item_type, opened=None, expiry=None):
        item = SkincareItem(name, item_type, opened, expiry)
        item.id = self._id_counter
        self._id_counter += 1
        self.items.append(item)
        return item

    def favorite_list(self):
        return [item for item in self.items if item.favorited]

    def is_favorite(self, item_id):
        for item in self.items:
            if item.id == item_id:
                return item.favorited
        return False

    def toggle_favorite(self, item_id):
        for item in self.items:
            if item.id == item_id:
                item.favorited = not item.favorited
                return item.favorited
        return False

    def remove_favorite(self, item_id):
        for item in self.items:
            if item.id == item_id and item.favorited:
                item.favorited = False
                return True
        return False

    def to_dict(self):
        return [item.to_dict() for item in self.items]

    @classmethod
    def from_dict(cls, data):
        store = cls()
        for item_data in data:
            item = SkincareItem.from_dict(item_data)
            store.items.append(item)
        return store
