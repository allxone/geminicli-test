import pytest
from src.graph import create_graph
from src.state import HomeState

def test_graph_initialization():
    graph = create_graph()
    assert graph is not None

@pytest.mark.asyncio
async def test_graph_execution():
    graph = create_graph()
    initial_state = HomeState()
    result = await graph.ainvoke(initial_state)
    assert result is not None
    # Assuming the minimal graph has at least one node that updates the state
    assert "lighting" in result
