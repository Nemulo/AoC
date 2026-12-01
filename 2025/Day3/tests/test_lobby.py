from .. import BatteryBank
import pytest


class TestLobby:

    @pytest.mark.parametrize(
        ("bank", "expected_output"),
        [
            (BatteryBank("111123"), 23),
            (BatteryBank("912"), 92),
            (BatteryBank("111811311"), 83),
            (BatteryBank("1111111"), 11),
            (BatteryBank("11111112"), 12),
        ],
    )
    def test_maximum_voltage(self, bank: BatteryBank, expected_output):
        assert bank.maximum_voltage() == expected_output

    @pytest.mark.parametrize(
        ("bank", "expected_output"),
        [
            (BatteryBank("11111111111111111111"), 111111111111),
            (BatteryBank("11111111111112341111"), 111112341111),
            (BatteryBank("11111111234111111111"), 234111111111),
            (BatteryBank("11111111112341111111"), 112341111111),
            (BatteryBank("11111112111111111111"), 211111111111),
            (BatteryBank("11111123111111111111"), 311111111111),
            (BatteryBank("11111121113111111111"), 213111111111),
            (BatteryBank("11181314561111111111"), 861111111111),
            (BatteryBank("71612145651111111191"), 766511111191),
            (BatteryBank("91916989998799993991"), 999999999999),
        ],
    )
    def test_advanced_maximum_voltage(self, bank: BatteryBank, expected_output: int):
        result = bank.advanced_maximum_voltage()
        assert result == expected_output
