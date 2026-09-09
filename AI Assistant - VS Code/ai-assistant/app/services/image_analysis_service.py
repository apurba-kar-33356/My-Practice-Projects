import base64
from openai import OpenAI
from app.config.settings import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def analyze_image(image_path, user_question):
    """
    Analyze uploaded image using OpenAI Vision.
    """
    with open(image_path, "rb") as image_file:

        image_base64 = base64.b64encode(image_file.read()).decode("utf-8")

    response = client.responses.create(
        model="gpt-4o-mini",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": user_question
                    },
                    {
                        "type": "input_image",
                        "image_url":
                        f"data:image/jpeg;base64,{image_base64}"
                    }
                ]
            }
        ]
    )
    return response.output_text