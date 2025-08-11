from docx import Document
import os

def extract_text_from_docx(file_path):
    doc = Document(file_path)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text.strip())
    return "\n".join(full_text)

def identify_document_type(text):
    """
    Naive keyword-based classification. Can be replaced with embeddings later.
    """
    keywords = {
        "articles of association": "AoA",
        "memorandum of association": "MoA",
        "employment contract": "Employment Contract",
        "resolution": "Board Resolution",
        "register of members": "Register of Members",
        "shareholder": "Shareholder Agreement"
    }

    for key, doc_type in keywords.items():
        if key.lower() in text.lower():
            return doc_type
    return "Unknown"

def parse_document(file_path):
    text = extract_text_from_docx(file_path)
    doc_type = identify_document_type(text)
    return {
        "file_name": os.path.basename(file_path),
        "document_type": doc_type,
        "content": text
    }


