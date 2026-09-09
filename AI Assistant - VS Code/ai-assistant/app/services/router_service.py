from openai import OpenAI
import os
from app.config.settings import OPENAI_API_KEY
from app.services.openai_service import (get_ai_response)
from app.services.huggingface_service import (generate_image)
from app.services.document_service import (extract_document_text, process_document_task)
from app.services.image_analysis_service import (analyze_image)
from app.services.openai_service import  process_document

client = OpenAI(api_key=OPENAI_API_KEY)

def classify_intent(user_prompt):
    """
    Classifies whether user wants:

    IMAGE_GENERATION
    TEXT

    Returns one of:

    IMAGE_GENERATION
    TEXT
    """

    classifier_prompt = f"""
                            You are an intent classifier.

                            Possible outputs:

                            IMAGE_GENERATION
                            TEXT

                            Rules:

                            IMAGE_GENERATION:
                            - create image
                            - generate image
                            - create logo
                            - wallpaper
                            - poster
                            - artwork
                            - sketch
                            - drawing
                            - banner
                            - icon
                            - render

                            TEXT:
                            - everything else

                            Return ONLY one word.

                            User Request:
                            {user_prompt}
                        """

    response = client.responses.create(
        model="gpt-4o-mini",
        input=classifier_prompt
    )

    return (response.output_text.strip().upper())


def get_file_type(file_path):
    """
    Determines uploaded file type.
    """

    extension = (os.path.splitext(file_path)[1].lower())

    if extension == ".pdf":
        return "PDF"
    elif extension == ".docx":
        return "DOCX"
    elif extension in [".png",".jpg",".jpeg"]:
        return "IMAGE"
    return "UNKNOWN"


def route_request(user_prompt,file_path=None):
    """
    Main application router.

    Decides where request should go.
    """

    # ----------------------------------
    # FILE ROUTING
    # ----------------------------------

    if file_path:

        file_type = get_file_type(file_path)
        # PDF / DOCX
        if file_type in ["PDF","DOCX"]:

            document_text = (extract_document_text(file_path))

            #return process_document_task(document_text,user_prompt)
            return{
                "type": "TEXT",
                "response" : process_document(document_text,user_prompt)
            }

        # IMAGE
        elif file_type == "IMAGE":
            return analyze_image(file_path,user_prompt)
        else:
            return ("Unsupported file type.")

    # ----------------------------------
    # NO FILE UPLOADED
    # ----------------------------------

    intent = classify_intent(user_prompt)

    # IMAGE GENERATION
    if intent == "IMAGE_GENERATION":

        image_path = generate_image(user_prompt)
        return {
            "type": "IMAGE",
            "path": image_path
        }

    # TEXT CHAT
    return {
        "type": "TEXT",
        "response": get_ai_response(user_prompt)
    }