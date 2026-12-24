# === Stage 29: Текстовая гистограмма ===
# Project: SkinCareLog
from collections import Counter


def _parse_date(value):
    return value.split("-")[:2]


def _build_bins(openings):
    counter = Counter(_parse_date(opening) for opening in openings)
    years = sorted({year for year, _ in counter})
    if not years:
        return []
    start = years[0]
    end = years[-1]
    width = end - start + 1
    if width > 12:
        width = 12
    bins = []
    for year in years:
        count = counter.get((str(year), ""), 0)
        bins.append((year, count, "#" * count))
    return bins


def print_opening_histogram(openings):
    print("Opening date distribution (YY):")
    for year, count, bar in _build_bins(openings):
        print(f"  {year}: {bar}")
