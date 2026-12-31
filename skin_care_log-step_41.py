# === Stage 41: Загрузка из файла ===
# Project: SkinCareLog
import json


def load_state(path):
    """Load the app state from a JSON file.

    Returns a dict. If the file is missing the returned dict is empty.
    If the file exists but is not valid JSON (corrupted), the returned
    dict is also empty so the caller can start a fresh session.
    """
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        return {}
    except (ValueError, OSError):
        return {}
    if not isinstance(data, dict):
        return {}
    return data


def save_state(path, state):
    """Write the app state to a JSON file, creating parent folders."""
    try:
        parent = None
        for chunk in reversed(path.split("/")):
            if chunk:
                parent = chunk if parent is None else parent + "/" + chunk
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(state, handle, ensure_ascii=False, indent=2)
    except OSError as exc:
        print("Could not save state: " + str(exc))
