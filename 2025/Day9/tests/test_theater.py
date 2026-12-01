from .. import (
    load_from_input,
    find_biggest_area,
    calculate_area,
    OrthogonalPolygon,
)
import pytest


@pytest.fixture
def sample_data():
    return ["7,1", "11,1", "11,7", "9,7", "9,5", "2,5", "2,3", "7,3"]


class TestTheater:

    def test_load_from_input(self, sample_data):
        expected_tiles = [
            (7, 1),
            (11, 1),
            (11, 7),
            (9, 7),
            (9, 5),
            (2, 5),
            (2, 3),
            (7, 3),
        ]
        assert load_from_input(sample_data) == expected_tiles

    def test_find_biggest_area(self, sample_data):
        tiles = load_from_input(sample_data)
        assert find_biggest_area(tiles) == 50  # Expected area based on provided tiles

    def test_calculate_area(self):
        start = (2, 2)
        end = (3, 3)
        assert calculate_area(start, end) == 4  # (3-2+1)*(3-2+1) = 2*2 = 4

    def test_find_biggest_limited_area(self, sample_data):
        tiles = load_from_input(sample_data)
        poly = OrthogonalPolygon(tiles)
        max_area, max_area_points = poly.find_biggest_limited_area()
        assert max_area == 24
        assert max_area_points == ((9, 5), (2, 3))
