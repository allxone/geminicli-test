import os
import asyncio
from dotenv import load_dotenv
from src.ha_client import HomeAssistantClient
import httpx

# Load environment variables from .env file
load_dotenv()

async def list_entities(client: HomeAssistantClient):
    """Fetch all states to list available entities."""
    async with httpx.AsyncClient() as http_client:
        try:
            response = await http_client.get(
                f"{client.base_url}/api/states", 
                headers=client.headers
            )
            if response.status_code == 200:
                return response.json()
            return []
        except httpx.RequestError:
            return []

async def main():
    ha_url = os.getenv("HA_URL")
    ha_token = os.getenv("HA_TOKEN")

    if not ha_url or not ha_token:
        print("Error: HA_URL or HA_TOKEN not found in environment variables.")
        return

    print(f"Connecting to Home Assistant at {ha_url}...")
    client = HomeAssistantClient(ha_url, ha_token)

    is_connected = await client.check_api_status()
    if is_connected:
        print("Successfully connected to Home Assistant API!")
        
        entities = await list_entities(client)
        print(f"Found {len(entities)} entities.")
        
        # Summary of interesting domains
        domains = {}
        for entity in entities:
            domain = entity["entity_id"].split(".")[0]
            domains[domain] = domains.get(domain, 0) + 1
        
        print("\nEntity Summary by Domain:")
        for domain, count in sorted(domains.items(), key=lambda x: x[1], reverse=True):
            print(f"- {domain}: {count}")
            
        # Example: List first 5 light entities
        lights = [e["entity_id"] for e in entities if e["entity_id"].startswith("light.")]
        if lights:
            print("\nFirst 5 lights found:")
            for light in lights[:5]:
                print(f"- {light}")
    else:
        print("Failed to connect to Home Assistant API. Check your URL and Token.")

if __name__ == "__main__":
    asyncio.run(main())
