class Television:
    """Represent a television with power, mute, channel, and volume controls."""

    MIN_VOLUME = 0
    MAX_VOLUME = 10
    MIN_CHANNEL = 1
    MAX_CHANNEL = 99

    def __init__(self) -> None:
        """Initialize the television with its default settings."""
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

    def power(self) -> None:
        """Turn the television on or off."""
        self.__status = not self.__status

    def mute(self) -> None:
        """Mute or unmute the television while it is powered on."""
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """Increase the channel and wrap to the minimum channel."""
        if self.__status:
            if self.__channel >= Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """Decrease the channel and wrap to the maximum channel."""
        if self.__status:
            if self.__channel <= Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """Unmute and increase the volume while powered on."""
        if self.__status:
            self.__muted = False

            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """Unmute and decrease the volume while powered on."""
        if self.__status:
            self.__muted = False

            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def set_channel(self, channel: int) -> None:
        """Set the television to a valid channel.

        Args:
            channel: Channel selected by the user.

        Raises:
            ValueError: If the television is off or the channel is invalid.
        """
        if not self.__status:
            raise ValueError("Turn on the television first.")

        if channel < Television.MIN_CHANNEL or channel > Television.MAX_CHANNEL:
            raise ValueError(
                f"Enter a channel from {Television.MIN_CHANNEL} "
                f"through {Television.MAX_CHANNEL}."
            )

        self.__channel = channel

    def is_on(self) -> bool:
        """Return whether the television is powered on."""
        return self.__status

    def is_muted(self) -> bool:
        """Return whether the television is muted."""
        return self.__muted

    def get_channel(self) -> int:
        """Return the current channel."""
        return self.__channel

    def get_volume(self) -> int:
        """Return the saved volume."""
        return self.__volume

    def get_display_volume(self) -> int:
        """Return zero while muted or the current volume otherwise."""
        if self.__muted:
            return Television.MIN_VOLUME

        return self.__volume

    def __str__(self) -> str:
        """Return the television's current status."""
        return (
            f"Power = {self.__status}, "
            f"Channel = {self.__channel}, "
            f"Volume = {self.get_display_volume()}"
        )