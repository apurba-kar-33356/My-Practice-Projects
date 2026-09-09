import re

PII_PATTERNS = {
    "EMAIL":    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}",
    "PHONE_IN": r"\b\d{10}\b",
    "AADHAAR":  r"\b\d{4}\s?\d{4}\s?\d{4}\b",
    "PAN":      r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",
    "CARD":     r"\b(?:\d[ -]*?){13,16}\b"
}
def redact_pii(text: str):
    pii_found = []
    for pii_type, pattern in PII_PATTERNS.items():
        if re.search(pattern, text):
            pii_found.append(pii_type)

    text = re. sub(pattern, f"{pii_type}_REDACTED", text)
    return text, pii_found