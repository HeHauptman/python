from PyQt6.QtWidgets import QMainWindow, QMessageBox

from gui import Ui_MainWindow
from television import Television


class TelevisionWindow(QMainWindow):
    """Control the television simulator window."""

    def __init__(self) -> None:
        """Initialize the television and connect the GUI controls."""
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.television = Television()

        self.ui.power_button.clicked.connect(self.power_clicked)
        self.ui.mute_button.clicked.connect(self.mute_clicked)
        self.ui.channel_up_button.clicked.connect(self.channel_up_clicked)
        self.ui.channel_down_button.clicked.connect(self.channel_down_clicked)
        self.ui.volume_up_button.clicked.connect(self.volume_up_clicked)
        self.ui.volume_down_button.clicked.connect(self.volume_down_clicked)
        self.ui.set_channel_button.clicked.connect(self.set_channel_clicked)

        self.update_display()

    def power_clicked(self) -> None:
        """Turn the television on or off."""
        self.television.power()
        self.update_display()

    def mute_clicked(self) -> None:
        """Mute or unmute the television."""
        self.television.mute()
        self.update_display()

    def channel_up_clicked(self) -> None:
        """Increase the television channel."""
        self.television.channel_up()
        self.update_display()

    def channel_down_clicked(self) -> None:
        """Decrease the television channel."""
        self.television.channel_down()
        self.update_display()

    def volume_up_clicked(self) -> None:
        """Increase the television volume."""
        self.television.volume_up()
        self.update_display()

    def volume_down_clicked(self) -> None:
        """Decrease the television volume."""
        self.television.volume_down()
        self.update_display()

    def set_channel_clicked(self) -> None:
        """Validate and set the channel entered by the user."""
        try:
            channel_text = self.ui.channel_input.text().strip()

            if not channel_text:
                raise ValueError("Enter a channel number.")

            channel_number = int(channel_text)
            self.television.set_channel(channel_number)

            self.ui.channel_input.clear()
            self.update_display()

        except ValueError as error:
            QMessageBox.warning(self, "Invalid Channel", str(error))

    def update_display(self) -> None:
        """Update the labels using the television's current values."""
        if self.television.is_on():
            self.ui.power_status_label.setText("TELEVISION IS ON")
        else:
            self.ui.power_status_label.setText("TELEVISION IS OFF")

        self.ui.channel_display_label.setText(
            f"Channel: {self.television.get_channel()}"
        )

        self.ui.volume_display_label.setText(
            f"Volume: {self.television.get_display_volume()}"
        )

        if self.television.is_muted():
            self.ui.mute_status_label.setText("Muted")
        else:
            self.ui.mute_status_label.setText("Sound On")

        self.ui.message_label.setText(str(self.television))