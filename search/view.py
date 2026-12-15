# search/view.py
import os
from pathlib import Path
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QListWidget, QLabel
from PySide6.QtCore import QThread, Signal, Slot, Qt
from typing import Dict


class FileIndexerWorker(QThread):
    """Deep crawler that loops down target subtrees without blocking UI interactions."""
    match_found = Signal(str)
    search_finished = Signal(int)

    def __init__(self, root_path: str, search_term: str) -> None:
        super().__init__()
        self.root_path = root_path
        self.search_term = search_term.lower()
        self.is_running = True

    def run(self) -> None:
        match_count = 0
        try:
            # Safely crawl directory sub-branches
            for root, dirs, files in os.walk(self.root_path):
                if not self.is_running:
                    break

                for file in files:
                    if not self.is_running:
                        break

                    if self.search_term in file.lower():
                        full_path = os.path.join(root, file)
                        self.match_found.emit(full_path)
                        match_count += 1

        except Exception as e:
            print(f"[SEARCH MATRIX ERROR] Access violation crawling subsystem storage: {e}")

        self.search_finished.emit(match_count)

    def stop(self) -> None:
        self.is_running = False
        self.wait()


class TitanSearchView(QWidget):
    """The central asynchronous search engine directory portal."""

    def __init__(self, colors: Dict[str, str]) -> None:
        super().__init__()
        self.colors = colors
        self.indexer_thread = None
        self.init_ui()

    def init_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        header_lbl = QLabel("ASYNC FILESYSTEM TRAVERSAL")
        header_lbl.setObjectName("sectionHeader")
        layout.addWidget(header_lbl)

        # Upper control deck assembly
        control_deck = QHBoxLayout()
        control_deck.setSpacing(10)

        self.query_field = QLineEdit()
        self.query_field.setObjectName("searchField")
        self.query_field.setPlaceholderText("Enter file string or extension context match criteria...")
        self.query_field.returnPressed.connect(self.execute_search)

        self.search_btn = QPushButton("EXECUTE INDEX")
        self.search_btn.setObjectName("actionButton")
        self.search_btn.clicked.connect(self.execute_search)

        control_deck.addWidget(self.query_field, stretch=1)
        control_deck.addWidget(self.search_btn)
        layout.addLayout(control_deck)

        # Meta context output summary string tracker
        self.status_lbl = QLabel("INDEX ROUTER IDLE // READY FOR DATA DISCOVERY")
        self.status_lbl.setStyleSheet(
            f"color: {self.colors['text_muted']}; font-size: 11px; font-weight: bold; font-family: monospace;")
        layout.addWidget(self.status_lbl)

        # Scrolling content panel storage viewport list
        self.results_list = QListWidget()
        self.results_list.setObjectName("resultsPanel")
        layout.addWidget(self.results_list, stretch=1)

    def execute_search(self) -> None:
        query = self.query_field.text().strip()
        if not query:
            return

        # Clean current panel listings
        self.results_list.clear()

        # If a tracking thread is already running, intercept and dismantle it first
        if self.indexer_thread and self.indexer_thread.isRunning():
            self.indexer_thread.stop()

        self.status_lbl.setText("INDEX SEARCH ACTIVE // WALKING DATA TRACKS...")
        self.search_btn.setText("ABORT INDEX")
        self.search_btn.clicked.disconnect()
        self.search_btn.clicked.connect(self.abort_search)

        # target the project directory path or user home directory path for testing safely
        target_directory = str(Path.home()) #target_directory = str(Path(__file__).resolve().parent.parent) --> use if want to narrow the search only to python project1 file

        self.indexer_thread = FileIndexerWorker(target_directory, query)
        self.indexer_thread.match_found.connect(self.append_result_item)
        self.indexer_thread.search_finished.connect(self.on_search_completion)
        self.indexer_thread.start()

    def abort_search(self) -> None:
        if self.indexer_thread:
            self.indexer_thread.stop()
        self.status_lbl.setText("INDEX SEQUENCE TERMINATED BY OPERATOR OVERRIDE")
        self.reset_control_button()

    @Slot(str)
    def append_result_item(self, filepath: str) -> None:
        self.results_list.addItem(filepath)

    @Slot(int)
    def on_search_completion(self, matches: int) -> None:
        self.status_lbl.setText(f"TRAVERSAL COMPLETE // {matches} MATCHES ROUTED TO INTERFACE CELL")
        self.reset_control_button()

    def reset_control_button(self) -> None:
        self.search_btn.setText("EXECUTE INDEX")
        self.search_btn.clicked.disconnect()
        self.search_btn.clicked.connect(self.execute_search)

    def closeEvent(self, event) -> None:
        if self.indexer_thread and self.indexer_thread.isRunning():
            self.indexer_thread.stop()
        super().closeEvent(event)