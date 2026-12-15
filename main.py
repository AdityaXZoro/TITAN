import sys
from PySide6.QtWidgets import QApplication
from core.context import TitanContext
from launcher import TitanLauncher


def main() -> None:
    # Pass flags to allow WebEngine camera/media capture streams
    sys.argv.append("--enable-usermedia-screen-capturing")
    sys.argv.append("--allow-http-screen-capture")
    sys.argv.append("--no-sandbox")


    """The main application entry point initializing core context frames."""
    app = QApplication(sys.argv)

    # Instantiate global core tracking architectures
    context = TitanContext()

    # Initialize UI shell launcher runtime wrappers
    launcher = TitanLauncher(context)
    launcher.begin_launch()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()