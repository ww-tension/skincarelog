# === Stage 23: Недельный отчёт ===
# Project: SkinCareLog
from datetime import date


def build_weekly_report(uses, reactions, start_day):
    if not uses:
        return "No skincare uses recorded this week."

    today = date.today()
    start = start_day or today
    end = start + __import__("datetime").timedelta(days=6)
    weeks = [
        (start, end),
        (end + __import__("datetime").timedelta(days=1),
         end + __import__("datetime").timedelta(days=7)),
    ]

    def is_in_range(day, rng):
        return rng[0] <= day <= rng[1]

    def collect_uses(week):
        return [
            (u, r)
            for u in uses
            if is_in_range(u["date"], week)
            for r in reactions
            if r["date"] == u["date"]
        ]

    lines = []
    lines.append("SkinCareLog Weekly Report")
    lines.append("Week 1: {} - {}".format(weeks[0][0], weeks[0][1]))
    lines.append("{:<12} {:<15} {:<10}".format("Product", "Type", "Reaction"))
    lines.append("-" * 37)
    for use, reaction in collect_uses(weeks[0]):
        lines.append(
            "{:<12} {:<15} {:<10}".format(
                use["name"], use["type"], reaction["reaction"]
            )
        )
    lines.append("")
    lines.append("Week 2: {} - {}".format(weeks[1][0], weeks[1][1]))
    lines.append("{:<12} {:<15} {:<10}".format("Product", "Type", "Reaction"))
    lines.append("-" * 37)
    for use, reaction in collect_uses(weeks[1]):
        lines.append(
            "{:<12} {:<15} {:<10}".format(
                use["name"], use["type"], reaction["reaction"]
            )
        )
    return "\n".join(lines)


if __name__ == "__main__":
    sample_uses = [
        {"name": "Vitamin C Serum", "type": "serum", "date": date(2025, 7, 1)},
        {"name": "Moisturizer", "type": "moisturizer", "date": date(2025, 7, 4)},
    ]
    sample_reactions = [
        {"date": date(2025, 7, 1), "reaction": "No issues"},
        {"date": date(2025, 7, 4), "reaction": "Slight dryness"},
    ]
    print(build_weekly_report(sample_uses, sample_reactions, date(2025, 7, 1)))
