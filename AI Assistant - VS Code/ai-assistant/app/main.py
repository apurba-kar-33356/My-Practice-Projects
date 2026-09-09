#from app.services.openai_service import get_ai_response
#from app.services.huggingface_service import generate_image
#from app.services.router_service import classify_intent
#from app.services.image_analysis_services import analyze_image
from app.services.router_service import route_request

while True:
    user_prompt = input("Ask Something ...\n")
    if user_prompt.lower() == "exit":
        break
    result = route_request(user_prompt)
    print(result)