import pytest
from pydantic import ValidationError
from src.state import HomeState, LightingState, ClimateState, PowerState

def test_home_state_initialization():
    state = HomeState(
        lighting=LightingState(rooms={}),
        climate=ClimateState(rooms={}),
        power=PowerState(current_consumption=0.0),
        commands=[]
    )
    assert state.lighting.rooms == {}
    assert state.climate.rooms == {}
    assert state.power.current_consumption == 0.0
    assert state.commands == []

def test_home_state_validation():
    with pytest.raises(ValidationError):
        # Invalid consumption type
        HomeState(
            lighting=LightingState(rooms={}),
            climate=ClimateState(rooms={}),
            power=PowerState(current_consumption="high"),
            commands=[]
        )
