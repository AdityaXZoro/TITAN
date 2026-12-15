# media/visualizer_widget.py
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QPainter, QColor, QLinearGradient
from media.audio_thread import AudioCaptureThread
from typing import Dict, List


class NeonBarsCanvas(QWidget):
    """Custom paint layer canvas that draws glowing hardware audio bars."""

    def __init__(self, num_bars: int, colors: Dict[str, str]) -> None:
        super().__init__()
        self.num_bars = num_bars
        self.colors = colors
        self.bar_values: List[int] = [5] * num_bars

    @Slot(list)
    def update_bars(self, values: List[int]) -> None:
        self.bar_values = values
        self.update()  # Force repaint canvas call block trigger

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        width = self.width()
        height = self.height()
        spacing = 6

        # Calculate dynamic widths for each bar based on active geometry bounds
        total_spacers_width = spacing * (self.num_bars - 1)
        bar_width = int((width - total_spacers_width) / self.num_bars)

        glow_color = QColor(self.colors.get('accent_glow', '#00D2FF'))
        base_color = QColor(self.colors.get('accent_primary', '#0078FF'))

        for i in range(self.num_bars):
            # Calculate pixel heights based on percentages emitted from our tracking thread
            percentage = self.bar_values[i] / 100.0
            rect_height = int(height * percentage)

            x = i * (bar_width + spacing)
            y = height - rect_height

            # Create a gorgeous cyberpunk gradient from primary accent to glow accent
            gradient = QLinearGradient(x, y + rect_height, x, y)
            gradient.setColorAt(0.0, base_color)
            gradient.setColorAt(1.0, glow_color)

            painter.setBrush(gradient)
            painter.setPen(Qt.PenStyle.NoPen)

            # Draw rounded rectangles for that high-tech visual aesthetic
            painter.drawRoundedRect(x, y, bar_width, rect_height, 4, 4)

        painter.end()


class TitanVisualizerView(QWidget):
    """The central Audio Matrix view layout container."""

    def __init__(self, colors: Dict[str, str]) -> None:
        super().__init__()
        self.colors = colors
        self.num_bars = 20
        self.init_ui()

        # Spin up background audio listener thread
        self.audio_thread = AudioCaptureThread(num_bars=self.num_bars)
        self.audio_thread.audio_data_ready.connect(self.canvas.update_bars)
        self.audio_thread.start()

    def init_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(15)

        header_lbl = QLabel("CYBER-DECK AUDIO MATRIX")
        header_lbl.setObjectName("sectionHeader")
        layout.addWidget(header_lbl)

        status_lbl = QLabel("STREAM ROUTER: ACTIVE // CAPTURING SOUND DEVICE VOLTAGE FREQUENCIES")
        status_lbl.setStyleSheet(
            f"color: {self.colors['text_muted']}; font-size: 11px; font-weight: bold; font-family: monospace;")
        layout.addWidget(status_lbl)

        # Instantiate paint canvas and embed onto view layout structure
        self.canvas = NeonBarsCanvas(self.num_bars, self.colors)
        layout.addWidget(self.canvas, stretch=1)

    def closeEvent(self, event) -> None:
        self.audio_thread.stop()
        if event:
            super().closeEvent(event)