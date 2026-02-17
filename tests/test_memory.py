import pytest
import os
from src.memory import MemoryManager
import numpy as np
from chromadb.api.types import Documents, Embeddings, EmbeddingFunction

class DummyEmbeddingFunction(EmbeddingFunction):
    def __call__(self, input: Documents) -> Embeddings:
        # Return a random vector for each input document
        return [np.random.rand(128).tolist() for _ in input]
    
    def name(self) -> str:
        return "dummy"

def test_memory_manager_initialization():
    manager = MemoryManager(in_memory=True, embedding_function=DummyEmbeddingFunction())
    assert manager is not None

def test_store_and_retrieve_preference():
    manager = MemoryManager(in_memory=True, embedding_function=DummyEmbeddingFunction())
    
    preference_data = {
        "user": "Stefano",
        "room": "Cucina",
        "action": "turn_on",
        "luminosity": 150.0,
        "hour": 19
    }
    
    manager.store_correction(
        entity_id="light.cucina_luce",
        metadata=preference_data
    )
    
    results = manager.get_relevant_preferences(
        query_text="dinner time in kitchen",
        n_results=1
    )
    
    assert len(results) > 0
    assert results[0]["room"] == "Cucina"
    assert results[0]["user"] == "Stefano"
