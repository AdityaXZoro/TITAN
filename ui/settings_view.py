# ui/settings_view.py
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QFrame, QPushButton
from PySide6.QtCore import Signal
from typing import Dict


class TitanSettingsView(QWidget):
    """The global hardware profile configuration control deck panel."""
    # Custom signal emitted whenever the user switches the active layout profile
    theme_changed = Signal(str)

    def __init__(self, colors: Dict[str, str], theme_engine) -> None:
        super().__init__()
        self.colors = colors
        self.theme_engine = theme_engine
        self.init_ui()

    def init_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)

        header_lbl = QLabel("SYSTEM CONFIGURATION DECK")
        header_lbl.setObjectName("sectionHeader")
        layout.addWidget(header_lbl)

        # Centralized Settings Container Frame Card
        settings_card = QFrame()
        settings_card.setObjectName("telemetryFrame")
        card_layout = QVBoxLayout(settings_card)
        card_layout.setContentsMargins(20, 20, 20, 20)
        card_layout.setSpacing(15)

        # --- UI Theme Customization Row ---
        theme_row = QHBoxLayout()
        theme_lbl = QLabel("ACTIVE CORE PALETTE PROFILE:")
        theme_lbl.setStyleSheet("font-weight: bold; font-size: 13px;")

        self.theme_selector = QComboBox()
        self.theme_selector.setObjectName("searchField")
        self.theme_selector.setMinimumWidth(200)

        # Pull available palette key tags directly out from registration maps
        available_themes = self.theme_engine.get_available_themes()
        self.theme_selector.addItems(available_themes)

        # Synchronize current index pointer placement match
        current_theme = self.colors.get("theme_name", "IRON_BLUE")
        if current_theme in available_themes:
            self.theme_selector.setCurrentText(current_theme)

        self.theme_selector.currentTextChanged.connect(self.apply_theme_selection)

        theme_row.addWidget(theme_lbl)
        theme_row.addStretch()
        theme_row.addWidget(self.theme_selector)
        card_layout.addLayout(theme_row)

        # --- Subsystem Diagnostics Status row ---
        status_row = QHBoxLayout()
        status_lbl = QLabel("CORE ENCRYPTION PROTOCOLS:")
        status_lbl.setStyleSheet("font-weight: bold; font-size: 13px;")
        status_val = QLabel("AES_256_GCM // ACTIVE")
        status_val.setStyleSheet(f"color: {self.colors['accent_glow']}; font-family: monospace; font-weight: bold;")

        status_row.addWidget(status_lbl)
        status_row.addStretch()
        status_row.addWidget(status_val)
        card_layout.addLayout(status_row)

        layout.addWidget(settings_card)
        layout.addStretch()

    def apply_theme_selection(self, theme_name: str) -> None:
        """Emits our signaling parameters upstream toward main window framework hubs."""
        self.theme_changed.emit(theme_name)

    def update_view_colors(self, new_colors: Dict[str, str]) -> None:
        """Updates internal reference pointers when skin mutations are applied downstream."""
        self.colors = new_colors

        # --- FIXED: Force the visual dropdown list selector to match the new live theme name ---
        current_theme_name = new_colors.get("theme_name", "IRON_BLUE")

        # Temporarily block signals so we don't trigger an accidental infinite loop while changing text
        self.theme_selector.blockSignals(True)
        self.theme_selector.setCurrentText(current_theme_name)
        self.theme_selector.blockSignals(False)