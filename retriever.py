from sentence_transformers import SentenceTransformer
from chromadb import Client
from chromadb.config import Settings

def embed_documents(documents):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    texts = [doc["content"] for doc in documents]
    embeddings = model.encode(texts)
    return embeddings

def store_in_chroma(documents, embeddings):
    chroma_client = Client(Settings())
    collection = chroma_client.create_collection(name="adgm_docs")

    for doc, emb in zip(documents, embeddings):
        collection.add(
            documents=[doc["content"]],
            metadatas=[{"title": doc["title"], "source": doc["file_path"]}],
            embeddings=[emb]
        )

def retrieve_chunks(query, top_k=3):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    chroma_client = Client(Settings())
    collection = chroma_client.get_collection(name="adgm_docs")

    query_embedding = model.encode([query])[0]
    results = collection.query(query_embeddings=[query_embedding], n_results=top_k)
    return results["documents"]

