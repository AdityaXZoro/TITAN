# ui/styles.py
from typing import Dict


class SciFiStyles:
    """Generates dynamically tokenized QSS rules based on active theme inputs."""

    @staticmethod
    def get_launcher_style(c: Dict[str, str]) -> str:
        return f"""
            QMainWindow {{ background-color: {c['bg_dark']}; border: 1px solid {c['accent_primary']}; }}
            QFrame#mainFrame {{ background-color: {c['bg_dark']}; }}
            QLabel {{ color: {c['text_primary']}; font-family: 'Segoe UI', sans-serif; }}
            QLabel#logoLabel {{ color: {c['accent_glow']}; font-size: 36px; font-weight: bold; letter-spacing: 4px; }}
            QLabel#statusLabel {{ color: {c['text_muted']}; font-size: 11px; }}
            QProgressBar {{ border: 1px solid {c['border']}; background-color: {c['bg_card']}; text-align: center; color: transparent; height: 6px; border-radius: 3px; }}
            QProgressBar::chunk {{ background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {c['accent_primary']}, stop:1 {c['accent_glow']}); border-radius: 3px; }}
            QTextEdit#logTerminal {{ background-color: rgba(10, 15, 29, 0.8); border: 1px solid {c['border']}; color: {c['accent_glow']}; font-family: 'Consolas', monospace; font-size: 11px; border-radius: 4px; }}
        """

    @staticmethod
    def get_core_shell(c: Dict[str, str]) -> str:
        return f"""
            QMainWindow {{ background-color: {c['bg_dark']}; }}
            QFrame#sidebarFrame {{ background-color: {c['bg_card']}; border-right: 1px solid {c['border']}; }}
            QFrame#mainWorkspace {{ background-color: {c['bg_dark']}; }}
            QFrame#dashCard {{ background-color: rgba(18, 25, 44, 0.45); border: 1px solid {c['border']}; border-radius: 6px; }}
            QFrame#telemetryFrame {{ background-color: {c['bg_card']}; border: 1px solid {c['border']}; border-radius: 8px; }}

            /* --- TASK AUTOMATION MATRIX --- */
            QFrame#pipelineCard {{
                background-color: {c['bg_card']};
                border: 1px solid {c['border']};
                border-radius: 6px;
            }}
            QLabel#pipelineTitle {{
                color: {c['text_primary']};
                font-size: 13px;
                font-weight: bold;
            }}
            QLabel#statusBadge {{
                font-family: 'Consolas', monospace;
                font-size: 11px;
                font-weight: bold;
                padding: 3px 8px;
                border-radius: 3px;
            }}
            QTextEdit#pipelineConsole {{
                background-color: rgba(10, 15, 29, 0.85);
                border: 1px solid {c['border']};
                border-radius: 4px;
                color: #A0AABF;
                font-family: 'Consolas', monospace;
                font-size: 11px;
            }}

            /* --- ASYNC FILE SEARCH SUITE --- */
            QLineEdit#searchField {{ background-color: {c['bg_card']}; border: 1px solid {c['border']}; border-radius: 4px; color: {c['text_primary']}; font-size: 13px; padding: 6px 10px; }}
            QLineEdit#searchField:focus {{ border: 1px solid {c['accent_primary']}; }}
            QPushButton#actionButton {{ background-color: {c['accent_primary']}; color: white; border: none; border-radius: 4px; font-weight: bold; padding: 6px 15px; font-size: 12px; }}
            QPushButton#actionButton:hover {{ background-color: {c['accent_glow']}; color: {c['bg_dark']}; }}
            QListWidget#resultsPanel {{ background-color: rgba(10, 15, 29, 0.7); border: 1px solid {c['border']}; border-radius: 6px; color: {c['text_primary']}; font-family: 'Consolas', monospace; font-size: 12px; padding: 5px; }}
            QListWidget#resultsPanel::item {{ padding: 6px; border-bottom: 1px solid rgba(255, 255, 255, 0.03); }}
            QListWidget#resultsPanel::item:hover {{ background-color: rgba(0, 120, 255, 0.1); color: {c['accent_glow']}; }}

            /* --- COMMAND INTERFACE TERMINAL --- */
            QTextBrowser#terminalDisplay {{ background-color: rgba(10, 15, 29, 0.9); border: 1px solid {c['border']}; border-bottom: none; border-top-left-radius: 6px; border-top-right-radius: 6px; color: {c['text_primary']}; font-family: 'Consolas', monospace; font-size: 13px; }}
            QLineEdit#terminalInput {{ background-color: rgba(10, 15, 29, 0.9); border: 1px solid {c['border']}; border-top: 1px dashed {c['border']}; border-bottom-left-radius: 6px; border-bottom-right-radius: 6px; color: {c['accent_glow']}; font-family: 'Consolas', monospace; font-size: 13px; padding: 8px; }}

            /* --- WIDGET ENGINES --- */
            QFrame#draggableWidget {{ background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 rgba(22, 32, 58, 0.7), stop:1 rgba(14, 20, 38, 0.85)); border: 1px solid {c['border']}; border-radius: 8px; }}
            QFrame#draggableWidget:hover {{ border: 1px solid {c['accent_primary']}; }}
            QFrame#widgetHeader {{ background-color: rgba(0, 0, 0, 0.2); border-bottom: 1px solid {c['border']}; border-top-left-radius: 7px; border-top-right-radius: 7px; }}
            QLabel {{ color: {c['text_primary']}; font-family: 'Segoe UI', sans-serif; }}
            QLabel#sectionHeader {{ color: {c['text_primary']}; font-size: 20px; font-weight: bold; letter-spacing: 1px; }}
            QLabel#widgetTitle {{ color: {c['accent_glow']}; font-size: 10px; font-weight: bold; letter-spacing: 1.5px; }}
            QLabel#metricText {{ color: {c['text_primary']}; font-family: 'Consolas', monospace; font-size: 14px; font-weight: bold; }}
            QLabel#metricValue {{ color: {c['accent_glow']}; font-family: 'Consolas', monospace; font-size: 14px; font-weight: bold; }}
            QLabel#clockDisplay {{ color: {c['text_primary']}; font-family: 'Consolas', monospace; font-size: 28px; font-weight: bold; }}
            QLabel#clockSeconds {{ color: {c['accent_glow']}; font-family: 'Consolas', monospace; font-size: 14px; }}
            QLabel#uptimeDisplay {{ color: {c['accent_glow']}; font-family: 'Consolas', monospace; font-size: 20px; font-weight: bold; }}

            QPushButton#navButton {{ background-color: transparent; color: {c['text_muted']}; border: none; border-radius: 4px; padding: 10px; font-size: 13px; text-align: left; }}
            QPushButton#navButton:hover {{ background-color: rgba(0, 120, 255, 0.12); color: {c['accent_glow']}; }}
            QPushButton#navButton[active="true"] {{ background-color: rgba(0, 120, 255, 0.18); color: {c['accent_glow']}; border-left: 3px solid {c['accent_glow']}; }}
            QPushButton#sysButton {{ background-color: transparent; color: {c['text_muted']}; border: none; font-size: 14px; }}
            QPushButton#sysButton:hover {{ color: {c['accent_glow']}; }}
        """