from .. import Ingredients
import pytest
import os
import tempfile


@pytest.fixture
def mock_ingredients():
    fresh_ranges = [(3, 5), (10, 14), (16, 20), (12, 18)]
    available_ingredients = [1, 5, 8, 11, 17, 32]
    return Ingredients(fresh_ranges, available_ingredients)


class TestCafeteria:
    def test_load_from_file(self):
        data = "3-5 \n10-14 \n16-20 \n12-18\n\n1\n5\n8\n11\n17\n32"
        with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
            tmp_file.write(data.encode())
            tmp_file_path = tmp_file.name
        ingredients = Ingredients.load_from_file(tmp_file_path)
        os.remove(tmp_file_path)
        assert ingredients.fresh_ranges == [(3, 5), (10, 14), (16, 20), (12, 18)]
        assert ingredients.available_ingredients == [1, 5, 8, 11, 17, 32]

    def test_is_fresh(self, mock_ingredients: Ingredients):
        assert not mock_ingredients.is_fresh(1)
        assert mock_ingredients.is_fresh(5)
        assert not mock_ingredients.is_fresh(8)
        assert mock_ingredients.is_fresh(11)
        assert mock_ingredients.is_fresh(17)
        assert not mock_ingredients.is_fresh(32)

    def test_count_fresh_ingredients(self, mock_ingredients: Ingredients):
        assert mock_ingredients.count_fresh_ingredients() == 3

    @pytest.mark.parametrize(
        "input_ranges, expected_reduced",
        [
            ([(1, 3), (2, 5), (6, 8)], [(1, 8)]),
            ([(10, 15), (12, 18), (20, 25)], [(10, 18), (20, 25)]),
            ([(1, 2), (3, 4), (5, 6)], [(1, 6)]),
            ([(1, 5), (6, 10), (12, 15)], [(1, 10), (12, 15)]),
            ([(1, 2), (4, 5), (7, 8)], [(1, 2), (4, 5), (7, 8)]),
        ],
    )
    def test_reduce_ranges(self, input_ranges, expected_reduced):
        assert Ingredients.reduce_ranges(input_ranges) == expected_reduced

    def test_all_fresh_ingredients(self, mock_ingredients: Ingredients):
        assert mock_ingredients.all_fresh_ingredients() == 14
