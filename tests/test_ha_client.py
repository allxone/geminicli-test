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

@pytest.mark.asyncio
async def test_get_entity_state_success():
    url = "http://192.168.86.250:8123"
    token = "fake_token"
    entity_id = "sensor.living_room_temperature"
    mock_response = {
        "entity_id": entity_id,
        "state": "22.5",
        "attributes": {"unit_of_measurement": "°C"}
    }
    
    with respx.mock(base_url=url) as respx_mock:
        respx_mock.get(f"/api/states/{entity_id}").mock(return_value=Response(200, json=mock_response))
        
        client = HomeAssistantClient(base_url=url, token=token)
        state = await client.get_entity_state(entity_id)
        
        assert state == mock_response

@pytest.mark.asyncio
async def test_get_entity_state_not_found():
    url = "http://192.168.86.250:8123"
    token = "fake_token"
    entity_id = "sensor.non_existent"
    
    with respx.mock(base_url=url) as respx_mock:
        respx_mock.get(f"/api/states/{entity_id}").mock(return_value=Response(404))
        
        client = HomeAssistantClient(base_url=url, token=token)
        state = await client.get_entity_state(entity_id)
        
        assert state is None

@pytest.mark.asyncio
async def test_call_service_success():
    url = "http://192.168.86.250:8123"
    token = "fake_token"
    domain = "light"
    service = "turn_on"
    service_data = {"entity_id": "light.living_room", "brightness": 255}
    
    with respx.mock(base_url=url) as respx_mock:
        respx_mock.post(f"/api/services/{domain}/{service}").mock(return_value=Response(200, json=[{"entity_id": "light.living_room"}]))
        
        client = HomeAssistantClient(base_url=url, token=token)
        result = await client.call_service(domain, service, service_data)
        
        assert result is True

@pytest.mark.asyncio
async def test_call_service_failure():
    url = "http://192.168.86.250:8123"
    token = "fake_token"
    domain = "light"
    service = "turn_on"
    
    with respx.mock(base_url=url) as respx_mock:
        respx_mock.post(f"/api/services/{domain}/{service}").mock(return_value=Response(500))
        
        client = HomeAssistantClient(base_url=url, token=token)
        result = await client.call_service(domain, service)
        
        assert result is False
