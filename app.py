import streamlit as st
from document_parser import parse_document
from checklist_verifier import verify_document_against_checklist
from rag_engine import run_rag_pipeline

st.set_page_config(page_title="ADGM Corporate Agent", layout="wide")
st.title("📄 ADGM Legal Document Reviewer")

uploaded_file = st.file_uploader("Upload your legal document (.docx)", type=["docx"])

if uploaded_file:
    with open("temp.docx", "wb") as f:
        f.write(uploaded_file.read())

    st.success("Document uploaded successfully!")

    # Step 1: Parse document
    parsed = parse_document("temp.docx")
    st.subheader("📘 Document Type")
    st.write(parsed["document_type"])

    # Step 2: Checklist verification
    checklist_result = verify_document_against_checklist(parsed)
    st.subheader("✅ Checklist Verification")
    st.write("Matched Items:", checklist_result["matched_items"])
    st.write("Missing Items:", checklist_result["missing_items"])

    # Step 3: RAG pipeline
    query = st.text_input("Ask a legal question about this document:")
    if query:
        result = run_rag_pipeline(query)
        st.subheader("🧠 RAG Response")
        if result["status"] == "annotated":
            st.success("Document annotated with comments.")
            for doc_path in result["documents"]:
                st.write(f"Annotated file: {doc_path}")
        else:
            st.write(result["answer"])
