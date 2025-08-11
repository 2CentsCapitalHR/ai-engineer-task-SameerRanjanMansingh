from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def insert_comment(paragraph, comment_text, author="Copilot"):
    comment = OxmlElement("w:comment")
    comment.set(qn("w:author"), author)
    comment.set(qn("w:date"), "2025-08-08T17:00:00Z")
    comment.set(qn("w:initials"), "CP")

    comment_range_start = OxmlElement("w:commentRangeStart")
    comment_range_start.set(qn("w:id"), "0")
    comment_range_end = OxmlElement("w:commentRangeEnd")
    comment_range_end.set(qn("w:id"), "0")
    comment_reference = OxmlElement("w:commentReference")
    comment_reference.set(qn("w:id"), "0")

    paragraph._p.insert(0, comment_range_start)
    paragraph._p.append(comment_range_end)
    paragraph._p.append(comment_reference)

    comments_part = paragraph.part.comments_part
    new_comment = comments_part.add_comment(author, "CP", comment_text)
    new_comment._element.set(qn("w:id"), "0")

def annotate_docx(file_path, highlights):
    doc = Document(file_path)
    for para in doc.paragraphs:
        for keyword, comment in highlights.items():
            if keyword.lower() in para.text.lower():
                insert_comment(para, comment)
    doc.save("annotated_" + file_path.split("/")[-1])
