import pytest
import os
import yaml
from unittest.mock import patch, mock_open
from src.config import get_config, validate_config, Config, PlottingConfig, DatabaseConfig

def test_validate_config_success():
    """Test valid configuration with all sections."""
    with patch.dict(os.environ, {"DISCORD_TOKEN": "test_token"}):
        config = validate_config({}, {
            "channel_id": "123456789", 
            "application_id": "987654321",
            "update_interval": "10",
            "plotting": {
                "enabled": True,
                "metrics": ["loss", "accuracy"],
                "interval": 5
            },
            "database": {
                "enabled": True,
                "dsn": "postgres://user@localhost/db",
                "table_name": "custom_table"
            }
        })
        assert config.discord_token == "test_token"
        assert config.channel_id == 123456789
        assert config.application_id == 987654321
        assert config.update_interval == 10
        assert config.plotting.enabled is True
        assert config.plotting.metrics == ["loss", "accuracy"]
        assert config.plotting.interval == 5
        assert config.database.enabled is True
        assert config.database.dsn == "postgres://user@localhost/db"
        assert config.database.table_name == "custom_table"

def test_validate_config_defaults():
    """Test defaults for nested configs."""
    with patch.dict(os.environ, {"DISCORD_TOKEN": "test_token"}):
        config = validate_config({}, {
            "channel_id": "123456789", 
            "application_id": "987654321"
        })
        assert config.plotting.enabled is False
        assert config.plotting.metrics == ["loss"]
        assert config.database.enabled is False