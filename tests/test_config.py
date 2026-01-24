import pytest
import os
import yaml
from unittest.mock import patch, mock_open
from src.config import get_config, validate_config, Config

def test_validate_config_success():
    """Test valid configuration."""
    with patch.dict(os.environ, {"DISCORD_TOKEN": "test_token"}):
        config = validate_config({}, {"channel_id": "123456789", "application_id": "987654321"})
        assert config.discord_token == "test_token"
        assert config.channel_id == 123456789
        assert config.application_id == 987654321

def test_validate_config_missing_token():
    """Test missing DISCORD_TOKEN."""
    with patch.dict(os.environ, {}, clear=True):
         with pytest.raises(ValueError, match="DISCORD_TOKEN not found"):
            validate_config({}, {"channel_id": "123456789", "application_id": "987654321"})

def test_validate_config_missing_channel_id():
    """Test missing channel_id in YAML."""
    with patch.dict(os.environ, {"DISCORD_TOKEN": "test_token"}):
        with pytest.raises(ValueError, match="channel_id not found"):
            validate_config({}, {"application_id": "987654321"})

def test_validate_config_missing_application_id():
    """Test missing application_id in YAML."""
    with patch.dict(os.environ, {"DISCORD_TOKEN": "test_token"}):
        with pytest.raises(ValueError, match="application_id not found"):
            validate_config({}, {"channel_id": "123456789"})

def test_validate_config_invalid_ids():
    """Test non-integer IDs."""
    with patch.dict(os.environ, {"DISCORD_TOKEN": "test_token"}):
        with pytest.raises(ValueError, match="channel_id must be an integer"):
             validate_config({}, {"channel_id": "not-an-int", "application_id": "123"})
        with pytest.raises(ValueError, match="application_id must be an integer"):
             validate_config({}, {"channel_id": "123", "application_id": "not-an-int"})