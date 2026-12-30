# === Stage 40: Сохранение в файл ===
# Project: SkinCareLog
import json
import os
import tempfile


def _atomic_write(path, data):
    directory = os.path.dirname(os.path.abspath(path))
    file_handle = None
    try:
        fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".skincaresave.", suffix=".tmp")
        file_handle = os.fdopen(fd, "w", encoding="utf-8")
        os.replace(tmp_path, path)
    except (OSError, IOError):
        if file_handle is not None:
            file_handle.close()
            file_handle = None
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise
    else:
        file_handle.write(json.dumps(data, indent=2, ensure_ascii=False))
        file_handle.write("\n")
        file_handle.flush()
        os.fsync(file_handle.fileno())
        file_handle.close()
        file_handle = None


def save_state(path, state):
    _atomic_write(path, state)


def load_state(path):
    with open(path, "r", encoding="utf-8") as file_handle:
        return json.load(file_handle)


def is_saved(path):
    return os.path.isfile(path)
