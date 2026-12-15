# system/view.py
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame
from PySide6.QtCore import Slot
from typing import Dict
from system.monitor import SystemMonitorWorker

import matplotlib

matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class TelemetryGraphCanvas(FigureCanvas):
    """Embedded Matplotlib surface tracking running historical data loads."""

    def __init__(self, colors: Dict[str, str], width=5, height=3, dpi=100) -> None:
        # Construct figure using dark sci-fi background tokens
        self.fig = Figure(figsize=(width, height), dpi=dpi, facecolor=colors['bg_card'])
        super().__init__(self.fig)

        self.ax = self.fig.add_subplot(111)
        self.ax.set_facecolor(colors['bg_dark'])

        # Style grid axes
        self.ax.tick_params(colors=colors['text_muted'], labelsize=9)
        self.ax.grid(True, color=colors['border'], linestyle=':', linewidth=0.5)
        self.ax.set_ylim(0, 100)

        # Historical arrays
        self.cpu_history = [0] * 30
        self.ram_history = [0] * 30

        # Plot visual streams
        self.cpu_line, = self.ax.plot(self.cpu_history, color=colors['accent_glow'], label='CPU %', linewidth=2)
        self.ram_line, = self.ax.plot(self.ram_history, color=colors['accent_primary'], label='RAM %', linewidth=2)

        legend = self.ax.legend(loc='upper left', facecolor=colors['bg_card'], edgecolor=colors['border'])
        for text in legend.get_texts():
            text.set_color(colors['text_primary'])

    def append_data(self, cpu: float, ram: float) -> None:
        """Appends metric parameters and triggers canvas repaints."""
        self.cpu_history.pop(0)
        self.cpu_history.append(cpu)

        self.ram_history.pop(0)
        self.ram_history.append(ram)

        self.cpu_line.set_ydata(self.cpu_history)
        self.ram_line.set_ydata(self.ram_history)

        self.draw()


class SystemMonitorView(QWidget):
    """The real-time operational analytics dashboard view module."""

    def __init__(self, colors: Dict[str, str]) -> None:
        super().__init__()
        self.colors = colors
        self.init_ui()

        # Instantiate background worker thread structures
        self.worker = SystemMonitorWorker()
        self.worker.stats_updated.connect(self.update_telemetry_ui)
        self.worker.start()

    def init_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(15)

        header_lbl = QLabel("SYSTEM METRIC TELEMETRY")
        header_lbl.setObjectName("sectionHeader")
        layout.addWidget(header_lbl)

        # Top Numeric Metrics Strip
        metrics_strip = QHBoxLayout()
        metrics_strip.setSpacing(15)

        self.cpu_box = self._create_metric_card("CPU HARNESS")
        self.ram_box = self._create_metric_card("MEMORY POOL")
        self.disk_box = self._create_metric_card("STORAGE STORAGE")

        metrics_strip.addWidget(self.cpu_box)
        metrics_strip.addWidget(self.ram_box)
        metrics_strip.addWidget(self.disk_box)
        layout.addLayout(metrics_strip)

        # Bottom Graphic Plotting Card Container Frame
        graph_card = QFrame()
        graph_card.setObjectName("telemetryFrame")
        graph_layout = QVBoxLayout(graph_card)
        graph_layout.setContentsMargins(10, 10, 10, 10)

        self.chart = TelemetryGraphCanvas(self.colors)
        graph_layout.addWidget(self.chart)

        layout.addWidget(graph_card, stretch=1)

    def _create_metric_card(self, title: str) -> QFrame:
        card = QFrame()
        card.setObjectName("telemetryFrame")
        card.setFixedHeight(75)
        v_lay = QVBoxLayout(card)
        v_lay.setContentsMargins(15, 10, 15, 10)

        t_lbl = QLabel(title)
        t_lbl.setObjectName("widgetTitle")

        val_lbl = QLabel("READING MATRIX...")
        val_lbl.setObjectName("metricValue")

        v_lay.addWidget(t_lbl)
        v_lay.addWidget(val_lbl)

        # Expose value text access label bound directly onto the container object frame
        card.value_lbl = val_lbl
        return card

    @Slot(dict)
    def update_telemetry_ui(self, data: dict) -> None:
        """Applies fresh thread safe parameter calculations into viewport objects."""
        self.cpu_box.value_lbl.setText(f"COMPRESSION LOAD: {data['cpu_percent']}%")
        self.ram_box.value_lbl.setText(
            f"ALLOCATED: {data['ram_used_gb']} GB / {data['ram_total_gb']} GB ({data['ram_percent']}%)")
        self.disk_box.value_lbl.setText(f"CAPACITY AVAILABLE: {data['disk_free_gb']} GB ({data['disk_percent']}% USED)")

        # Update graph plotting matrix
        self.chart.append_data(data['cpu_percent'], data['ram_percent'])

    def closeEvent(self, event) -> None:
        # Protect termination thread teardowns safely
        self.worker.stop()
        super().closeEvent(event)