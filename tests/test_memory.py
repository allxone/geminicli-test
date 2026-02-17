import pytest
import os
import uuid
from src.memory import MemoryManager
import numpy as np
from chromadb.api.types import Documents, Embeddings, EmbeddingFunction
from datetime import datetime
from pydantic import ValidationError

class DummyEmbeddingFunction(EmbeddingFunction):
    def __init__(self):
        pass

    def __call__(self, input: Documents) -> Embeddings:
        # Return a random vector for each input document
        return [np.random.rand(128).tolist() for _ in input]
    
    def name(self) -> str:
        return "dummy"
    
    def get_config(self) -> dict:
        return {"name": "dummy"}

@pytest.fixture
def collection_name():
    return f"test_collection_{uuid.uuid4().hex}"

def test_memory_manager_initialization(collection_name):
    manager = MemoryManager(in_memory=True, collection_name=collection_name, embedding_function=DummyEmbeddingFunction())
    assert manager is not None

def test_store_and_retrieve_preference(collection_name):
    manager = MemoryManager(in_memory=True, collection_name=collection_name, embedding_function=DummyEmbeddingFunction())
    
    preference_data = {
        "room": "Cucina",
        "action": "turn_on",
        "luminosity": 150.0,
        "user": "Stefano",
        "presence": True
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
    assert "timestamp" in results[0]
    assert results[0]["presence"] == 1

def test_preference_schema_validation(collection_name):
    manager = MemoryManager(in_memory=True, collection_name=collection_name, embedding_function=DummyEmbeddingFunction())
    
    # Missing required field 'action'
    invalid_data = {
        "room": "Cucina",
        "luminosity": 10.5,
        "presence": True
    }
    
    with pytest.raises(ValidationError):
        manager.store_correction("light.cucina_luce", invalid_data)

def test_preference_types(collection_name):
    manager = MemoryManager(in_memory=True, collection_name=collection_name, embedding_function=DummyEmbeddingFunction())
    
    # Valid metadata with specific types
    valid_data = {
        "room": "Cucina",
        "action": "turn_off",
        "luminosity": 5.0,
        "presence": False
    }
    
    manager.store_correction("light.cucina_luce", valid_data)
    results = manager.get_relevant_preferences("dark room")
    
    assert results[0]["presence"] == 0
    assert float(results[0]["luminosity"]) == 5.0
