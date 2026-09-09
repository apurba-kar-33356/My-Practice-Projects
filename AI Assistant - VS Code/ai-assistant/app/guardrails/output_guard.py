from app.guardrails.moderation_guard import check_openai_moderation

def validate_output(text:str):
    is_safe = check_openai_moderation(text)

    if not is_safe:
        return False
    return True