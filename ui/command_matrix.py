# ui/command_matrix.py
from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QTextEdit, QPushButton
from PySide6.QtCore import Qt

# Central Registry: Add any new commands here and the Help screen updates automatically!
TITAN_COMMANDS = {
    "🖥️ TITAN Navigation": [
        ("Go to dashboard", "Switches to the central control panel"),
        ("Go to system monitor", "Opens live CPU, GPU, and RAM telemetry"),
        ("Go to terminal", "Opens the primary command shell"),
        ("Go to audio matrix", "Opens the live audio visualizer"),
        ("Go to AI / Oracle", "Switches to the AI mainframe interface"),
        ("Open spatial / Activate spatial", "Launches the F.R.I.D.A.Y. Hand-Tracking OS"),
    ],
    "🛡️ Security & System Control": [
        ("Lock terminal / Secure station", "Pauses voice listener and locks Windows"),
        ("Exit / Shutdown TITAN", "Safely closes all TITAN systems"),
    ],
    "🌐 Web, Media & Utilities": [
        ("Play [song name]", "Plays a track from your musicLibrary.py"),
        ("Open [Google / YouTube / Chrome]", "Launches apps or websites directly"),
        ("Search [query]", "Searches Google for your query"),
        ("YouTube [query]", "Searches YouTube for your query"),
        ("Tell jokes", "Recites a random programming joke"),
        ("What's the news", "Reads top live news headlines"),
    ],
    "🖐️ Spatial OS Gestures (Inside Spatial Tab)": [
        ("Index Finger Extended", "Air-draws on the canvas (hover left edge for tools)"),
        ("Pinch (Thumb + Index)", "Zooms and interacts with spatial cards"),
        ("Dwell Hover (1 sec)", "Selects sidebar tools, colors, or clears canvas"),
    ]
}


class CommandMatrixDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("TITAN // JARVIS COMMAND DIRECTORY")
        self.setFixedSize(560, 520)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.FramelessWindowHint)

        # Sleek Sci-Fi Dark Theme Styling
        self.setStyleSheet("""
            QDialog {
                background-color: #090b10;
                border: 2px solid #38bdf8;
                border-radius: 12px;
            }
            QLabel {
                color: #38bdf8;
                font-size: 16px;
                font-weight: bold;
                letter-spacing: 2px;
                padding: 8px 0px;
            }
            QTextEdit {
                background-color: #0d1117;
                color: #e2e8f0;
                border: 1px solid #1e293b;
                border-radius: 8px;
                padding: 12px;
                font-family: 'Consolas', 'Segoe UI', monospace;
                font-size: 13px;
            }
            QPushButton {
                background-color: rgba(56, 189, 248, 0.15);
                color: #38bdf8;
                border: 1px solid #38bdf8;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background-color: #38bdf8;
                color: #090b10;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        # Header
        header = QLabel("⚡ TITAN // ACTIVE COMMAND DIRECTORY")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(header)

        # Formatted Command List Display
        self.display = QTextEdit()
        self.display.setReadOnly(True)
        self.display.setHtml(self._build_html_list())
        layout.addWidget(self.display)

        # Close Button
        close_btn = QPushButton("CLOSE DIRECTORY [ESC]")
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)

    def _build_html_list(self) -> str:
        html = ""
        for category, commands in TITAN_COMMANDS.items():
            html += f"<h3 style='color: #38bdf8; margin-bottom: 4px; margin-top: 12px;'>{category}</h3>"
            html += "<table width='100%' cellspacing='4'>"
            for trigger, desc in commands:
                html += f"""
                <tr>
                    <td width='45%' style='color: #10b981; font-weight: bold;'>"{trigger}"</td>
                    <td width='55%' style='color: #94a3b8;'>— {desc}</td>
                </tr>
                """
            html += "</table>"
        return html
