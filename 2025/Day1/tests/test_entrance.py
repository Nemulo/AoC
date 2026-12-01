from .. import Dial, decipher_password, translate_instruction, load_instructions_from_file
import pytest
import tempfile
import os

class TestDial:
    @pytest.mark.parametrize(
        ("dial", "steps", "left", "expected_position"),
        [
            (Dial(0), 10, False, 10),
            (Dial(0), 10, True, 90),
            (Dial(95), 10, False, 5),
            (Dial(5), 10, True, 95),
        ]
    )
    def test_turn(self, dial: Dial, steps: int, left: bool, expected_position: int):
        assert dial.turn(steps, left) == expected_position

    @pytest.mark.parametrize(
        ("dial", "steps", "left", "expected_zero_count"),
        [
            (Dial(0), 10, False, 0),
            (Dial(10), 20, True, 1),
            (Dial(30), 20, False, 0),
            (Dial(1), 201, False, 2),
            (Dial(2), 202, True, 3)
        ]
    )
    def test_advanced_turn(self, dial: Dial, steps: int, left: bool, expected_zero_count: int):
        assert dial.advanced_turn(steps, left) == expected_zero_count

class TestTranslateInstruction:
    @pytest.mark.parametrize(
        ("instruction", "expected_steps", "expected_left"),
        [
            ("L10", 10, True),
            ("R20", 20, False),
            ("L0", 0, True),
            ("R99", 99, False),
        ]
    )
    def test_translate_instruction(self, instruction: str, expected_steps: int, expected_left: bool):
        steps, left = translate_instruction(instruction)
        assert steps == expected_steps
        assert left == expected_left

class TestDecipherPassword:
    @pytest.mark.parametrize(
        ("inital_dial", "instructions", "expected_password"),
        [
            (Dial(0), ["R10", "L10", "R80", "L90"], 1),
            (Dial(50), ["L50", "R50", "L100", "R100"], 1),
            (Dial(25), ["L24", "R25", "L1", "R99"], 0),
            (Dial(0), ["R100", "L100", "R200", "L200"], 4),
        ]
    )
    def test_decipher_password(self, inital_dial: Dial, instructions: list, expected_password: int):
        assert decipher_password(inital_dial, instructions) == expected_password

class TestLoadInstructions:
    # use mocked file reading (temp directory)
    def test_load_instructions_from_file(self):
        instructions = ["R10", "L20", "R30", "L40"]
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as temp_file:
            temp_file.write(' \n'.join(instructions))
            temp_file_path = temp_file.name
        try:
            loaded_instructions = load_instructions_from_file(temp_file_path)
            assert loaded_instructions == instructions
        finally:
            os.remove(temp_file_path)