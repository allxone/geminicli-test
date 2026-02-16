from langgraph.graph import StateGraph, END
from src.state import HomeState

def entry_node(state: HomeState):
    # A simple entry node that does nothing for now
    return state

def create_graph():
    workflow = StateGraph(HomeState)
    
    workflow.add_node("entry", entry_node)
    workflow.set_entry_point("entry")
    workflow.add_edge("entry", END)
    
    return workflow.compile()
