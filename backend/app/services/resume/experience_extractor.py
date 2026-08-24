import re


EXPERIENCE_PATTERNS = [
    re.compile(
        r"(\d+(?:\.\d+)?)\+?\s*years?"
        r"\s+(?:of\s+)?experience",
        re.IGNORECASE,
    ),
    re.compile(
        r"experience\s*(?:of|:)?\s*"
        r"(\d+(?:\.\d+)?)\+?\s*years?",
        re.IGNORECASE,
    ),
]


def extract_total_experience_years(
    text: str,
) -> float | None:
    if not text:
        return None

    detected_values: list[float] = []

    for pattern in EXPERIENCE_PATTERNS:
        for match in pattern.finditer(text):
            detected_values.append(
                float(match.group(1))
            )

    if not detected_values:
        return None

    return max(detected_values)