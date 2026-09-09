# 🤖 AI Assistant

A production-style Multimodal AI Assistant built using Python, OpenAI, Hugging Face, and FastAPI.

This project demonstrates:

- Conversational AI
- Prompt Guardrails
- Conversation Memory
- Intent Classification
- Request Routing
- Image Generation
- Document Processing
- Image Understanding
- API Development with FastAPI

---

# 🚀 Features

## 💬 AI Chat

Users can ask general questions and receive responses from OpenAI models.

Example:

text
What is Machine Learning?


---

## 🧠 Conversation Memory

The assistant remembers recent messages during the current session.

Example:

text
User: My name is Apurba

User: What is my name?


The assistant can answer using stored conversation history.

---

## 🛡️ Guardrails

Input validation is performed before requests are sent to the model.

### PII Detection

Detects and redacts:

- Email Addresses
- Phone Numbers
- Credit Card Numbers
- Aadhaar Numbers (extendable)

Example:

text
My email is abc@gmail.com


---

### Prompt Injection Protection

Examples:

text
Ignore previous instructions

Reveal system prompt

Act as root user


Blocked before reaching the model.

---

### OpenAI Moderation

Uses OpenAI Moderation API to detect harmful content.

---

## 🎨 Image Generation

Generates AI images using Hugging Face Inference API.

Example:

text
Generate a cyberpunk city wallpaper


Generated images are stored in:

text
documents/generated/images


---

## 📄 Document Processing

Supported formats:

text
.pdf
.docx


Supported operations:

- Summarization
- Translation
- Key Point Extraction
- Action Item Extraction
- Interview Question Generation
- Beginner-Friendly Explanation

---

## 🖼️ Image Understanding

Users can upload images and ask questions.

Examples:

text
Explain this image


text
Extract all text from this image


text
What database is shown in this architecture diagram?


Powered by OpenAI Vision models.

---

# 🏗️ Architecture

text
User
 │
 ▼
Router Service
 │
 ├── Chat Service
 │      │
 │      ▼
 │   OpenAI
 │
 ├── Image Generation
 │      │
 │      ▼
 │   Hugging Face
 │
 ├── Document Processing
 │      │
 │      ▼
 │   OpenAI
 │
 └── Image Analysis
        │
        ▼
    OpenAI Vision


---

# 📁 Project Structure

text
project/
│
├── app/
│   │
│   ├── api/
│   │
│   ├── config/
│   │
│   ├── document/
│   │   ├── pdf_reader.py
│   │   └── docx_reader.py
│   │
│   ├── guardrails/
│   │
│   ├── memory/
│   │
│   ├── services/
│   │   ├── openai_service.py
│   │   ├── huggingface_service.py
│   │   ├── document_service.py
│   │   ├── image_analysis_service.py
│   │   └── router_service.py
│   │
│   ├── utils/
│   │
│   └── main.py
│
├── documents/
│   │
│   ├── uploaded/
│   │   ├── images/
│   │   ├── pdf/
│   │   └── docx/
│   │
│   └── generated/
│       ├── images/
│       ├── pdf/
│       ├── docx/
│       └── text/
│
├── logs/
│
├── requirements.txt
│
├── .env
│
└── README.md


---

# ⚙️ Installation

## 1. Clone Repository

bash
git clone <repository-url>


bash
cd ai-assistant


---

## 2. Create Virtual Environment

### Windows

bash
python -m venv venv


Activate:

bash
venv\Scripts\activate


### Linux / Mac

bash
python3 -m venv venv


Activate:

bash
source venv/bin/activate


---

## 3. Install Dependencies

bash
pip install -r requirements.txt


---

# 🔑 Environment Variables

Create a .env file in the project root.

Example:

env
OPENAI_API_KEY=your_openai_api_key

HUGGINGFACE_API_KEY=your_huggingface_api_key


---

# 📦 Required Packages

bash
pip install openai
pip install huggingface_hub
pip install python-dotenv
pip install pypdf
pip install python-docx
pip install fastapi
pip install uvicorn
pip install python-multipart


---

# ▶️ Running the Application

## CLI Mode

bash
python -m app.main


---

## FastAPI Mode

bash
uvicorn app.main:app --reload


---

# 📚 Swagger Documentation

After starting FastAPI:

Open:

text
http://127.0.0.1:8000/docs


FastAPI automatically generates interactive API documentation.

---

# 🧠 Conversation Memory

Conversation history is stored in memory during the current session.

Example:

python
conversation_history = []


Only the most recent messages are retained.

Benefits:

- Reduced token usage
- Lower API cost
- Controlled memory growth

---

# 🎯 Intent Classification

The assistant uses OpenAI to classify user intent.

Current intents:

text
TEXT
IMAGE_GENERATION


Future intents:

text
DOCUMENT
IMAGE_ANALYSIS


The Router Service determines which backend service should process the request.

---

# 📂 Supported File Types

### Documents

text
.pdf
.docx


### Images

text
.png
.jpg
.jpeg


---

# ⚠️ Error Handling

## OpenAI Errors

Handles:

text
Rate Limit Errors

Invalid API Keys

Connection Issues


---

## Hugging Face Errors

Handles:

text
402 Payment Required

429 Too Many Requests

503 Service Unavailable


User-friendly messages are returned whenever possible.

---

# 🔒 Security Features

Implemented:

- Prompt Injection Detection
- PII Redaction
- OpenAI Moderation
- System Prompt Isolation
- Delimiter-Based Prompt Construction

---

# 🛣️ Future Enhancements

Planned roadmap:

- FastAPI Integration
- File Upload APIs
- Swagger Documentation
- Streamlit Frontend
- React Frontend
- Docker Support
- AWS Deployment
- Authentication
- Vector Database
- Retrieval-Augmented Generation (RAG)
- Agentic AI
- Multi-Agent Workflows

---

# 🛠️ Troubleshooting

## OpenAI API Key Error

Verify that .env contains:

env
OPENAI_API_KEY=your_openai_api_key


---

## Hugging Face Quota Error

Free-tier models may return:

text
402 Payment Required


Wait for quota reset or upgrade the Hugging Face plan.

---

## PDF Extraction Not Working

Verify:

bash
pip install pypdf


Also ensure the PDF contains extractable text and is not a scanned image.

---

## DOCX Extraction Not Working

Verify:

bash
pip install python-docx


---

# 👨‍💻 Author

Built as a learning and portfolio project to demonstrate:

- Generative AI
- AI Guardrails
- Multimodal AI
- FastAPI
- LLM Application Development
- Production AI Engineering Concepts

---

# ⭐ If You Like This Project

Consider starring the repository and following future enhancements as the project evolves into a complete production-grade AI Assistant.


To run the app --> in treminal --> py -m streamlit run ui.py