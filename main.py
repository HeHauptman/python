import sys

from PyQt6.QtWidgets import QApplication

from logic import TelevisionWindow


def main() -> None:
    """Startz the television remote app."""
    application = QApplication(sys.argv)
    window = TelevisionWindow()
    window.show()
    sys.exit(application.exec())


if __name__ == "__main__":
    main()