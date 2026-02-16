import pytest
import respx
from httpx import Response
from src.ha_client import HomeAssistantClient

@pytest.mark.asyncio
async def test_client_authentication_success():
    url = "http://192.168.86.250:8123"
    token = "fake_token"
    
    with respx.mock(base_url=url) as respx_mock:
        respx_mock.get("/api/").mock(return_value=Response(200, json={"message": "API running."}))
        
        client = HomeAssistantClient(base_url=url, token=token)
        is_running = await client.check_api_status()
        
        assert is_running is True
        assert respx_mock.calls.last.request.headers["Authorization"] == f"Bearer {token}"

@pytest.mark.asyncio
async def test_client_authentication_failure():
    url = "http://192.168.86.250:8123"
    token = "invalid_token"
    
    with respx.mock(base_url=url) as respx_mock:
        respx_mock.get("/api/").mock(return_value=Response(401))
        
        client = HomeAssistantClient(base_url=url, token=token)
        is_running = await client.check_api_status()
        
        assert is_running is False
