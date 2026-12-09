
import pytest

from src.pairing import PairingService


@pytest.fixture
def pairing_service():
    return PairingService()


def test_happy_path(pairing_service):
    result = pairing_service.pair(True, True)
    assert result.status == "paired"


def test_bluetooth_off(pairing_service):
    result = pairing_service.pair(False, True)
    assert result.status == "bluetooth_off"


def test_watch_out_of_range(pairing_service):
    result = pairing_service.pair(True, False)
    assert result.status == "out_of_range"


def test_app_closed_during_pairing(pairing_service):
    result = pairing_service.pair(True, True, False)
    assert result.status == "interrupted"


@pytest.mark.parametrize(
    "bluetooth, watch, expected",
    [
        (True, True, "paired"),
        (False, True, "bluetooth_off"),
        (True, False, "out_of_range"),
    ]
)
def test_pairing_scenarios(pairing_service, bluetooth, watch, expected):
    result = pairing_service.pair(bluetooth, watch)
    assert result.status == expected


def test_retry_after_failure(pairing_service):
    first = pairing_service.pair(True, False)
    retry = pairing_service.pair(True, True)

    assert first.status == "out_of_range"
    assert retry.status == "paired"
