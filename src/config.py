import os
import yaml
from dotenv import load_dotenv
from dataclasses import dataclass, field
from typing import Optional, List

@dataclass
class PlottingConfig:
    enabled: bool = False
    metrics: List[str] = field(default_factory=lambda: ["loss"])
    interval: int = 10

@dataclass
class DatabaseConfig:
    enabled: bool = False
    dsn: str = ""
    table_name: str = "training_metrics"

@dataclass
class Config:
    discord_token: str
    channel_id: int
    application_id: int
    update_interval: int
    plotting: PlottingConfig = field(default_factory=PlottingConfig)
    database: DatabaseConfig = field(default_factory=DatabaseConfig)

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
    
    update_interval = yaml_config.get("update_interval", 30)

    try:
        channel_id_int = int(channel_id)
    except ValueError:
        raise ValueError("channel_id must be an integer.")

    try:
        application_id_int = int(application_id)
    except ValueError:
        raise ValueError("application_id must be an integer.")
    
    try:
        update_interval_int = int(update_interval)
    except ValueError:
        raise ValueError("update_interval must be an integer.")

    # Plotting
    plt_raw = yaml_config.get("plotting", {})
    plotting = PlottingConfig(
        enabled=plt_raw.get("enabled", False),
        metrics=plt_raw.get("metrics", ["loss"]),
        interval=plt_raw.get("interval", 10)
    )

    # Database
    db_raw = yaml_config.get("database", {})
    database = DatabaseConfig(
        enabled=db_raw.get("enabled", False),
        dsn=db_raw.get("dsn", ""),
        table_name=db_raw.get("table_name", "training_metrics")
    )

    return Config(
        discord_token=token, 
        channel_id=channel_id_int,
        application_id=application_id_int,
        update_interval=update_interval_int,
        plotting=plotting,
        database=database
    )

def get_config(config_path: str = "config.yaml") -> Config:
    """Orchestrate configuration loading."""
    load_env_variables()
    yaml_config = load_yaml_config(config_path)
    return validate_config({}, yaml_config)