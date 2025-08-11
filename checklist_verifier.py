import re

def load_checklist_items():
    # Hardcoded for now; can be loaded from PDF or JSON later
    return [
        "Articles of Association",
        "Memorandum of Association",
        "Register of Members",
        "Board Resolution for Incorporation",
        "UBO Declaration",
        "Employment Contract",
        "Appropriate Policy Document"
    ]

def verify_document_against_checklist(document):
    checklist = load_checklist_items()
    content = document["content"].lower()
    matched_items = []
    missing_items = []

    for item in checklist:
        if item.lower() in content:
            matched_items.append(item)
        else:
            missing_items.append(item)

    return {
        "file_name": document["file_name"],
        "document_type": document["document_type"],
        "matched_items": matched_items,
        "missing_items": missing_items
    }


