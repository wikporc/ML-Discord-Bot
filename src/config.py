import os
import yaml
from dotenv import load_dotenv
from dataclasses import dataclass
from typing import Optional

@dataclass
class Config:
    discord_token: str
    channel_id: int
    application_id: int

def load_env_variables() -> None:
    """Load environment variables from .env file."""
    load_dotenv()

def load_yaml_config(config_path: str = "config.yaml") -> dict:
    """Load configuration from a YAML file."""
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")
    
    with open(config_path, "r") as f:
        return yaml.safe_load(f) or {}

def validate_config(env_vars: dict, yaml_config: dict) -> Config:
    """Validate and merge configuration."""
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise ValueError("DISCORD_TOKEN not found in environment variables.")

    channel_id = yaml_config.get("channel_id")
    if not channel_id:
         raise ValueError("channel_id not found in config.yaml.")
    
    application_id = yaml_config.get("application_id")
    if not application_id:
         raise ValueError("application_id not found in config.yaml.")

    try:
        channel_id_int = int(channel_id)
    except ValueError:
        raise ValueError("channel_id must be an integer.")

    try:
        application_id_int = int(application_id)
    except ValueError:
        raise ValueError("application_id must be an integer.")

    return Config(
        discord_token=token, 
        channel_id=channel_id_int,
        application_id=application_id_int
    )

def get_config(config_path: str = "config.yaml") -> Config:
    """Orchestrate configuration loading."""
    load_env_variables()
    yaml_config = load_yaml_config(config_path)
    return validate_config({}, yaml_config)