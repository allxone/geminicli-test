# Track Specification: System Foundation & Home Assistant Client

## Overview
This track focuses on setting up the core Python environment, the LangGraph infrastructure for multi-agent state management, and the communication layer with Home Assistant.

## Objectives
- Initialize the Python project using `uv`.
- Define the shared state schema for LangGraph.
- Implement a robust Home Assistant API client to fetch sensor states and send commands.
- Ensure the system can run within a Docker container.

## Requirements
- **LangGraph Integration:** Define a shared state that can hold lighting, climate, and power data.
- **Home Assistant API Client:**
  - Authenticate using a Long-Lived Access Token.
  - Fetch states for sensors (motion, luminosity, temperature, humidity, power).
  - Send service calls (light control, climate control).
- **Environment Management:** Use `.env` files for secrets.
- **TDD:** All core components must have unit tests with >80% coverage.

## Success Criteria
- Successful initialization of the LangGraph state machine.
- Home Assistant API client passes integration tests with mocked responses.
- Dockerfile successfully builds and runs a minimal "Hello World" agent state.
