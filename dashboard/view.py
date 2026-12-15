# dashboard/view.py
from PySide6.QtWidgets import QWidget, QVBoxLayout, QFrame, QLabel
from PySide6.QtCore import Qt
from typing import Dict
from widgets.clock import ChronosClockWidget
from widgets.uptime import SystemUptimeWidget


class DashboardView(QWidget):
    """The central premium dashboard environment layout grid."""

    def __init__(self, colors: Dict[str, str]) -> None:
        super().__init__()
        self.colors = colors
        self.init_ui()

    def init_ui(self) -> None:
        # Core vertical containment stacking engine
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(10)

        header_lbl = QLabel("OVERWATCH DASHBOARD")
        header_lbl.setObjectName("sectionHeader")
        self.main_layout.addWidget(header_lbl)

        # Free-floating canvas surface wrapper where widgets live
        self.canvas = QFrame()
        self.canvas.setStyleSheet("background-color: transparent;")
        self.main_layout.addWidget(self.canvas, stretch=1)

        # Instantiate widgets inside the free-floating canvas
        self.clock_widget = ChronosClockWidget(self.canvas)
        self.clock_widget.move(20, 20)  # Initial programmatic positioning coordinates

        self.uptime_widget = SystemUptimeWidget(self.canvas)
        self.uptime_widget.move(320, 20)