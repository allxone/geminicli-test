import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any, Optional, Union
import os
from pydantic import BaseModel, Field, ValidationError
from datetime import datetime

class PreferenceMetadata(BaseModel):
    """Schema for user preference metadata."""
    entity_id: str
    room: str
    action: str
    luminosity: float
    presence: int  # Store as 0 or 1 for better DB compatibility
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
    user: Optional[str] = "unknown"
    hour: int = Field(default_factory=lambda: datetime.now().hour)

    @classmethod
    def from_dict(cls, entity_id: str, data: Dict[str, Any]):
        # Work on a copy to avoid side effects
        data_copy = data.copy()
        # Convert boolean presence to int if necessary
        if "presence" in data_copy and isinstance(data_copy["presence"], bool):
            data_copy["presence"] = 1 if data_copy["presence"] else 0
        elif "presence" not in data_copy:
            data_copy["presence"] = 1  # Default to present
        return cls(entity_id=entity_id, **data_copy)

class MemoryManager:
    """Manages agent memory and user preferences using ChromaDB."""

    def __init__(self, persist_directory: Optional[str] = "./chroma_db", collection_name: str = "user_preferences", embedding_function: Optional[Any] = None, in_memory: bool = False):
        if in_memory:
            self.client = chromadb.EphemeralClient()
        else:
            self.client = chromadb.PersistentClient(path=persist_directory)
            
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"},
            embedding_function=embedding_function
        )

    def store_correction(self, entity_id: str, metadata: Dict[str, Any]):
        """Stores a user manual correction as a memory vector."""
        # Validate metadata schema
        pref = PreferenceMetadata.from_dict(entity_id=entity_id, data=metadata)
        validated_metadata = pref.model_dump()
        
        content = (
            f"User override for {validated_metadata['entity_id']} in {validated_metadata['room']}. "
            f"Action: {validated_metadata['action']}, Luminosity: {validated_metadata['luminosity']}"
        )
        
        self.collection.add(
            documents=[content],
            metadatas=[validated_metadata],
            ids=[f"{entity_id}_{os.urandom(4).hex()}"]
        )

    def get_relevant_preferences(self, query_text: str, n_results: int = 5, where: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Retrieves relevant user preferences based on current context."""
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results,
            where=where
        )
        if results and results.get("metadatas"):
            return results["metadatas"][0]
        return []
