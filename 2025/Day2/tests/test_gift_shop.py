import pytest
import os
import tempfile

from .. import (
    has_repeated_pattern,
    check_range,
    parse_input_file,
    calculate_faulty_ids_sum,
    repeating_groups,
    split_string_equally,
    has_advanced_repeated_pattern,
)


class TestGiftShop:
    @pytest.mark.parametrize(
        ("input_string", "expected_result"),
        [
            ("153", False),
            ("114", False),
            ("11", True),
            ("22", True),
            ("99", True),
            ("1010", True),
            ("1000", False),
            ("1024", False),
            ("1212", True),
            ("123123", True),
            ("12341234", True),
            ("12345678", False),
            ("123456123456", True),
            ("38345383", False),
            ("3834538345", True),
        ],
    )
    def test_has_repeated_pattern(self, input_string: str, expected_result: bool):
        assert has_repeated_pattern(input_string) == expected_result

    def test_parse_input_file(self):
        test_content = "100-200,300-400,500-600"
        expected_output = [("100", "200"), ("300", "400"), ("500", "600")]

        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(test_content.encode())
            temp_file_path = temp_file.name

        try:
            result = parse_input_file(temp_file_path)
            assert result == expected_output
        finally:
            os.remove(temp_file_path)

    @pytest.mark.parametrize(
        ("input_range", "expected_sum"),
        [
            (("11", "22"), 33),
            (("95", "115"), 99),
            (("998", "1012"), 1010),
            (("1188511880", "1188511890"), 1188511885),
            (("222220", "222224"), 222222),
            (("1698522", "1698528"), 0),
            (("446443", "446449"), 446446),
            (("38593856", "38593862"), 38593859),
        ],
    )
    def test_check_range(self, input_range, expected_sum):
        assert check_range(input_range) == expected_sum

    def test_calculate_faulty_ids_sum(self):
        test_content = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
        expected_sum = 1227775554
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(test_content.encode())
            temp_file_path = temp_file.name
        try:
            range_pairs = parse_input_file(temp_file_path)
            result = calculate_faulty_ids_sum(range_pairs)
            assert result == expected_sum
        finally:
            os.remove(temp_file_path)

    @pytest.mark.parametrize(
        ("input_number", "expected_divisors"),
        [
            (1, []),
            (2, [1]),
            (3, [1]),
            (4, [1, 2]),
            (6, [1, 2, 3]),
            (9, [1, 3]),
            (11, [1]),
            (17, [1]),
            (18, [1, 2, 3, 6, 9]),
            (22, [1, 2, 11]),
        ],
    )
    def test_repeating_groups(self, input_number: int, expected_divisors: list[int]):
        assert repeating_groups(input_number) == expected_divisors

    @pytest.mark.parametrize(
        ("input_string", "parts"),
        [
            # length is less or equal to parts
            ("abc", 4),
            ("abc", 3),
            # string cannot be equally split
            ("abc", 2),
            ("abcdefg", 3),
            ("abcdefg", 4),
            ("abcdefg", 5),
        ],
    )
    def test_split_strings_equally_invalid(self, input_string: str, parts: int):
        with pytest.raises(ValueError):
            split_string_equally(input_string, parts)

    @pytest.mark.parametrize(
        ("input_string", "parts", "expected_outcome"),
        [
            (
                "abcdefghijkl",
                1,
                ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l"],
            ),
            ("abcdefghijkl", 2, ["ab", "cd", "ef", "gh", "ij", "kl"]),
            ("abcdefghijkl", 3, ["abc", "def", "ghi", "jkl"]),
            ("abcdefghijkl", 4, ["abcd", "efgh", "ijkl"]),
            ("abcdefghijkl", 6, ["abcdef", "ghijkl"]),
        ],
    )
    def test_split_strings_equally_valid(
        self, input_string: str, parts: int, expected_outcome: list[str]
    ):
        assert split_string_equally(input_string, parts) == expected_outcome

    @pytest.mark.parametrize(
        ("input_string", "expected_result"),
        [
            ("11", True),
            ("12", False),
            ("222", True),
            ("223", False),
            ("1010", True),
            ("1111", True),
            ("1011", False),
            ("14111", False),
            ("123456", False),
            ("123123", True),
            ("121212", True),
            ("824824824", True),
            ("123456123456123456", True),
            ("123123123123123", True),
            ("12312312312", False),
        ],
    )
    def test_has_advanced_repeated_pattern(
        self, input_string: str, expected_result: bool
    ):
        assert has_advanced_repeated_pattern(input_string) == expected_result
