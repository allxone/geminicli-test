# Implementation Plan: Light Assistant Pilot (Cucina & Sala Da Pranzo)

## Phase 1: Memory Persistence (ChromaDB Integration) [checkpoint: 71cb7f3]
- [x] Task: ChromaDB Setup [8dee289]
    - [x] Write Tests: Ensure ChromaDB can initialize and store/retrieve simple preference vectors
    - [x] Implement Feature: Create a `MemoryManager` class to wrap ChromaDB operations
- [x] Task: Preference Schema Definition [ec246c4]
    - [x] Write Tests: Validate the metadata schema for storing "corrections" (timestamp, luminosity, presence, entity_id)
    - [x] Implement Feature: Define the vector schema for light preferences
- [x] Task: Conductor - User Manual Verification 'Memory Persistence' (Protocol in workflow.md) [71cb7f3]

## Phase 2: LangGraph Integration (Light Assistant Node) [checkpoint: 6e6d444]
- [x] Task: Light Assistant Node Implementation [8c0dc7c]
    - [x] Write Tests: Ensure the `light_assistant` node correctly processes state and returns commands
    - [x] Implement Feature: Add the `light_assistant` node to the existing graph foundation
- [x] Task: State Expansion [8c0dc7c]
    - [x] Write Tests: Validate that the shared state correctly holds data for the Cucina zone
    - [x] Implement Feature: Update `HomeState` to include detailed luminosity and presence flags for the pilot zone
- [x] Task: Conductor - User Manual Verification 'LangGraph Integration' (Protocol in workflow.md) [6e6d444]

## Phase 3: Automation Logic & Home Assistant Coordination [checkpoint: 47f327c]
- [x] Task: Presence-Based Lighting Logic [eecaf01]
    - [x] Write Tests: Mock HA states and verify the agent triggers `turn_on`/`turn_off` correctly
    - [x] Implement Feature: Implement the core logic for `binary_sensor.cucina_picomotion` and `input_boolean.cucina_occupato`
- [x] Task: Adaptive Luminosity Control [e59f575]
    - [x] Write Tests: Verify lights only turn on if luminosity is below the current learned threshold
    - [x] Implement Feature: Integrate real luminosity sensor data into the decision logic
- [x] Task: Conductor - User Manual Verification 'Automation Logic' (Protocol in workflow.md) [47f327c]

## Phase 4: Learning System (Manual Overrides) [checkpoint: 3907198]
- [x] Task: Override Detection [c84fcac]
    - [x] Write Tests: Ensure `event.cucina_switch_button_*` events are captured and identified as "corrections"
    - [x] Implement Feature: Implement the override listener using the `HomeAssistantClient`
- [x] Task: Reinforcement Learning Implementation [c84fcac]
    - [x] Write Tests: Verify that successive manual overrides shift the activation threshold in ChromaDB
    - [x] Implement Feature: Create the feedback loop that updates preference weights based on user corrections
- [x] Task: Conductor - User Manual Verification 'Learning System' (Protocol in workflow.md) [3907198]

## Phase 5: Final Pilot Integration [checkpoint: 4803537]
- [x] Task: Pilot Deployment [1f34a3a]
    - [x] Write Tests: Integration test for the full cycle (Motion -> Light -> Manual Override -> Threshold Shift)
    - [x] Implement Feature: Finalize `main.py` to run the Light Assistant pilot in the background
- [x] Task: Conductor - User Manual Verification 'Final Pilot Integration' (Protocol in workflow.md) [4803537]
