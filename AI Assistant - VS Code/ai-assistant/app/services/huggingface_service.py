import os
from huggingface_hub import InferenceClient
from requests.exceptions import HTTPError
import logging
from dotenv import load_dotenv
from datetime import datetime

logger = logging.getLogger(__name__)

load_dotenv()
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")

client = InferenceClient(api_key=HUGGINGFACE_API_KEY)

def generate_image(prompt):
    try:
        image = client.text_to_image(
            prompt,
            model="black-forest-labs/FLUX.1-schnell"
        )
        file_name = (f"image_{datetime.now().strftime('%Y%m%d_%H%M%M%S')}.png")
        image_path = f"documents/generated/images/{file_name}"
        image.save(image_path)
        return {
            "Success":True,
            "image_path":image_path
        }
    except Exception as e:
        error_text = str(e)
        logger.exception("Image generation failed.")
        if "402" in error_text:
            return{
                "Success":False,
                "message":"Too mant requests. Please wait and try again."
            }
        elif "503" in error_text:
            return{
                "success":False,
                "message":"Image generation service temporarily unavailable."
            }
        return{
            "success":False,
            "message":"Unexpected error occured during image generation."
        }