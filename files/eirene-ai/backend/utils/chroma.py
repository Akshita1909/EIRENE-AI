import chromadb
from chromadb.config import Settings
import os

_client = None
_collection = None

def init_chroma():
    global _client, _collection
    _client = chromadb.Client(Settings(
        chroma_db_impl="duckdb+parquet",
        persist_directory=os.getenv("CHROMA_PERSIST_DIR", "./chroma_data"),
        anonymized_telemetry=False
    ))
    _collection = _client.get_or_create_collection(
        name="eirene_messages",
        metadata={"hnsw:space": "cosine"}
    )

def get_collection():
    return _collection

def store_message_embedding(message_id: str, user_id: str, content: str, role: str):
    """Store a message embedding in ChromaDB for semantic memory retrieval."""
    col = get_collection()
    col.upsert(
        documents=[content],
        ids=[message_id],
        metadatas=[{"user_id": user_id, "role": role}]
    )

def retrieve_relevant_memories(user_id: str, query: str, n_results: int = 5) -> list[str]:
    """Retrieve semantically similar past messages for context injection."""
    col = get_collection()
    try:
        results = col.query(
            query_texts=[query],
            n_results=n_results,
            where={"user_id": user_id}
        )
        return results["documents"][0] if results["documents"] else []
    except Exception:
        return []
