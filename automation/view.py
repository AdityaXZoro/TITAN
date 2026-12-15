# automation/view.py
import sys
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame, QTextEdit
from PySide6.QtCore import QProcess, Slot
from typing import Dict, List, Tuple


class AutomationPipelineCard(QFrame):
    """An independent process-tracking pipeline component card."""

    def __init__(self, name: str, command: str, args: List[str], colors: Dict[str, str]) -> None:
        super().__init__()
        self.setObjectName("pipelineCard")
        self.colors = colors
        self.cmd_name = name
        self.command = command
        self.args = args

        # Initialize background system process controller
        self.process = QProcess(self)
        self.process.readyReadStandardOutput.connect(self.handle_stdout)
        self.process.readyReadStandardError.connect(self.handle_stderr)
        self.process.finished.connect(self.handle_process_finished)

        self.init_ui()

    def init_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 12, 15, 12)
        layout.setSpacing(10)

        # Upper control ribbon banner block
        top_bar = QHBoxLayout()
        title_lbl = QLabel(self.cmd_name.upper())
        title_lbl.setObjectName("pipelineTitle")

        self.badge = QLabel("IDLE")
        self.badge.setObjectName("statusBadge")
        self.update_badge("IDLE", self.colors['text_muted'], "transparent")

        self.run_btn = QPushButton("RUN")
        self.run_btn.setObjectName("actionButton")
        self.run_btn.setFixedWidth(70)
        self.run_btn.clicked.connect(self.start_pipeline)

        top_bar.addWidget(title_lbl)
        top_bar.addStretch()
        top_bar.addWidget(self.badge)
        top_bar.addWidget(self.run_btn)
        layout.addLayout(top_bar)

        # Embedded Output Logging Window Console Terminal
        self.console = QTextEdit()
        self.console.setObjectName("pipelineConsole")
        self.console.setReadOnly(True)
        self.console.setFixedHeight(90)
        self.console.setPlaceholderText(">> System pipeline sequence log awaiting execution stream...")
        layout.addWidget(self.console)

    def update_badge(self, text: str, text_color: str, bg_color: str) -> None:
        self.badge.setText(text)
        self.badge.setStyleSheet(f"color: {text_color}; background-color: {bg_color}; border: 1px solid {text_color};")

    def start_pipeline(self) -> None:
        self.console.clear()
        self.console.append(f">> INITIALIZING ACTIONS SEQUENCE [{self.cmd_name.upper()}]...")
        self.update_badge("RUNNING", self.colors['accent_glow'], "rgba(0, 220, 255, 0.08)")
        self.run_btn.setEnabled(False)

        # Trigger independent runtime instance safely execution side
        self.process.start(self.command, self.args)

    def handle_stdout(self) -> None:
        data = self.process.readAllStandardOutput().data().decode(sys.getdefaultencoding(), errors='ignore')
        self.console.append(data.strip())

    def handle_stderr(self) -> None:
        data = self.process.readAllStandardError().data().decode(sys.getdefaultencoding(), errors='ignore')
        self.console.append(f"[ERROR EXCEPTION]: {data.strip()}")

    def handle_process_finished(self, exit_code: int) -> None:
        self.run_btn.setEnabled(True)
        if exit_code == 0:
            self.console.append("\n>> PIPELINE COMPLETED SUCCESSFULLY WITH EXIT CODE 0.")
            self.update_badge("SUCCESS", "#00FF66", "rgba(0, 255, 102, 0.08)")
        else:
            self.console.append(f"\n>> SYSTEM OVERRIDE FAILURE CRITICAL: RETURN CODE {exit_code}")
            self.update_badge("FAILED", "#FF0055", "rgba(255, 0, 85, 0.08)")


class TitanAutomationView(QWidget):
    """The central task automation pipeline dashboard view manager."""

    def __init__(self, colors: Dict[str, str]) -> None:
        super().__init__()
        self.colors = colors
        self.init_ui()

    def init_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(15)

        header_lbl = QLabel("AUTOMATION ACTIONS RUNTIME")
        header_lbl.setObjectName("sectionHeader")
        layout.addWidget(header_lbl)

        # Configure standard system execution parameters based on platform architecture profiles
        is_windows = sys.platform == "win32"

        # Define mock routines using safe built-in ping and directory parameters
        pipeline_configs: List[Tuple[str, str, List[str]]] = [
            ("Verify Loopback Core Matrix", "ping", ["127.0.0.1", "-n" if is_windows else "-c", "3"]),
            ("Extract Root Environment Metadata", "hostname" if is_windows else "uname", [] if is_windows else ["-a"]),
            ("Trace Gateway Connections Route", "ping", ["google.com", "-n" if is_windows else "-c", "2"])
        ]

        # Dynamically compile structural tracking panels onto layout stack
        for name, cmd, args in pipeline_configs:
            card = AutomationPipelineCard(name, cmd, args, self.colors)
            layout.addWidget(card)

        layout.addStretch()