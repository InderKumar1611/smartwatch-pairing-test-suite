
from dataclasses import dataclass


@dataclass
class PairingResult:
    status: str
    message: str


class PairingService:

    def pair(self, bluetooth_on, watch_in_range, app_active=True):

        if not app_active:
            return PairingResult(
                "interrupted",
                "Pairing interrupted because the app closed."
            )

        if not bluetooth_on:
            return PairingResult(
                "bluetooth_off",
                "Turn on Bluetooth to find your watch."
            )

        if not watch_in_range:
            return PairingResult(
                "out_of_range",
                "Watch not found. Move closer and try again."
            )

        return PairingResult(
            "paired",
            "Watch connected successfully."
        )
