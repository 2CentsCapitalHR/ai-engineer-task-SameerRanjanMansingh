[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/vgbm4cZ0)

# 📄 ADGM Legal Document Reviewer

An AI-powered tool designed to help corporate agents and legal professionals verify the completeness of legal documents submitted to the Abu Dhabi Global Market (ADGM). Built as part of the AI Engineer Task for 2CentsCapitalHR, this app combines document parsing, checklist matching, and semantic search to streamline legal compliance.

---

## 🎯 Objective

To automate the review of legal documents by:
- Identifying document types
- Matching content against ADGM compliance checklists
- Flagging missing items
- Enabling legal Q&A through Retrieval-Augmented Generation (RAG)

---

## 🚀 Features

- **Upload Interface**: Accepts `.docx` files up to 200MB
- **Document Classification**: Detects type (e.g., AoA, MoA)
- **Checklist Verification**: Matches content against ADGM requirements
- **Missing Item Detection**: Flags absent documents like UBO Declaration, Employment Contract, etc.
- **Legal Q&A** *(in progress)*: Users can ask questions about the uploaded document
- **Comment Insertion** *(planned)*: Adds contextual annotations to the document

---

## 🛠️ Tech Stack

- **Streamlit**: Interactive UI for file upload and feedback
- **Python-docx**: Document parsing and content extraction
- **LangChain + OpenAI** *(planned)*: RAG pipeline for legal Q&A
- **FAISS** *(planned)*: Semantic search over ADGM regulations
- **PDF & DOCX Templates**: ADGM official resources for checklist validation

---

## 📦 Setup Instructions

```bash
git clone https://github.com/2CentsCapitalHR/ai-engineer-task-SameerRanjanMansingh.git
cd ai-engineer-task-SameerRanjanMansingh
pip install -r requirements.txt
streamlit run app.py
