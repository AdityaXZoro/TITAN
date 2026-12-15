# widgets/clock.py
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QLabel
from PySide6.QtCore import QTimer, QDateTime, Qt
from widgets.base import DraggableWidgetContainer


class ChronosClockWidget(DraggableWidgetContainer):
    """Live-updating atomic chronometer widget component."""

    def __init__(self, parent=None) -> None:
        super().__init__("CHRONOS // ATOMIC CLOCK", parent)
        self.init_content()

    def init_content(self) -> None:
        time_layout = QHBoxLayout()
        time_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        time_layout.setSpacing(4)

        self.time_lbl = QLabel("00:00")
        self.time_lbl.setObjectName("clockDisplay")

        self.seconds_lbl = QLabel(":00")
        self.seconds_lbl.setObjectName("clockSeconds")

        time_layout.addWidget(self.time_lbl)
        time_layout.addWidget(self.seconds_lbl)
        self.content_layout.addLayout(time_layout)

        # Meta Date Banner Substring
        self.date_lbl = QLabel("LOADING CALENDAR MATRIX...")
        self.date_lbl.setStyleSheet("font-size: 11px; font-weight: 500; text-align: center;")
        self.date_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.content_layout.addWidget(self.date_lbl)

        # Connect real-time ticking scheduler
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def update_time(self) -> None:
        now = QDateTime.currentDateTime()
        self.time_lbl.setText(now.toString("hh:mm"))
        self.seconds_lbl.setText(now.toString(":ss"))
        self.date_lbl.setText(now.toString("dddd // MMMM dd, yyyy").upper())