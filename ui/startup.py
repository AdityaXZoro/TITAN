# ui/startup.py
from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QFrame, QLabel, QTextEdit, QProgressBar
from PySide6.QtCore import Qt
from ui.styles import SciFiStyles
from typing import Dict


class StartupWindow(QMainWindow):
    """The premium sci-fi initialization and loading launcher window."""

    def __init__(self, colors: Dict[str, str]) -> None:
        super().__init__()
        self.colors = colors  # Stash the theme palette data
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.resize(500, 360)
        self.init_ui()

    def init_ui(self) -> None:
        # Dynamically inject the themed launcher style rule
        self.setStyleSheet(SciFiStyles.get_launcher_style(self.colors))

        main_widget = QWidget(self)
        self.setCentralWidget(main_widget)
        layout = QVBoxLayout(main_widget)
        layout.setContentsMargins(20, 20, 20, 20)

        frame = QFrame()
        frame.setObjectName("mainFrame")
        frame_layout = QVBoxLayout(frame)
        frame_layout.setContentsMargins(25, 25, 25, 25)
        frame_layout.setSpacing(15)

        self.logo_label = QLabel("T I T A N")
        self.logo_label.setObjectName("logoLabel")
        self.logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        frame_layout.addWidget(self.logo_label)

        self.sub_label = QLabel("SYSTEM COGNITION ENGINE v1.0")
        self.sub_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.sub_label.setStyleSheet(
            f"color: {self.colors['accent_primary']}; font-size: 10px; font-weight: bold; letter-spacing: 1px;")
        frame_layout.addWidget(self.sub_label)

        self.log_terminal = QTextEdit()
        self.log_terminal.setObjectName("logTerminal")
        self.log_terminal.setReadOnly(True)
        self.log_terminal.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.log_terminal.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        frame_layout.addWidget(self.log_terminal)

        self.status_label = QLabel("Initializing primary matrix...")
        self.status_label.setObjectName("statusLabel")
        frame_layout.addWidget(self.status_label)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        frame_layout.addWidget(self.progress_bar)

        layout.addWidget(frame)

    def append_log(self, text: str) -> None:
        self.log_terminal.append(f">> {text}")
        sb = self.log_terminal.verticalScrollBar()
        sb.setValue(sb.maximum())