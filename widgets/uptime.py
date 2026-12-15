# widgets/uptime.py
import time
import psutil
from PySide6.QtWidgets import QLabel
from PySide6.QtCore import QTimer, Qt
from widgets.base import DraggableWidgetContainer


class SystemUptimeWidget(DraggableWidgetContainer):
    """Tracks live machine core deployment parameters and uptime logs."""

    def __init__(self, parent=None) -> None:
        super().__init__("METRICS // SYSTEM UP", parent)
        self.boot_time = psutil.boot_time()
        self.init_content()

    def init_content(self) -> None:
        self.uptime_lbl = QLabel("00d:00h:00m:00s")
        self.uptime_lbl.setObjectName("uptimeDisplay")
        self.uptime_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.content_layout.addWidget(self.uptime_lbl)

        self.cpu_meta = QLabel("CORE TEMPERATURES: SECURE")
        self.cpu_meta.setStyleSheet("font-size: 11px; text-align: center; margin-top: 4px;")
        self.cpu_meta.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.content_layout.addWidget(self.cpu_meta)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.calculate_uptime)
        self.timer.start(1000)
        self.calculate_uptime()

    def calculate_uptime(self) -> None:
        uptime_seconds = int(time.time() - self.boot_time)

        days, rem = divmod(uptime_seconds, 86400)
        hours, rem = divmod(rem, 3600)
        minutes, seconds = divmod(rem, 60)

        self.uptime_lbl.setText(f"{days:02d}d : {hours:02d}h : {minutes:02d}m : {seconds:02d}s")

        # Live append dynamic usage statistics alongside time tracking strings
        cpu_load = psutil.cpu_percent()
        self.cpu_meta.setText(f"CORE WORKLOAD COMPRESSION: {cpu_load}%")