import pytest
import asyncio
import uuid
import numpy as np
from src.graph import create_graph
from src.state import HomeState
from src.memory import MemoryManager
from chromadb.api.types import Documents, Embeddings, EmbeddingFunction
import hashlib

class DeterministicEmbeddingFunction(EmbeddingFunction):
    """Returns a deterministic vector based on the hash of the text."""
    def __call__(self, input: Documents) -> Embeddings:
        embeddings = []
        for text in input:
            # Create a 128-dim vector from MD5 hash
            hash_digest = hashlib.md5(text.encode()).digest()
            # Repeat hash to get 128 dimensions (16 bytes * 8)
            vector = np.frombuffer(hash_digest * 8, dtype=np.uint8).astype(float) / 255.0
            embeddings.append(vector.tolist())
        return embeddings
    
    def name(self) -> str: return "deterministic"
    def get_config(self) -> dict: return {"name": "deterministic"}

@pytest.mark.asyncio
async def test_full_pilot_lifecycle():
    collection_name = f"test_integration_{uuid.uuid4().hex}"
    # Use deterministic embeddings for integration test
    embedding_fn = DeterministicEmbeddingFunction()
    memory = MemoryManager(in_memory=True, collection_name=collection_name, embedding_function=embedding_fn)
    graph = create_graph()
    
    # 1. INITIAL STATE: Motion + High Luminosity (15.0 > 10.0) -> Should NOT turn ON
    state1 = HomeState()
    state1.lighting.rooms["cucina"] = {"motion": True, "luminosity": 15.0, "status": "off"}
    
    # Patch MemoryManager to use our integration instance
    from unittest.mock import patch
    with patch("src.graph.MemoryManager", return_value=memory):
        result1 = await graph.ainvoke(state1)
        assert not any(c["action"] == "turn_on" for c in result1["commands"])
        
        # 2. USER OVERRIDE: User forces light ON at 15.0 luminosity
        state2 = HomeState()
        state2.lighting.rooms["cucina"] = {
            "motion": True, 
            "luminosity": 15.0, 
            "status": "off",
            "last_button_event": {"action": "press", "timestamp": "2026-02-17T20:00:00"}
        }
        
        await graph.ainvoke(state2)
        
        # 3. VERIFY LEARNING: Now motion at 15.0 SHOULD trigger light ON
        # We need a query that matches what was stored.
        # Let's check what was stored.
        
        state3 = HomeState()
        state3.lighting.rooms["cucina"] = {"motion": True, "luminosity": 15.0, "status": "off"}
        
        result3 = await graph.ainvoke(state3)
        assert any(c["action"] == "turn_on" for c in result3["commands"])
        print("Integration Success: Agent learned to turn on at 15.0 luminosity.")
