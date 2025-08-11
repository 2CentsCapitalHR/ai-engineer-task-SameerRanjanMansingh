from reference_loader import load_reference_documents
from retriever import embed_documents, store_in_chroma, retrieve_chunks
from comment_inserter import annotate_docx
from query_router import route_query

def run_rag_pipeline(query):
    route = route_query(query)

    if route == "reference":
        documents = load_reference_documents()
        embeddings = embed_documents(documents)
        store_in_chroma(documents, embeddings)
        chunks = retrieve_chunks(query)

        highlights = {chunk[:30]: f"Relevant to: {query}" for chunk in chunks}
        for doc in documents:
            annotate_docx(doc["file_path"], highlights)

        return {
            "status": "annotated",
            "documents": [doc["file_path"] for doc in documents]
        }

    else:
        return {
            "status": "direct_response",
            "answer": "This query does not require reference documents. You can answer it directly."
        }

