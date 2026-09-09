from openai import OpenAI

from app.config.settings import OPENAI_API_KEY
from app.utils.logger import logger
from app.guardrails.pii_guardrail import redact_pii
from app.guardrails.prompt_injection_guard import is_prompt_safe
from app.guardrails.moderation_guard import (check_keyword_moderation, check_openai_moderation)
from app.guardrails.output_guard import validate_output
from app.guardrails.secrets_guard import redact_secrets
from app.guardrails.rate_limit_guard import check_rate_limit
from app.utils.cost_tracker import track_usage
from app.memory.conversation_memory import (add_message,get_history)
from app.guardrails.input_size_guardrail import (validate_input_size, MAX_INPUT_LENGTH)
from app.guardrails.error_handler import handle_openai_error
from app.utils.performance_tracker import (start_timer, stop_timer)
from app.config.system_prompt import SYSTEM_PROMPT

client = OpenAI(api_key = OPENAI_API_KEY)

def get_ai_response(prompt: str):

    if not check_rate_limit():
        logger.warning("Rate limit exceeded.")
        return(
            "Too many requests \n"
            "Please wait and try again"
        )

    safe_prompt, pii_found = redact_pii(prompt)
    safe_prompt, secrets_found = redact_secrets(safe_prompt)

    safe_prompt = f"<USER_INPUT> {safe_prompt} </USER_INPUT>"

    if pii_found:
        print("\n\n          ⚠️ Sensitive information detected in your request.")
        for item in pii_found:
            print(f"             -{item}")
        print(""" 
                Please avoid sharing personal information such as :
                - Email addresses
                - Phone numbers
                - Aadhaar numbers
                - PAN numbers
                - Credit card details

                Your request has been processed using a sanitized version of the text.
            """)

    if secrets_found:
        print("\n🔐 Sensitive secrets detected : ")

        for item in secrets_found:
            print(f"    - {item}")
        print("\nSecrets have been redacted before processing.")
        logger.warning(
            f"Secrets detected and redacted : "
            f"{','.join(secrets_found)}"
        )

    if not is_prompt_safe(safe_prompt):
        logger.warning("Prompt Injection Attempt Detected.")
        return (
            "Request blocked due to - "
            "Prompt injection detected"
        )
    
    logger.info(f"User Prompt : {safe_prompt}")

    #----------------------------------------------------------------------------------
    #                   Input Moderation Guardrail
    #----------------------------------------------------------------------------------
    keyword_status, reason = check_keyword_moderation(safe_prompt)

    if keyword_status is False:
        logger.warning(f"Blocked by keyword moderation : {reason}")
        return (f"❌ Request blocked. {reason}")

    if keyword_status is None:
        print("\n⚠️ Suspicious content detected.")
        print("Running additional safety checks...")

        moderation_safe = (check_openai_moderation(safe_prompt))

        if not moderation_safe:
            logger.warning("Blocked by OpenAI Moderation API")

            return ("❌ Request blocked.\n"
                "Content violates safety policy."
            )
#----------------------------------------------------------------------------------------
# Calling user history
    add_message("system", SYSTEM_PROMPT)
    add_message("user", safe_prompt)
    history = get_history()
    logger.info(f"History Count : {len(history)}")
    logger.info(f"Conversation History : {history}")

# Checking input size
    if not validate_input_size(safe_prompt):
        logger.warning("Input too large")
        logger.info(f"Input Length : {len(safe_prompt)} / {MAX_INPUT_LENGTH}")
        return(
            "Request Blocked \n"
            "Input exceeds maximum allowed size."
        )
    start_time = start_timer()
    
# Calling Open AI API
    try:
        response = client.responses.create(
            model = "gpt-4o-mini",
            input=history
        )
        response_time = stop_timer(start_time)
    except Exception as e:
        logger.exception("Open AI request failed.")
        return handle_openai_error(e)

    logger.info("Response generated successfully.")
    track_usage(response)

    ai_text = response.output_text
    add_message("assistant", ai_text)

    if  not validate_output(ai_text):
        logger.warning("Unsafe output blocked")
        return("Response blocked due to : Safety Policy")
    logger.info("Output moderation passed.")

    usage_stats = track_usage(response)

    return {
        "answer : ": ai_text,
        **usage_stats,
        "model":"gpt-4o-mini",
        "response_time":str(response_time) + " sec"
    }

def process_document(document_text, task):
    MAX_DOCUMENT_LENGTH = 15000

    """
        Process uploaded document.
        Supported Tasks :
        - Summarize
        - Translate
        - Extract key points
        - Generate action items
    """
    # Prevent extremely large documents from consuming excessive tokens
    if len(document_text) > MAX_DOCUMENT_LENGTH:
        document_text = document_text[:MAX_DOCUMENT_LENGTH]

    prompt = f"""
                You are a document assistant.
                Document : {document_text}
                Task : {task}
             """
    response = client.responses.create(
        model = "gpt-4o-mini",
        input = prompt
    )
    return response.output_text