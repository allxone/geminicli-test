# Track Specification: Light Assistant Pilot (Cucina & Sala Da Pranzo)

## Overview
Implement the first iteration of the Light Assistant focusing on the "Cucina" zone (which logically includes the physical kitchen and the dining area/Sala Da Pranzo). This pilot will establish the core agentic logic for motion-based lighting control, luminosity adjustment, and the reinforcement learning system based on user manual overrides.

## Functional Requirements
- **Zone Coordination:** Treat `light.cucina_luce` and `light.sala_da_pranzo_luce` as a single logical zone with distinct but coordinated behaviors.
- **Presence Detection:** Use `binary_sensor.cucina_picomotion` and `input_boolean.cucina_occupato` to trigger lighting.
- **Adaptive Lighting:** Adjust brightness/state based on external conditions (to be integrated via existing HA luminosity sensors).
- **Reinforcement Learning:** 
    - Monitor `event.cucina_switch_button_1` and `event.cucina_switch_button_2`.
    - If a user manually changes a light state that contradicts the agent's current logic, log this as a "correction".
    - Update internal preference weights (ChromaDB) to shift future thresholds for luminosity and presence for that specific time of day.

## Technical Requirements
- **Persistence:** Use ChromaDB to store learned user preferences and override history.
- **Integration:** Utilize the established `HomeAssistantClient` for all state fetching and service calls.
- **State Machine:** Expand the LangGraph foundation to include a dedicated `light_assistant` node.

## Acceptance Criteria
- Lights in Cucina and Sala Da Pranzo turn on automatically upon motion detection if luminosity is below threshold.
- Lights turn off after a configurable timeout of inactivity.
- Manual overrides via physical buttons are successfully captured and stored in the memory system.
- Successive identical manual overrides result in a measurable shift in the agent's automated activation thresholds.

## Out of Scope
- Control of other rooms (Soggiorno, Studio, etc.) in this track.
- Integration with external weather forecasts (reserved for Climate Assistant).
