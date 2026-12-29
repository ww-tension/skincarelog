# === Stage 38: Экспорт в CSV ===
# Project: SkinCareLog
import csv
import io
from datetime import date


def export_applications_to_csv(applications):
    """Export a list of application dictionaries to a CSV string.

    Each application must contain the keys:
      - name (product name)
      - type (product type)
      - opened (date opened, ISO format string)
      - expiry (expiry date, ISO format string)
      - reaction (observed skin reaction)

    Returns the CSV content as a string.
    """
    fieldnames = ["name", "type", "opened", "expiry", "reaction"]

    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL, delimiter=";")

    writer.writeheader()

    for application in applications:
        writer.writerow(
            {
                "name": application.get("name", ""),
                "type": application.get("type", ""),
                "opened": application.get("opened", ""),
                "expiry": application.get("expiry", ""),
                "reaction": application.get("reaction", ""),
            }
        )

    return buffer.getvalue()


if __name__ == "__main__":
    sample = [
        {
            "name": "Cetaphil",
            "type": "cleanser",
            "opened": date(2024, 1, 1).isoformat(),
            "expiry": date(2025, 1, 1).isoformat(),
            "reaction": "none",
        },
        {
            "name": "Retinol Serum",
            "type": "serum",
            "opened": date(2024, 6, 15).isoformat(),
            "expiry": date(2025, 6, 15).isoformat(),
            "reaction": "mild irritation",
        },
    ]

    print(export_applications_to_csv(sample))
