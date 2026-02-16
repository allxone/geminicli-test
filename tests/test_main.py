import pytest
import os
from unittest.mock import patch, MagicMock
from main import main

@pytest.mark.asyncio
async def test_main_no_env(capsys):
    with patch.dict(os.environ, {}, clear=True):
        await main()
        captured = capsys.readouterr()
        assert "Error: HA_URL or HA_TOKEN not found" in captured.out

@pytest.mark.asyncio
async def test_main_with_env(capsys):
    with patch.dict(os.environ, {"HA_URL": "http://localhost:8123", "HA_TOKEN": "fake"}):
        with patch("src.ha_client.HomeAssistantClient.check_api_status", return_value=True):
            with patch("main.list_entities", return_value=[{"entity_id": "light.test"}]):
                await main()
                captured = capsys.readouterr()
                assert "Successfully connected to Home Assistant API!" in captured.out
                assert "Found 1 entities." in captured.out
