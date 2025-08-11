import requests
from docx import Document
import os

def download_docx(url, save_path):
    response = requests.get(url)
    with open(save_path, "wb") as f:
        f.write(response.content)

def extract_text_from_docx(file_path):
    doc = Document(file_path)
    return "\n".join([para.text.strip() for para in doc.paragraphs if para.text.strip()])

def load_reference_documents():
    urls = {
        "AoA Template": "https://assets.adgm.com/download/assets/adgm-ra-resolution-multipleincorporate-shareholders-LTDincorporationv2.docx",
        "Employment Contract 2024": "https://assets.adgm.com/download/assets/ADGM+Standard+Employment+Contract+Template+ER+2024+(Feb+2025).docx",
        "Policy Document": "https://www.adgm.com/documents/office-of-data-protection/templates/adgm-dpr2021-appropriate-policy-document.pdf"
    }

    reference_docs = []
    os.makedirs("reference_data", exist_ok=True)

    for name, url in urls.items():
        file_name = f"reference_data/{name.replace(' ', '_')}.docx"
        download_docx(url, file_name)
        content = extract_text_from_docx(file_name)
        reference_docs.append({
            "title": name,
            "file_path": file_name,
            "content": content
        })

    return reference_docs
