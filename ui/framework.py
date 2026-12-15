# ui/framework.py
import sys

from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFrame, QPushButton, QLabel, \
    QStackedWidget, QSpacerItem, QSizePolicy, QTabWidget
from PySide6.QtCore import Qt, QPoint, Slot
from ui.styles import SciFiStyles
from themes.engine import ThemeEngine
from dashboard.view import DashboardView
from system.view import SystemMonitorView
from terminal.view import TitanTerminalView
from search.view import TitanSearchView
from automation.view import TitanAutomationView
from media.visualizer_widget import TitanVisualizerView
from ai.view import TitanAIOracleView  # Import our brand new AI view component
from ui.settings_view import TitanSettingsView
from core.voice import JarvisVoiceThread
import webbrowser
import subprocess
from datetime import datetime
import wikipedia
import pywhatkit
import pyjokes
import musiclibrary
import time
from ui.spatial_view import SpatialOSWidget
from ui.command_matrix import CommandMatrixDialog



class TitanMainWindow(QMainWindow):
    """The master, frameless sci-fi desktop operating environment."""

    @Slot(str)
    def update_jarvis_hud(self, status: str) -> None:
        """Updates your dashboard or terminal status bar with JARVIS's current state."""
        print(f"[JARVIS MODULE STATUS]: {status}")
        # If you have a status bar/label, update its text here!
        # e.g., self.statusBar().showMessage(f"JARVIS: {status}")

    @Slot(str)
    def handle_jarvis_command(self, cmd_text: str) -> None:
        """Routes voice commands directly to TITAN's internal page structures!"""
        cmd = cmd_text.lower().strip()

        # ---- Website Shortcuts ----
        websites = {
            "google": "https://google.com",
            "youtube": "https://youtube.com",
            "facebook": "https://facebook.com",
            "linkedin": "https://linkedin.com",
            "chess": "https://chess.com"
        }

        for site in websites:
            if f"open {site}" in cmd:
                self.jarvis.speak(f"Opening {site}")
                webbrowser.open(websites[site])
                return

        # ---- Application Shortcuts ----
        apps = {
            "chrome": "chrome",
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "spotify": "spotify",
            "settings": "settings"
        }

        for app in apps:
            if f"open {app}" in cmd:
                self.jarvis.speak(f"Opening {app}")
                subprocess.Popen([apps[app]])
                return

        # ---- Google Search ----
        if "search" in cmd:
            query = cmd.replace("search", "").strip()
            if query:
                self.jarvis.speak(f"Broadcasting search request for {query}")
                webbrowser.open(f"https://www.google.com/search?q={query}")
            else:
                self.jarvis.speak(f"Instruction noted: {cmd_text}. Processing local sequence.")
            return

        # ---- YouTube Search ----
        if "youtube" in cmd:
            query = cmd.replace("youtube", "").strip()
            if query:
                self.jarvis.speak(f"Broadcasting search request for  {query} on YouTube")
                webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
            else:
                self.jarvis.speak("What should I search on YouTube?")
            return

        # ---- Time / Date ----
        if "time" in cmd:
            self.jarvis.speak(f"The time is {datetime.now().strftime('%I:%M %p')}")
            return

        if "date" in cmd:
            self.jarvis.speak(f"Today is {datetime.now().strftime('%d %B %Y')}")
            return

        # ---- Wikipedia ----
        if "wikipedia" in cmd:
            query = cmd.replace("wikipedia", "").strip()
            if query:
                self.jarvis.speak(f"Searching Wikipedia for {query}")
                try:
                    summary = wikipedia.summary(query, sentences=2)
                    self.jarvis.speak(summary)
                except:
                    self.jarvis.speak("Couldn't fetch information from Wikipedia.")
            else:
                self.jarvis.speak("What should I search on Wikipedia?")
            return

        # ---- Jokes ----
        if "tell jokes" in cmd:
            self.jarvis.speak(pyjokes.get_joke())
            return

        # ---- WhatsApp Messaging ----
        if "whatsapp" in cmd:
            try:
                words = cmd.split()
                if "to" not in words:
                    self.jarvis.speak("Who should I send the message to?")
                    return

                name_index = words.index("to") + 1
                name = words[name_index]

                contacts = {
                    "friend": "+91 8007332009"
                }

                if name not in contacts:
                    self.jarvis.speak("I don't have that contact saved.")
                    return

                message = " ".join(words[name_index + 1:])
                self.jarvis.speak(f"Sending WhatsApp message to {name}")
                pywhatkit.sendwhatmsg_instantly(contacts[name], message, wait_time=10, tab_close=True)

            except Exception as e:
                print(e)
                self.jarvis.speak("Something went wrong while sending the message.")
            return

        print(f"[JARVIS HEARD]: {cmd}")

        # ---- Music Library ----
        if cmd.startswith("play"):
            song = cmd.split(" ")[1]
            if song in musiclibrary.music:
                self.jarvis.speak(f"Playing {song} from your library.")
                webbrowser.open(musiclibrary.music[song])
            else:
                self.jarvis.speak(f"I couldn't find {song} in your music library library.")
            return

        elif cmd == "exit" or "shutdown titan" in cmd:
            self.jarvis.speak("Understood. Deactivating TITAN mainframe systems. Goodbye Boss.")
            # Give the TTS a brief moment to finish speaking before closing
            time.sleep(2.5)
            self.close()  # Closes the PySide6 Main Window safely

        elif "open spatial" in cmd or "activate spatial" in cmd or "open interaction" in cmd:
            if hasattr(self, 'jarvis') and self.jarvis:
                self.jarvis.speak("Initializing spatial operating interface. Camera tracking live.")
            if hasattr(self, 'tabs') and hasattr(self, 'spatial_widget'):
                self.tabs.setCurrentWidget(self.spatial_widget)


        # Example 1: Navigation Commands
        if "dashboard" in cmd:
            self.jarvis.speak("Navigating to central dashboard control panel.")
            self.switch_view(0)

        elif "system" in cmd or "monitor" in cmd:
            self.jarvis.speak("Accessing host hardware telemetry matrices.")
            self.switch_view(1)

        elif "terminal" in cmd:
            self.jarvis.speak("Opening primary command line shell.")
            self.switch_view(2)

        elif "audio" in cmd or "matrix" in cmd:
            self.jarvis.speak("Engaging live audio spectral analysis.")
            self.switch_view(5)

        elif "ai" in cmd or "oracle" in cmd:
            self.jarvis.speak("Interfacing with the central mainframe.")
            self.switch_view(6)

        # Want a quick way to lock your PC or run custom processes?
        elif "lockdown" in cmd:
            self.jarvis.speak("Initiating lockdown protocols.")
            import os
            os.system("rundll32.exe user32.dll,LockWorkStation")  # Locks Windows

        # ---- COMMAND DIRECTORY / HELP MENU ----
        elif any(word in cmd for word in ["help", "list", "commands", "what can you do"]):
            self.jarvis.speak("Displaying active command matrix on your HUD.")
            dialog = CommandMatrixDialog(self)
            dialog.show()  # Non-blocking so TITAN & JARVIS keep running smoothly!


    def __init__(self, theme_engine: ThemeEngine) -> None:
        super().__init__()
        self.theme_engine = theme_engine
        self.colors = self.theme_engine.get_colors()
        self.drag_position = QPoint()
        self.nav_buttons = {}

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.resize(1280, 720)
        self.init_ui()

        # Check if tabs container exists; if not, create it
        if not hasattr(self, 'tabs'):
            self.tabs = QTabWidget(self)
            # If your main layout is called main_layout, add the tabs to it:
            if hasattr(self, 'main_layout'):
                self.main_layout.addWidget(self.tabs)
            elif self.layout():
                self.layout().addWidget(self.tabs)

        # Initialize and add Spatial OS Widget
        self.spatial_widget = SpatialOSWidget(self)
        self.tabs.addTab(self.spatial_widget, "SPATIAL OS")

    def init_ui(self) -> None:
        self.setStyleSheet(SciFiStyles.get_core_shell(self.colors))

        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ---- SIDEBAR COMPONENT ----
        sidebar = QFrame()
        sidebar.setObjectName("sidebarFrame")
        sidebar.setFixedWidth(220)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(15, 20, 15, 20)
        sidebar_layout.setSpacing(6)

        title_lbl = QLabel("TITAN // OS")
        title_lbl.setObjectName("navTitle")
        sidebar_layout.addWidget(title_lbl)

        sidebar_layout.addItem(QSpacerItem(20, 25, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        modules = [
            ("Dashboard", 0),
            ("System Monitor", 1),
            ("Terminal", 2),
            ("File Search", 3),
            ("Automation", 4),
            ("Audio Matrix", 5),
            ("AI Oracle", 6),  # Register AI link onto slot index 6
            ("Settings", 7)  # Slide settings down to slot index 7
        ]

        for name, index in modules:
            btn = QPushButton(name)
            btn.setObjectName("navButton")
            btn.clicked.connect(lambda checked=False, idx=index: self.switch_view(idx))
            sidebar_layout.addWidget(btn)
            self.nav_buttons[index] = btn

        sidebar_layout.addStretch()
        main_layout.addWidget(sidebar)

        # ---- WORKSPACE COMPONENT ----
        workspace = QFrame()
        workspace.setObjectName("mainWorkspace")
        workspace_layout = QVBoxLayout(workspace)
        workspace_layout.setContentsMargins(25, 15, 25, 25)

        top_bar = QHBoxLayout()
        top_bar.addStretch()
        min_btn = QPushButton("—")
        min_btn.setObjectName("sysButton")
        min_btn.clicked.connect(self.showMinimized)
        close_btn = QPushButton("✕")
        close_btn.setObjectName("sysButton")
        close_btn.clicked.connect(self.close)
        top_bar.addWidget(min_btn)
        top_bar.addWidget(close_btn)
        workspace_layout.addLayout(top_bar)

        self.view_stack = QStackedWidget()


        # Instantiate active structural view maps
        self.dashboard_page = DashboardView(self.colors)
        self.system_page = SystemMonitorView(self.colors)
        self.terminal_page = TitanTerminalView(self.colors)
        self.search_page = TitanSearchView(self.colors)
        self.automation_page = TitanAutomationView(self.colors)
        self.visualizer_page = TitanVisualizerView(self.colors)
        self.ai_page = TitanAIOracleView(self.colors)  # Instantiating active AI Mainframe View
        self.settings_page = TitanSettingsView(self.colors, self.theme_engine)

        self.settings_page.theme_changed.connect(self.hot_reload_theme)

        self.view_stack.addWidget(self.dashboard_page)  # Index 0
        self.view_stack.addWidget(self.system_page)  # Index 1
        self.view_stack.addWidget(self.terminal_page)  # Index 2
        self.view_stack.addWidget(self.search_page)  # Index 3
        self.view_stack.addWidget(self.automation_page)  # Index 4
        self.view_stack.addWidget(self.visualizer_page)  # Index 5
        self.view_stack.addWidget(self.ai_page)  # Index 6
        self.view_stack.addWidget(self.settings_page)  # Index 7

        workspace_layout.addWidget(self.view_stack)

        self.jarvis = JarvisVoiceThread()
        self.jarvis.command_heard.connect(self.handle_jarvis_command)
        self.jarvis.status_changed.connect(self.update_jarvis_hud)
        self.jarvis.start()

        main_layout.addWidget(workspace)

        self.switch_view(0)

    def switch_view(self, index: int) -> None:
        self.view_stack.setCurrentIndex(index)
        for idx, btn in self.nav_buttons.items():
            if idx == index:
                btn.setProperty("active", "true")
            else:
                btn.setProperty("active", "false")
            btn.style().unpolish(btn)
            btn.style().polish(btn)

    @Slot(str)
    def hot_reload_theme(self, theme_name: str) -> None:
        self.theme_engine.set_active_theme(theme_name)
        self.colors = self.theme_engine.get_colors()
        self.setStyleSheet(SciFiStyles.get_core_shell(self.colors))

        self.settings_page.update_view_colors(self.colors)
        self.dashboard_page.colors = self.colors
        self.terminal_page.colors = self.colors
        self.search_page.colors = self.colors
        self.automation_page.colors = self.colors
        self.visualizer_page.colors = self.colors
        self.visualizer_page.canvas.colors = self.colors
        self.ai_page.colors = self.colors  # Hot-reload colors for the AI panel

        self.system_page.closeEvent(None)
        self.view_stack.removeWidget(self.system_page)
        self.system_page.deleteLater()

        self.system_page = SystemMonitorView(self.colors)
        self.view_stack.insertWidget(1, self.system_page)

        self.switch_view(7)  # Return focus to settings index tab post update

    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event) -> None:
        if event.buttons() == Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_position)
            event.accept()

    def closeEvent(self, event) -> None:
        self.jarvis.stop()  # Shut down microphone listener gracefully
        # ... rest of your existing close code
        super().closeEvent(event)
        self.system_page.closeEvent(event)
        self.search_page.closeEvent(event)
        self.visualizer_page.closeEvent(event)
        self.ai_page.closeEvent(event)  # Destroy AI stream network sockets cleanly on application exit
        super().closeEvent(event)