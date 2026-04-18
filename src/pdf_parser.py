import pdfplumber
import os

def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract clean text from PDF resume"""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + " "
        return text
    except Exception as e:
        print(f"PDF Error: {e}")
        return ""

def load_all_pdfs(folder_path: str) -> dict:
    """Load all PDFs in a folder into filename:text dict"""
    resumes = {}
    if not os.path.exists(folder_path):
        return resumes
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            path = os.path.join(folder_path, file)
            text = extract_text_from_pdf(path)
            resumes[file] = text
    return resumes