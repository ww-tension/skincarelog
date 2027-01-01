# === Stage 44: Табличный вывод ===
# Project: SkinCareLog
def format_field(value, width):
    text = str(value).strip()
    if len(text) > width:
        text = text[: width - 3].rstrip() + "..."
    return text.ljust(width)


def render_table(headers, rows, column_widths):
    header_cells = [format_field(h, w) for h, w in zip(headers, column_widths)]
    separator_cells = ["-" * w for w in column_widths]

    lines = []
    lines.append(" | ".join(header_cells))
    lines.append("+" + "-+-".join(separator_cells) + "+")

    for row in rows:
        cells = [format_field(v, w) for v, w in zip(row, column_widths)]
        lines.append("| " + " | ".join(cells) + " |")

    return "\n".join(lines)


def print_skincare_table(headers, rows, column_widths):
    print()
    print(render_table(headers, rows, column_widths))
    print()


def format_opening_date(date_str):
    if not date_str:
        return "n/a"
    return date_str[:10]


def build_product_rows(products):
    rows = []
    for product in products:
        rows.append([
            format_field(product["name"], 20),
            format_field(product["type"], 10),
            format_opening_date(product["opened_at"]),
            format_opening_date(product["expiry"]),
        ])
    return rows


def build_application_rows(applications):
    rows = []
    for application in applications:
        rows.append([
            format_field(application["product"], 20),
            format_field(application["date"], 12),
            format_field(application["reaction"], 20),
        ])
    return rows


def print_products_table(products):
    headers = ["Product", "Type", "Opened", "Expires"]
    column_widths = [20, 10, 10, 10]
    print_skincare_table(headers, build_product_rows(products), column_widths)


def print_applications_table(applications):
    headers = ["Product", "Date", "Reaction"]
    column_widths = [20, 12, 20]
    print_skincare_table(headers, build_application_rows(applications), column_widths)
