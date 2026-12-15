# ai/view.py
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QTextBrowser
from PySide6.QtCore import Slot, Qt
from ai.oracle_thread import AIOracleWorker
from typing import Dict


class TitanAIOracleView(QWidget):
    """The central mainframe command prompt interaction portal view."""

    def __init__(self, colors: Dict[str, str]) -> None:
        super().__init__()
        self.colors = colors
        self.ai_worker = None
        self.init_ui()

    def init_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        header_lbl = QLabel("TITAN CORE CENTRAL MAINFRAME")
        header_lbl.setObjectName("sectionHeader")
        layout.addWidget(header_lbl)

        # Display output screen viewport log terminal
        self.display_screen = QTextBrowser()
        self.display_screen.setObjectName("terminalDisplay")
        self.display_screen.setHtml(
            "<span style='color: #64748B;'>&gt;&gt; MAINFRAME ONLINE // COGNITIVE AGENT IDLE // AWAITING QUERY INJECTION...</span>"
        )
        layout.addWidget(self.display_screen, stretch=1)

        # Lower prompt submission navigation line bar deck
        input_deck = QHBoxLayout()
        input_deck.setSpacing(10)

        self.input_field = QLineEdit()
        self.input_field.setObjectName("terminalInput")
        self.input_field.setPlaceholderText("Query the central mainframe matrix oracle...")
        self.input_field.returnPressed.connect(self.submit_query)

        self.send_btn = QPushButton("TRANSMIT")
        self.send_btn.setObjectName("actionButton")
        self.send_btn.clicked.connect(self.submit_query)

        input_deck.addWidget(self.input_field, stretch=1)
        input_deck.addWidget(self.send_btn)
        layout.addLayout(input_deck)

    def submit_query(self) -> None:
        query = self.input_field.text().strip()
        if not query:
            return

        self.input_field.clear()
        self.input_field.setEnabled(False)
        self.send_btn.setEnabled(False)

        # Format visual timeline strings down onto display layouts
        current_text = self.display_screen.toHtml()
        user_block = f"<br><br><span style='color: {self.colors['accent_glow']}; font-weight: bold;'>[OPERATOR]:</span> {query}<br><br><span style='color: #00FF66; font-weight: bold;'>[TITAN CORE]:</span> "
        self.display_screen.setHtml(current_text + user_block)
        self.display_screen.moveCursor(self.display_screen.textCursor().MoveOperation.End)

        # Spin up tracking worker instances safely thread side
        self.ai_worker = AIOracleWorker(query, model_name="phi3")
        self.ai_worker.chunk_received.connect(self.append_stream_chunk)
        self.ai_worker.generation_finished.connect(self.on_generation_complete)
        self.ai_worker.generation_error.connect(self.handle_generation_fault)
        self.ai_worker.start()

    @Slot(str)
    def append_stream_chunk(self, chunk: str) -> None:
        # Move scroll bar cursor downward to follow text stream fluidly
        cursor = self.display_screen.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        cursor.insertText(chunk)
        self.display_screen.setTextCursor(cursor)

    @Slot()
    def on_generation_complete(self) -> None:
        self.input_field.setEnabled(True)
        self.send_btn.setEnabled(True)
        self.input_field.setFocus()

    @Slot(str)
    def handle_generation_fault(self, error_msg: str) -> None:
        self.display_screen.append(f"<br><span style='color: #FF0055; font-weight: bold;'>[ERROR]:</span> {error_msg}")
        self.on_generation_complete()

    def closeEvent(self, event) -> None:
        if self.ai_worker and self.ai_worker.isRunning():
            self.ai_worker.stop()
        super().closeEvent(event)