# launcher.py
import time
from PySide6.QtCore import QThread, Signal
from core.context import TitanContext
from ui.startup import StartupWindow
from ui.framework import TitanMainWindow
from themes.engine import ThemeEngine


class InitializationWorker(QThread):
    progress_updated = Signal(int)
    status_updated = Signal(str)
    log_updated = Signal(str)
    finished_sequence = Signal()

    def __init__(self, context: TitanContext) -> None:
        super().__init__()
        self.context = context

    def run(self) -> None:
        steps = [
            ("Initializing Core Engine Runtime Structure...", 15),
            ("Reading System Configuration settings.json...", 40),
            ("Compiling Dynamic Theme Matrix Profiles...", 75),
            ("Synchronizing Subsystem Monitors...", 95),
            ("TITAN Environment Ready.", 100)
        ]
        for status_msg, percentage in steps:
            time.sleep(0.2)
            self.log_updated.emit(status_msg)
            self.status_updated.emit(status_msg)
            self.progress_updated.emit(percentage)
        time.sleep(0.2)
        self.finished_sequence.emit()


class TitanLauncher:
    def __init__(self, context: TitanContext) -> None:
        self.context = context
        self.main_window = None

        # --- CHANGE THIS OLD LINE ---
        # self.theme_engine = ThemeEngine(self.context.get_setting("ui.default_theme", "iron_blue"))

        # launcher.py (Inside your __init__ method)

        # 1. Initialize your reverted ThemeEngine with the default theme string
        self.theme_engine = ThemeEngine(self.context.get_setting("ui.default_theme", "iron_blue"))

        # --- ADD THIS LINE TO EXTRACT THE ACTUAL COLORS ---
        colors = self.theme_engine.get_colors()

        # 2. Pass those loaded colors safely into the Startup Window
        self.startup_window = StartupWindow(colors)

    def begin_launch(self) -> None:
        self.startup_window.show()
        self.worker = InitializationWorker(self.context)
        self.worker.progress_updated.connect(self.startup_window.progress_bar.setValue)
        self.worker.status_updated.connect(self.startup_window.status_label.setText)
        self.worker.log_updated.connect(self.startup_window.append_log)
        self.worker.finished_sequence.connect(self.on_launch_complete)
        self.worker.start()

    def on_launch_complete(self) -> None:
        self.main_window = TitanMainWindow(self.theme_engine)
        self.main_window.show()
        self.startup_window.close()