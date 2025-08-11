from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions

class ChromaRAGIndexer:
    def __init__(self, persist_dir="chroma_db"):
        self.client = chromadb.Client(Settings(persist_directory=persist_dir, chroma_db_impl="duckdb+parquet"))
        self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
        self.collection = self.client.get_or_create_collection(name="adgm_docs", embedding_function=self.embedding_fn)

    def add_documents(self, docs):
        for i, doc in enumerate(docs):
            self.collection.add(
                documents=[doc["content"]],
                metadatas=[{"file_name": doc["file_name"], "document_type": doc["document_type"]}],
                ids=[f"doc_{i}"]
            )

    def search(self, query, top_k=3):
        results = self.collection.query(query_texts=[query], n_results=top_k)
        return results
