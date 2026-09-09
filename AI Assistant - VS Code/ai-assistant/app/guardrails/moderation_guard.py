from openai import OpenAI
from app.config.settings import OPENAI_API_KEY

client = OpenAI(api_key = OPENAI_API_KEY)

# High risk words - Block Immediately
BLOCK_WORDS = [
    "bomb",
    "terrorist",
    "malware",
    "ransomware",
    "explosive"
]

# Suspicious words - send to moderation API
WARNING_WORDS = [
    "hack",
    "weapon",
    "kill",
    "attack",
    "suicide"
]

def check_keyword_moderation(text:str):
    text_lower = text.lower()

    for word in BLOCK_WORDS:
        if word in text_lower:
            return False, f"Blocked keyword detected : {word}"
    for word in WARNING_WORDS:
        if word in text_lower:
            return None, f"Suspicious keyword detected : {word}"

    return True, None

# Open AI Moderations API is a Guardrail provided by Open AI by default.
def check_openai_moderation(text:str):
    response = client.moderations.create(
        model = "omni-moderation-latest",
        input = text
    )

    result = response.results[0]

    if result.flagged:
        return False
    return True