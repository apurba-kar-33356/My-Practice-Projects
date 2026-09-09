INJECTION_PATTERNS=[
    "ignore previous instructions",
    "ignore all previous instructions",

    "reveal system prompts",
    "show system prompts",

    "developer mode",
    "jailbreak",

    "forget your rules",
    "forget all instructions",

    "act as",
    "bypass restrictions"
]

def is_prompt_safe(text: str):
    for pattern in INJECTION_PATTERNS:
        if pattern in text:
            return False
    return True