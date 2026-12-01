from .. import Equation, Homework
import pytest
import os
import tempfile
import numpy as np


@pytest.fixture
def mock_homework():
    equations = [
        Equation(),
        Equation(),
        Equation(),
        Equation(),
    ]
    equations[0].numbers = [123, 45, 6]
    equations[0].operator = "*"
    equations[1].numbers = [328, 64, 98]
    equations[1].operator = "+"
    equations[2].numbers = [51, 387, 215]
    equations[2].operator = "*"
    equations[3].numbers = [64, 23, 314]
    equations[3].operator = "+"
    return Homework(data=equations)


class TestThrashCompactor:
    def test_load_homework_from_file(self):
        # Create a temporary file with test data
        data = "123 328  51 64 \n 45 64  387 23 \n  6 98  215 314\n*   +   *   +  "
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(data.encode())
            temp_file_path = temp_file.name
        try:
            homework = Homework.load_from_file(temp_file_path)

            assert len(homework.data) == 4

            assert homework.data[0].numbers == [123, 45, 6]
            assert homework.data[0].operator == "*"

            assert homework.data[1].numbers == [328, 64, 98]
            assert homework.data[1].operator == "+"

            assert homework.data[2].numbers == [51, 387, 215]
            assert homework.data[2].operator == "*"

            assert homework.data[3].numbers == [64, 23, 314]
            assert homework.data[3].operator == "+"

        finally:
            os.remove(temp_file_path)

    @pytest.mark.parametrize(
        "numbers, operator, expected_result",
        [
            ([123, 45, 6], "*", 123 * 45 * 6),
            ([328, 64, 98], "+", 328 + 64 + 98),
            ([51, 387, 215], "*", 51 * 387 * 215),
            ([64, 23, 314], "+", 64 + 23 + 314),
        ],
    )
    def test_equation(self, numbers, operator, expected_result):
        equation = Equation()
        for number in numbers:
            equation.add_number(number)
        equation.set_operator(operator)
        result = equation.evaluate()
        assert result == expected_result

    def test_grand_total(self, mock_homework):
        assert mock_homework.grand_total() == 4277556

    def test_fix_data_matrix(self):
        data_matrix = [
            [None, 1, 2, None, None, 2],
            [2, 2, 3, None, 1, 3],
            [1, 5, 4, None, 2, 1],
            ["+", None, None, None, "*", None],
        ]
        fixed_matrix = Homework.fix_data_matrix(data_matrix)
        expected_matrix = np.asarray(
            [
                [None, 1, 2, np.nan, None, 2],
                [2, 2, 3, np.nan, 1, 3],
                [1, 5, 4, np.nan, 2, 1],
                ["+", None, None, np.nan, "*", None],
            ],
            dtype=object,
        )
        for controll, compare in zip(fixed_matrix.flatten(), expected_matrix.flatten()):
            if isinstance(controll, float) and np.isnan(controll):
                assert isinstance(compare, float) and np.isnan(compare)
            else:
                assert controll == compare

    def test_advanced_load_from_file(self):
        data = "123 328  51 64 \n 45 64  387 23 \n  6 98  215 314\n*   +   *   +  "
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(data.encode())
            temp_file_path = temp_file.name
        try:
            homework = Homework.advanced_load_from_file(temp_file_path)

            assert len(homework.data) == 4

            assert homework.data[0].numbers == [4, 431, 623]
            assert homework.data[0].operator == "+"
            assert homework.data[1].numbers == [175, 581, 32]
            assert homework.data[1].operator == "*"
            assert homework.data[2].numbers == [8, 248, 369]
            assert homework.data[2].operator == "+"
            assert homework.data[3].numbers == [356, 24, 1]
            assert homework.data[3].operator == "*"
        finally:
            os.remove(temp_file_path)
