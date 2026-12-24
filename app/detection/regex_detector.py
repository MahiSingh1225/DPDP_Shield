
import re

PATTERNS = {
    "AADHAAR": r"(?<!\d)\d{12}(?!\d)",
    "PAN": r"\b[A-Z]{5}\d{4}[A-Z]\b",
    "PHONE": r"(?<!\d)[6-9]\d{9}(?!\d)",
    "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "IFSC": r"\b[A-Z]{4}0[A-Z0-9]{6}\b",
    "UPI": r"\b[A-Za-z0-9._-]+@[A-Za-z]{2,}(?![A-Za-z0-9.-])",
    "PASSPORT": r"\b[A-Z][0-9]{7}\b",
    "VOTER_ID": r"\b[A-Z]{3}[0-9]{7}\b",
    "BANK_ACCOUNT": r"(?<!\d)\d{11,18}(?!\d)",
    "DOB": r"\b(?:\d{2}[/-]\d{2}[/-]\d{4}|\d{4}-\d{2}-\d{2})\b"
}


def detect_pii(text):
    """
    Detect structured Indian PII using regular expressions.
    Returns entity type, matched text, and character positions.
    """
    findings = []

    for entity, pattern in PATTERNS.items():
        for match in re.finditer(pattern, text):
            findings.append({
                "entity": entity,
                "text": match.group(),
                "start": match.start(),
                "end": match.end(),
                "source": "REGEX"
            })

    return sorted(findings, key=lambda x: x["start"])
