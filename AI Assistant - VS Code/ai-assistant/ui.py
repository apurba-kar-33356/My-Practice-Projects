import streamlit as st
import os
from PIL import Image
from app.services.router_service import route_request

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Assistant")

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "uploader_key" not in st.session_state:
    st.session_state.uploader_key = 0

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
with st.sidebar:
    st.header("AI Assistant")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    uploaded_file = st.file_uploader(
        "Upload Image / PDF / DOCX",
        type=["png", "jpg", "jpeg", "pdf", "docx"],
        key=f"uploader_{st.session_state.uploader_key}"
    )

    
# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        if msg.get("type") == "image":
            st.image(msg["content"])
        else:
            st.markdown(msg["content"])


# --------------------------------------------------
# USER INPUT
# --------------------------------------------------

user_prompt = st.chat_input("Ask me anything...")

if user_prompt:

    # -----------------------------
    # SHOW USER MESSAGE
    # -----------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # -----------------------------
    # SAVE UPLOADED FILE
    # -----------------------------

    file_path = None

    if uploaded_file:

        upload_dir = "temp_uploads"

        os.makedirs(upload_dir, exist_ok=True)

        file_path = os.path.join(
            upload_dir,
            uploaded_file.name
        )

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

    # -----------------------------
    # PROCESS REQUEST
    # -----------------------------

    with st.spinner("Processing..."):

        result = route_request(
            user_prompt=user_prompt,
            file_path=file_path
        )

    # -----------------------------
    # TEXT RESPONSE
    # -----------------------------

    if isinstance(result, dict) and result.get("type") == "TEXT":

        response = result["response"]

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        if uploaded_file:
            st.session_state.uploader_key +=1
            st.rerun()

        with st.chat_message("assistant"):
            st.markdown(response)

    # -----------------------------
    # GENERATED IMAGE
    # -----------------------------

    elif isinstance(result, dict) and result.get("type") == "IMAGE":

        image_result = result["path"]

        image_path = image_result["image_path"]

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": image_path,
                "type": "image"
            }
        )

        with st.chat_message("assistant"):
            st.image(image_path)

    # -----------------------------
    # FALLBACK
    # -----------------------------

    else:
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": str(result)
            }
        )
        with st.chat_message("assistant"):
            st.write(result)