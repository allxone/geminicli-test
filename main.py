import os
import asyncio
import logging
from dotenv import load_dotenv
from src.ha_client import HomeAssistantClient
from src.graph import create_graph
from src.state import HomeState

# Setup logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger("home_agent")

# Load environment variables
load_dotenv()

async def fetch_room_state(client: HomeAssistantClient, room: str) -> dict:
    """Fetches sensor states for a specific room from HA."""
    if room == "cucina":
        # Mapping for pilot zone
        motion_state = await client.get_entity_state("binary_sensor.cucina_picomotion")
        occupancy_state = await client.get_entity_state("input_boolean.cucina_occupato")
        light_state = await client.get_entity_state("light.cucina_luce")
        
        # Note: We don't have a specific luminosity sensor entity yet in the HA discovery list 
        # but we found sensor.ambiente_cucina_humidity/temperature. 
        # For pilot, we'll assume a dummy or try to find a real one if available.
        # Let's use a fixed value or look for 'illuminance' in future.
        
        return {
            "motion": motion_state.get("state") == "on" if motion_state else False,
            "occupato": occupancy_state.get("state") == "on" if occupancy_state else False,
            "status": light_state.get("state") if light_state else "off",
            "luminosity": 5.0, # Placeholder for real sensor
            "last_button_event": None # We would need to poll /api/events or use websocket
        }
    return {}

async def execute_commands(client: HomeAssistantClient, commands: list):
    """Sends commands back to Home Assistant."""
    for cmd in commands:
        entity_id = cmd["entity_id"]
        action = cmd["action"]
        domain = entity_id.split(".")[0]
        service = "turn_on" if action == "turn_on" else "turn_off"
        
        logger.info(f"Executing HA Service: {domain}.{service} for {entity_id}")
        await client.call_service(domain, service, {"entity_id": entity_id})

async def main():
    ha_url = os.getenv("HA_URL")
    ha_token = os.getenv("HA_TOKEN")

    if not ha_url or not ha_token:
        logger.error("HA_URL or HA_TOKEN not found in environment variables.")
        return

    client = HomeAssistantClient(ha_url, ha_token)
    graph = create_graph()
    
    logger.info("Home Agent Light Assistant Pilot Started.")

    while True:
        try:
            # 1. Gather current state
            cucina_state = await fetch_room_state(client, "cucina")
            
            # 2. Build HomeState
            current_state = HomeState()
            current_state.lighting.rooms["cucina"] = cucina_state
            
            # 3. Process through Graph
            result = await graph.ainvoke(current_state)
            
            # 4. Execute Commands
            if result.get("commands"):
                await execute_commands(client, result["commands"])
                
            # Wait for next cycle
            await asyncio.sleep(10) 
            
        except Exception as e:
            logger.error(f"Error in main loop: {e}")
            await asyncio.sleep(30)

if __name__ == "__main__":
    asyncio.run(main())
