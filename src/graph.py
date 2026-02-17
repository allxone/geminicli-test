from langgraph.graph import StateGraph, END
from src.state import HomeState

def entry_node(state: HomeState):
    """Initial node to route to specialized assistants."""
    return state

def light_assistant_node(state: HomeState):
    """Handles lighting logic for all rooms."""
    new_commands = []
    
    # Process Cucina Pilot
    cucina = state.lighting.rooms.get("cucina")
    if cucina and cucina.get("motion"):
        # Logic: if motion and dark, turn on
        if cucina.get("luminosity", 0) < 10 and cucina.get("status") == "off":
            new_commands.append({
                "entity_id": "light.cucina_luce",
                "action": "turn_on"
            })
            new_commands.append({
                "entity_id": "light.sala_da_pranzo_luce",
                "action": "turn_on"
            })
            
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
