import os
import asyncio
import httpx
from dotenv import load_dotenv
from src.ha_client import HomeAssistantClient

load_dotenv()

async def find_entities():
    ha_url = os.getenv("HA_URL")
    ha_token = os.getenv("HA_TOKEN")
    if not ha_url or not ha_token:
        print("Missing credentials")
        return
    
    client = HomeAssistantClient(ha_url, ha_token)
    
    async with httpx.AsyncClient() as http_client:
        response = await http_client.get(
            f"{client.base_url}/api/states", 
            headers=client.headers
        )
        entities = response.json()
        
        matches = [
            e["entity_id"] for e in entities 
            if any(term in e["entity_id"].lower() for term in ["cucina", "sala_da_pranzo", "dining"])
        ]
        
        for m in sorted(matches):
            print(m)

if __name__ == "__main__":
    asyncio.run(find_entities())
