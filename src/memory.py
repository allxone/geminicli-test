import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any, Optional
import os

class MemoryManager:
    """Manages agent memory and user preferences using ChromaDB."""

    def __init__(self, persist_directory: Optional[str] = "./chroma_db", embedding_function: Optional[Any] = None, in_memory: bool = False):
        if in_memory:
            self.client = chromadb.EphemeralClient()
        else:
            self.client = chromadb.PersistentClient(path=persist_directory)
            
        self.collection = self.client.get_or_create_collection(
            name="user_preferences",
            metadata={"hnsw:space": "cosine"},
            embedding_function=embedding_function
        )

    def store_correction(self, entity_id: str, metadata: Dict[str, Any]):
        """Stores a user manual correction as a memory vector."""
        content = (
            f"User override for {entity_id} in {metadata.get('room', 'unknown')}. "
            f"Action: {metadata.get('action')}, Luminosity: {metadata.get('luminosity')}"
        )
        
        self.collection.add(
            documents=[content],
            metadatas=[metadata],
            ids=[f"{entity_id}_{os.urandom(4).hex()}"]
        )

    def get_relevant_preferences(self, query_text: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """Retrieves relevant user preferences based on current context."""
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        return results["metadatas"][0] if results["metadatas"] else []
