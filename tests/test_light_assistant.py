import pytest
from src.graph import create_graph
from src.state import HomeState
from unittest.mock import patch, MagicMock

@pytest.fixture(autouse=True)
def mock_memory_manager():
    with patch("src.graph.MemoryManager") as mock:
        instance = mock.return_value
        instance.get_relevant_preferences.return_value = []
        yield instance

@pytest.mark.asyncio
async def test_light_assistant_turn_on():
    graph = create_graph()
    initial_state = HomeState()
    # Populate state with motion in Cucina and low luminosity
    initial_state.lighting.rooms["cucina"] = {
        "motion": True,
        "luminosity": 5.0,
        "status": "off"
    }
    
    result = await graph.ainvoke(initial_state)
    
    assert any(cmd["entity_id"] == "light.cucina_luce" and cmd["action"] == "turn_on" for cmd in result["commands"])
    assert any(cmd["entity_id"] == "light.sala_da_pranzo_luce" and cmd["action"] == "turn_on" for cmd in result["commands"])

@pytest.mark.asyncio
async def test_light_assistant_turn_off():
    graph = create_graph()
    initial_state = HomeState()
    # Populate state with no motion but lights are currently ON
    initial_state.lighting.rooms["cucina"] = {
        "motion": False,
        "status": "on"
    }
    
    result = await graph.ainvoke(initial_state)
    
    assert any(cmd["entity_id"] == "light.cucina_luce" and cmd["action"] == "turn_off" for cmd in result["commands"])
    assert any(cmd["entity_id"] == "light.sala_da_pranzo_luce" and cmd["action"] == "turn_off" for cmd in result["commands"])

@pytest.mark.asyncio
async def test_light_assistant_stay_on_if_occupato():
    graph = create_graph()
    initial_state = HomeState()
    # No motion, but manual occupancy flag is set to True
    initial_state.lighting.rooms["cucina"] = {
        "motion": False,
        "occupato": True,
        "status": "on"
    }
    
    result = await graph.ainvoke(initial_state)
    
    # Should NOT turn off because occupato is True
    assert not any(cmd["action"] == "turn_off" for cmd in result["commands"])

@pytest.mark.asyncio
async def test_light_assistant_adaptive_threshold(mock_memory_manager):
    graph = create_graph()
    initial_state = HomeState()
    
    # Scenario: Luminosity is 15.0 (higher than default 10.0)
    # But user preferences in memory suggest they want lights ON at this level
    initial_state.lighting.rooms["cucina"] = {
        "motion": True,
        "luminosity": 15.0,
        "status": "off"
    }
    
    # Mock MemoryManager to return a preference for higher luminosity
    mock_pref = {"luminosity": 20.0, "action": "turn_on"}
    mock_memory_manager.get_relevant_preferences.return_value = [mock_pref]
    
    result = await graph.ainvoke(initial_state)
    
    # Should turn ON because 15.0 < 20.0 (learned threshold)
    assert any(cmd["action"] == "turn_on" for cmd in result["commands"])

@pytest.mark.asyncio
async def test_light_assistant_detect_correction(mock_memory_manager):
    graph = create_graph()
    initial_state = HomeState()
    
    # Scenario: Agent wants to turn OFF (no motion), but user pressed button to turn ON
    initial_state.lighting.rooms["cucina"] = {
        "motion": False,
        "status": "off",
        "last_button_event": {"action": "press", "button": 1, "timestamp": "2026-02-17T01:00:00"},
        "luminosity": 15.0
    }
    
    await graph.ainvoke(initial_state)
    
    # Check if store_correction was called
    assert mock_memory_manager.store_correction.called
