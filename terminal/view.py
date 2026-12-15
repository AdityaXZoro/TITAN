# terminal/view.py
import os
import sys
import psutil
from PySide6.QtWidgets import QWidget, QVBoxLayout, QTextBrowser, QLineEdit, QLabel
from PySide6.QtCore import Qt
from typing import Dict, List


class TitanTerminalView(QWidget):
    """The central premium integrated terminal console environment."""

    def __init__(self, colors: Dict[str, str]) -> None:
        super().__init__()
        self.colors = colors
        self.command_history: List[str] = []
        self.history_index: int = -1
        self.valid_commands = ["help", "clear", "system", "shutdown", "status"]
        self.init_ui()
        self.print_welcome_banner()

    def init_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        header_lbl = QLabel("COMMAND CORE ROUTER")
        header_lbl.setObjectName("sectionHeader")
        layout.addWidget(header_lbl)

        # Terminal Output Screen Canvas
        self.display = QTextBrowser()
        self.display.setObjectName("terminalDisplay")
        self.display.setOpenExternalLinks(True)

        # --- AESTHETIC FIX: Prevent ASCII Art Breaking ---
        self.display.setLineWrapMode(QTextBrowser.LineWrapMode.NoWrap)

        layout.addWidget(self.display, stretch=1)

        # Command Input Line Element
        self.input_field = QLineEdit()
        self.input_field.setObjectName("terminalInput")
        self.input_field.setPlaceholderText("Enter kernel terminal matrix query command (type 'help')...")
        self.input_field.returnPressed.connect(self.process_command)

        self.input_field.installEventFilter(self)
        layout.addWidget(self.input_field)

    def print_welcome_banner(self) -> None:
        """Draws the crisp, sci-fi ASCII system branding banner smoothly."""
        glow = self.colors['accent_glow']

        # --- AESTHETIC FIX: Wrapped raw string inside HTML <pre> blocks ---
        banner = f"""<pre><font color="{glow}">
 ████████╗██╗████████╗ █████╗ ███╗   ██╗
 ╚══██╔══╝██║╚══██╔══╝██╔══██╗████╗  ██║
    ██║   ██║   ██║   ███████║██╔██╗ ██║
    ██║   ██║   ██║   ██╔══██║██║╚██╗██║
    ██║   ██║   ██║   ██║  ██║██║ ╚████║
    ╚═╝   ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝</font></pre>
 <font color="{self.colors['text_muted']}">[TITAN SYSTEM SHELL INITIALIZED // FIRMWARE CURRENT]</font><br>
 <font color="{self.colors['text_primary']}">Type <b>help</b> to list operational system override commands.</font><br><br>
        """
        self.display.append(banner)

    def process_command(self) -> None:
        text = self.input_field.text().strip()
        self.input_field.clear()

        if not text:
            return

        self.command_history.append(text)
        self.history_index = len(self.command_history)

        self.display.append(
            f'<font color="{self.colors["text_muted"]}">➔ titan-user@core:~#</font> <font color="{self.colors["text_primary"]}">{text}</font>')

        tokens = text.lower().split()
        cmd = tokens[0]

        if cmd == "help":
            self.display.append(f"""
<font color="{self.colors['accent_primary']}">AVAILABLE DIRECT OPERATIONAL OVERRIDES:</font><br>
  • <b>help</b>       - Displays active system structural diagnostic overrides.<br>
  • <b>system</b>     - Extracts real-time kernel platform parameters.<br>
  • <b>status</b>     - Verifies current framework theme and configurations.<br>
  • <b>clear</b>      - Triggers visual memory wipes across text display arrays.<br>
  • <b>shutdown</b>   - Destroys active process shells and closes window containers.<br>
            """)
        elif cmd == "clear":
            self.display.clear()
        elif cmd == "system":
            mem = psutil.virtual_memory()
            self.display.append(f"""
<font color="{self.colors['accent_glow']}">[HOST HARDWARE SNAPSHOT]:</font><br>
  OS Platform: <font color="{self.colors['text_primary']}">{sys.platform.upper()}</font><br>
  Active Python: <font color="{self.colors['text_primary']}">{sys.version.split()[0]}</font><br>
  Core CPU Logical Count: <font color="{self.colors['text_primary']}">{psutil.cpu_count()}</font><br>
  Memory Compression Saturation: <font color="{self.colors['text_primary']}">{mem.percent}% used</font><br>
            """)
        elif cmd == "status":
            self.display.append(
                f'<font color="{self.colors["accent_glow"]}">[CORE CONFIGURATION STATUS]</font>: Theme layer bound: <b>{self.colors.get("theme_name", "IRON_BLUE")}</b> // Dev Mode: True')
        elif cmd == "shutdown":
            self.display.append(
                '<font color="#FF0055">[TERMINATION COMMAND RECEIVED] Breaking core matrix runtime...</font>')
            self.window().close()
        else:
            self.display.append(
                f'<font color="#FF3366">!! [SYNTAX OVERRIDE FAILURE]: Command "{cmd}" unrecognized by operational subroutines.</font><br>')

        self.display.ensureCursorVisible()

    def eventFilter(self, obj, event) -> bool:
        if obj == self.input_field and event.type() == event.Type.KeyPress:
            if event.key() == Qt.Key.Key_Up:
                if self.command_history and self.history_index > 0:
                    self.history_index -= 1
                    self.input_field.setText(self.command_history[self.history_index])
                return True
            elif event.key() == Qt.Key.Key_Down:
                if self.command_history and self.history_index < len(self.command_history) - 1:
                    self.history_index += 1
                    self.input_field.setText(self.command_history[self.history_index])
                else:
                    self.history_index = len(self.command_history)
                    self.input_field.clear()
                return True
        return super().eventFilter(obj, event)