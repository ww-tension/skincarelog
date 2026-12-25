# === Stage 31: Календарная сетка ===
# Project: SkinCareLog
from calendar import monthrange

def render_application_calendar(month, year, applications):
    """Render a month's worth of skincare applications as a text grid.

    :param month: month number, 1..12
    :param year: year number
    :param applications: mapping of day (1..31) to a product name
    :returns: a list of lines forming the month grid
    """
    total_days, first_weekday = monthrange(year, month)
    weekdays = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
    lines = []
    lines.append(f"{weekdays[first_weekday]}  {weekdays[(first_weekday + 1) % 7]}  {weekdays[(first_weekday + 2) % 7]}  {weekdays[(first_weekday + 3) % 7]}  {weekdays[(first_weekday + 4) % 7]}  {weekdays[(first_weekday + 5) % 7]}  {weekdays[(first_weekday + 6) % 7]}")
    lines.append("")
    current_day = 1
    for row in range(1, total_days + 1):
        current_day = row
        if row == 1:
            lines.append(f"  {weekdays[first_weekday]}  {weekdays[(first_weekday + 1) % 7]}  {weekdays[(first_weekday + 2) % 7]}  {weekdays[(first_weekday + 3) % 7]}  {weekdays[(first_weekday + 4) % 7]}  {weekdays[(first_weekday + 5) % 7]}  {weekdays[(first_weekday + 6) % 7]}")
        cells = []
        for col in range(7):
            day = current_day + col
            if day > total_days:
                cells.append("   ")
                continue
            if day in applications:
                name = applications[day]
                if len(name) > 3:
                    name = name[:3]
                cells.append(f"{name} {day}")
            else:
                cells.append(f"    {day}")
        lines.append("  ".join(cells))
        if current_day + 6 >= total_days:
            break
        current_day += 7
    return lines
