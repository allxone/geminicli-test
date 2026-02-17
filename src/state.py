from typing import Dict, Any, List
from pydantic import BaseModel, Field

class LightingState(BaseModel):
    rooms: Dict[str, Any] = Field(default_factory=dict)

class ClimateState(BaseModel):
    rooms: Dict[str, Any] = Field(default_factory=dict)

class PowerState(BaseModel):
    current_consumption: float = 0.0

class HomeState(BaseModel):
    lighting: LightingState = Field(default_factory=LightingState)
    climate: ClimateState = Field(default_factory=ClimateState)
    power: PowerState = Field(default_factory=PowerState)
    commands: List[Dict[str, Any]] = Field(default_factory=list)
