from langgraph.graph import StateGraph, END
from src.state import HomeState
from src.memory import MemoryManager
from typing import Optional

# Default configuration
DEFAULT_LUMINOSITY_THRESHOLD = 10.0

def get_adaptive_threshold(room: str, memory: MemoryManager) -> float:
    """Retrieves learned luminosity threshold from memory."""
    relevant = memory.get_relevant_preferences(f"luminosity threshold for {room}", n_results=1)
    if relevant:
        # Simplistic approach for pilot: take the last relevant luminosity value
        return float(relevant[0].get("luminosity", DEFAULT_LUMINOSITY_THRESHOLD))
    return DEFAULT_LUMINOSITY_THRESHOLD

def entry_node(state: HomeState):
    """Initial node to route to specialized assistants."""
    return state

def light_assistant_node(state: HomeState):
    """Handles lighting logic for all rooms."""
    new_commands = []
    memory = MemoryManager() # In real production, this might be shared or injected
    
    # Process Cucina Pilot
    cucina = state.lighting.rooms.get("cucina")
    if cucina:
        motion = cucina.get("motion", False)
        occupato = cucina.get("occupato", False)
        status = cucina.get("status", "off")
        luminosity = cucina.get("luminosity", 0)
        
        # Adaptive Threshold
        threshold = get_adaptive_threshold("cucina", memory)
        
        # Turn ON Logic
        if (motion or occupato) and status == "off":
            if luminosity < threshold:
                new_commands.append({"entity_id": "light.cucina_luce", "action": "turn_on"})
                new_commands.append({"entity_id": "light.sala_da_pranzo_luce", "action": "turn_on"})
        
        # Turn OFF Logic
        elif not motion and not occupato and status == "on":
            new_commands.append({"entity_id": "light.cucina_luce", "action": "turn_off"})
            new_commands.append({"entity_id": "light.sala_da_pranzo_luce", "action": "turn_off"})
            
    # Append to global command list
    state.commands.extend(new_commands)
    return state

def create_graph():
    workflow = StateGraph(HomeState)
    
    workflow.add_node("entry", entry_node)
    workflow.add_node("light_assistant", light_assistant_node)
    
    workflow.set_entry_point("entry")
    workflow.add_edge("entry", "light_assistant")
    workflow.add_edge("light_assistant", END)
    
    return workflow.compile()
