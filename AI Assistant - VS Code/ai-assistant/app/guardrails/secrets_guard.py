import re

SECRET_PATTERNS = {
    "OPENAI_KEY"     : r"sk-[a-zA-Z0-9\-_]{20,}",
    "AWS_ACCESS_KEY" : r"AKIA[0-9A-Z]{16}",
    "GITHUB_TOKEN"   : r"gh[pousr]_[A-Za-z0-9]{20,}",
    "BEARER_TOKEN"   : r"Bearer\s+[A-Za-z0-9\-\._]+",
    "PASSWORD"       : r"password\s*[:=]\s*\S+"
}


def redact_secrets(text: str):
    secrets_found = []

    for secret_type, pattern in SECRET_PATTERNS.items():
        if re.search(pattern, text, re.IGNORECASE):
            secrets_found.append(secret_type)
            text = re.sub(pattern, f"[{secret_type}_REDACTED]", text, flags=re.IGNORECASE)
    return text, secrets_found