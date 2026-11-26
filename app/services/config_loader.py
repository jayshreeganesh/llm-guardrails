import os
from typing import Dict, Any
import yaml

DEFAULT_CONFIG_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "config",
    "rails.yaml",
)


class RailConfigManager:
    """Loads, validates, and serves YAML programmable rail configurations."""

    def __init__(self, config_path: str = DEFAULT_CONFIG_PATH):
        self.config_path = config_path
        self._config: Dict[str, Any] = {}
        self.reload()

    def reload(self) -> Dict[str, Any]:
        with open(self.config_path, "r", encoding="utf-8") as f:
            self._config = yaml.safe_load(f) or {}
        return self._config

    def get_config(self) -> Dict[str, Any]:
        return self._config

    def get_raw_yaml(self) -> str:
        with open(self.config_path, "r", encoding="utf-8") as f:
            return f.read()

    def update_from_yaml(self, yaml_text: str) -> Dict[str, Any]:
        parsed = yaml.safe_load(yaml_text)
        if not isinstance(parsed, dict) or "rails" not in parsed:
            raise ValueError("Invalid guardrails YAML: must contain top-level 'rails' mapping.")
        self._config = parsed
        return self._config


config_manager = RailConfigManager()
