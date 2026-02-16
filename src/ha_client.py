import httpx
from typing import Optional

class HomeAssistantClient:
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }

    async def check_api_status(self) -> bool:
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(f"{self.base_url}/api/", headers=self.headers)
                return response.status_code == 200
            except httpx.RequestError:
                return False

    async def get_entity_state(self, entity_id: str) -> Optional[dict]:
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"{self.base_url}/api/states/{entity_id}", 
                    headers=self.headers
                )
                if response.status_code == 200:
                    return response.json()
                return None
            except httpx.RequestError:
                return None

    async def call_service(self, domain: str, service: str, service_data: Optional[dict] = None) -> bool:
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    f"{self.base_url}/api/services/{domain}/{service}",
                    headers=self.headers,
                    json=service_data or {}
                )
                return response.status_code == 200
            except httpx.RequestError:
                return False
