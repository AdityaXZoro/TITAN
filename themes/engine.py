# themes/engine.py
import os
import json
from typing import Dict, List


class ThemeEngine:
    """Manages global application color palettes and persistent configuration ledger states."""

    def __init__(self, config_filepath: str = "config/settings.json",
                 palettes_filepath: str = "themes/palettes.json") -> None:
        # Save structural file path endpoints internally
        self.config_path = config_filepath
        self.palettes_path = palettes_filepath
        self.themes: Dict[str, Dict[str, str]] = {}
        self.active_theme_name = "IRON_BLUE"

        # Pull profile tables directly out from asset disk paths
        self.load_palettes()
        self.load_active_theme_setting()

    def load_palettes(self) -> None:
        """Loads available sci-fi color tokens from the JSON palettes ledger."""
        try:
            if os.path.exists(self.palettes_path):
                with open(self.palettes_path, 'r', encoding='utf-8') as f:
                    self.themes = json.load(f)
            else:
                # Absolute baseline fallback structure if file lookup drops out
                self.themes = {
                    "IRON_BLUE": {
                        "theme_name": "IRON_BLUE",
                        "bg_dark": "#0A0F1D", "bg_card": "#12192C", "border": "#1E294B",
                        "text_primary": "#E2E8F0", "text_muted": "#64748B",
                        "accent_primary": "#0078FF", "accent_glow": "#00D2FF"
                    }
                }
        except Exception as e:
            print(f"[THEME ERROR] Failed loading palettes ledger: {e}")

    def load_active_theme_setting(self) -> None:
        """Reads configuration maps to restore previous desktop canvas choices."""
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    self.active_theme_name = config.get("theme", "IRON_BLUE")
        except Exception as e:
            print(f"[CONFIG ERROR] Failed loading active theme parameters: {e}")

    def get_colors(self) -> Dict[str, str]:
        """Returns the token dictionary map associated with the active theme profile."""
        if not self.themes:
            return {
                "theme_name": "IRON_BLUE",
                "bg_dark": "#0A0F1D", "bg_card": "#12192C", "border": "#1E294B",
                "text_primary": "#E2E8F0", "text_muted": "#64748B",
                "accent_primary": "#0078FF", "accent_glow": "#00D2FF"
            }
        return self.themes.get(self.active_theme_name, next(iter(self.themes.values())))

    def get_available_themes(self) -> List[str]:
        """Returns a list of all registered theme profile names."""
        return list(self.themes.keys())

    def set_active_theme(self, theme_name: str) -> None:
        """Swaps the active profile variable and flushes parameters out to settings disk."""
        if theme_name in self.themes:
            self.active_theme_name = theme_name
            try:
                config = {}
                if os.path.exists(self.config_path):
                    with open(self.config_path, 'r', encoding='utf-8') as f:
                        config = json.load(f)

                config["theme"] = theme_name
                with open(self.config_path, 'w', encoding='utf-8') as f:
                    json.dump(config, f, indent=4)
            except Exception as e:
                print(f"[CONFIG ERROR] Failed saving active theme state: {e}")