# === Stage 36: Экспорт в JSON ===
# Project: SkinCareLog
import json


def export_to_json(records, indent=4, sort_keys=True):
    if sort_keys:
        payload = json.dumps(records, indent=indent, sort_keys=True)
    else:
        payload = json.dumps(records, indent=indent)
    return payload


def export_records(records, indent=2, sort_keys=True):
    return export_to_json(records, indent=indent, sort_keys=sort_keys)


def export_with_metadata(records, indent=2, sort_keys=True):
    payload = export_to_json(records, indent=indent, sort_keys=sort_keys)
    meta = json.dumps({"count": len(records)}, indent=indent)
    return meta + "\n" + payload


def build_export(records, indent=2, sort_keys=True):
    payload = export_with_metadata(records, indent=indent, sort_keys=sort_keys)
    return payload + "\n"


def export_records_sorted(records, indent=2):
    return export_to_json(records, indent=indent, sort_keys=True)


def export_records_unsorted(records, indent=2):
    return export_to_json(records, indent=indent, sort_keys=False)


def export_records_with_metadata(records, indent=2, sort_keys=True):
    payload = export_with_metadata(records, indent=indent, sort_keys=sort_keys)
    return payload


def export_records_compact(records, indent=2, sort_keys=True):
    payload = export_to_json(records, indent=indent, sort_keys=sort_keys)
    return payload


def export_records_pretty(records, indent=4, sort_keys=True):
    return export_to_json(records, indent=indent, sort_keys=sort_keys)


def export_records_indented(records, indent=6, sort_keys=True):
    return export_to_json(records, indent=indent, sort_keys=sort_keys)


def export_records_default(records):
    return export_to_json(records, indent=2, sort_keys=True)


def export_records_custom(records, indent=2, sort_keys=True):
    return export_to_json(records, indent=indent, sort_keys=sort_keys)


def export_records_minimal(records):
    return export_to_json(records, indent=2, sort_keys=True)


def export_records_full(records, indent=2, sort_keys=True):
    return export_with_metadata(records, indent=indent, sort_keys=sort_keys)


def export_records_basic(records, indent=2, sort_keys=True):
    return export_to_json(records, indent=indent, sort_keys=sort_keys)


def export_records_advanced(records, indent=2, sort_keys=True):
    return export_with_metadata(records, indent=indent, sort_keys=sort_keys)


def export_records_simple(records, indent=2, sort_keys=True):
    return export_to_json(records, indent=indent, sort_keys=sort_keys)


def export_records_complete(records, indent=2, sort_keys=True):
    return export_with_metadata(records, indent=indent, sort_keys=sort_keys)
