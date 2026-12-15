import os
import json
from pathlib import Path
from typing import Dict, Any


class TitanContext:
    """Manages global application state, system configurations, and cross-module access."""

    def __init__(self) -> None:
        self.base_dir: Path = Path(__file__).resolve().parent.parent
        self.config: Dict[str, Any] = {}
        self.load_configuration()

    def load_configuration(self) -> None:
        """Loads configuration maps securely from local JSON files."""
        config_path = self.base_dir / "config" / "settings.json"
        try:
            if config_path.exists():
                with open(config_path, "r", encoding="utf-8") as f:
                    self.config = json.load(f)
            else:
                self.config = {"app_name": "TITAN", "ui": {"default_theme": "iron_blue"}}
        except Exception as e:
            print(f"[CRITICAL] Failed to load settings configuration: {e}")
            self.config = {"app_name": "TITAN", "ui": {"default_theme": "iron_blue"}}

    def get_setting(self, key_path: str, default: Any = None) -> Any:
        """Retrieves deeply nested configuration items using dot notation paths."""
        keys = key_path.split(".")
        val: Any = self.config
        for k in keys:
            if isinstance(val, dict) and k in val:
                val = val[k]
            else:
                return default
        return val