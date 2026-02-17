import pytest
from src.graph import create_graph
from src.state import HomeState

@pytest.mark.asyncio
async def test_light_assistant_node_execution():
    graph = create_graph()
    initial_state = HomeState()
    # Populate state with motion in Cucina
    initial_state.lighting.rooms["cucina"] = {
        "motion": True,
        "luminosity": 5.0, # Very dark
        "status": "off"
    }
    
    result = await graph.ainvoke(initial_state)
    
    # Check if light assistant added a command to the state
    # (Assuming we will add a 'commands' list to the state for HA actions)
    assert "commands" in result
    assert any(cmd["entity_id"] == "light.cucina_luce" and cmd["action"] == "turn_on" for cmd in result["commands"])
