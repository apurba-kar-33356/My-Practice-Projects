import logging

logger = logging.getLogger(__name__)

def handle_openai_error(error):
    logger.error(f"Open AI Error : {str(error)}")
    return (
        "Sorry the AI service is currently unavailable. \n"
        "Please try again later"
    )