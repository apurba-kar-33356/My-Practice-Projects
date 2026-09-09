import os
from app.document.pdf_reader import extract_pdf_text
from app.document.docx_reader import extract_docx_text
from app.config.document_tasks import DOCUMENT_TASKS
from app.services.openai_service import process_document

def extract_document_text(file_path):
    """
        Extract text from supported document types.
    """
    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return extract_pdf_text(file_path)
    elif extension == ".docx":
        return extract_docx_text(file_path)
    raise ValueError(
        "Only PDF and DOCX files are supported."
    )

def process_document_task(document_text, task_name):
    task_prompt = DOCUMENT_TASKS.get(task_name)

    if not task_prompt:
        raise ValueError(f"Unsupported task: {task_name}")
    
    return process_document(document_text, task_prompt)