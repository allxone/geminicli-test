# Implementation Plan: System Foundation & Home Assistant Client

## Phase 1: Environment Setup & Project Initialization [checkpoint: 6fb5e76]
- [x] Task: Project Scaffolding with `uv` [e5d8ed6]
    - [x] Initialize Python project with `uv init`
    - [x] Install base dependencies: `langgraph`, `pydantic`, `httpx`, `python-dotenv`, `pytest`, `pytest-cov`, `pytest-asyncio`
- [x] Task: Docker Infrastructure [096172b]
    - [x] Create `Dockerfile` optimized for Raspberry Pi 5 (Python slim image)
    - [x_] Create `.dockerignore`
- [x] Task: Conductor - User Manual Verification 'Environment Setup' (Protocol in workflow.md) [6fb5e76]

## Phase 2: Multi-Agent State Foundation [checkpoint: 5896647]
- [x] Task: LangGraph State Definition [2c057d1]
    - [x] Write Tests: Define and validate the shared state Pydantic model
    - [x] Implement Feature: Create the state model (lighting, climate, power state)
- [x] Task: Minimal Graph Setup [369a0c6]
    - [x] Write Tests: Ensure the graph correctly transitions between nodes
    - [x] Implement Feature: Set up a basic LangGraph state machine with an entry node
- [x] Task: Conductor - User Manual Verification 'State Foundation' (Protocol in workflow.md) [5896647]

## Phase 3: Home Assistant API Client [checkpoint: 0abbdb7]
- [x] Task: Authentication and Base Client [e31444d]
    - [x] Write Tests: Mock HA API and test authentication with Long-Lived Access Token
    - [x] Implement Feature: Create the `HomeAssistantClient` with `httpx` for authenticated requests
- [x] Task: Sensor State Fetching [6b49865]
    - [x] Write Tests: Mock responses for various HA entities (light, binary_sensor, sensor)
    - [x] Implement Feature: Implement `get_entity_state` method in the client
- [x] Task: Service Call Implementation [f845477]
    - [x] Write Tests: Mock HA service calls for lights and climate
    - [x] Implement Feature: Implement `call_service` method for triggering HA actions
- [x] Task: Real Environment Verification [769167a]
    - [x] Implement Feature: Update `main.py` to test real connection and list entities
- [x] Task: Conductor - User Manual Verification 'Home Assistant Client' (Protocol in workflow.md) [0abbdb7]
