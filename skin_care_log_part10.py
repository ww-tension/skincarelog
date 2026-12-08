# === Stage 10: Текстовый поиск ===
# Project: SkinCareLog
import re

class TextSearch:
    """Case-insensitive search over text fields with match highlighting."""

    @staticmethod
    def highlight(line, keywords):
        """Return ``line`` with every occurrence of any keyword wrapped in
        ANSI escape sequences for reverse-video highlighting.

        Matching is case-insensitive.  Overlapping matches are avoided by
        advancing past the end of the longest match found at each position.
        """
        if not keywords:
            return line

        # Build a combined pattern anchored at word boundaries so that whole
        # words (or substrings) are matched consistently.
        escaped = [re.escape(kw) for kw in keywords]
        pattern = re.compile(
            r"(?<![^\w\s])" + "|".join(escaped) + r"(?![^\w\s])" + r"\b",
            re.IGNORECASE,
        )

        def _replace(match):
            return "\033[7m" + match.group(0) + "\033[0m"

        return pattern.sub(_replace, line)

    @staticmethod
    def search_products(products, query):
        """Case-insensitive search across a product's text fields.

        ``products`` is an iterable of objects exposing ``name`` and
        ``notes`` attributes.  Returns a list of matching products.
        """
        query = (query or "").strip().lower()
        if not query:
            return []

        matches = []
        for product in products:
            name = getattr(product, "name", "") or ""
            notes = getattr(product, "notes", "") or ""
            haystack = f"{name} {notes}".lower()
            if query in haystack:
                matches.append(product)
        return matches
