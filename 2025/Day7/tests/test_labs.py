from .. import TachyonMatrix
import pytest


@pytest.fixture
def sample_input():
    return [
        ".......S.......",
        "...............",
        ".......^.......",
        "...............",
        "......^.^......",
        "...............",
        ".....^.^.^.....",
        "...............",
        "....^.^...^....",
        "...............",
        "...^.^...^.^...",
        "...............",
        "..^...^.....^..",
        "...............",
        ".^.^.^.^.^...^.",
        "...............",
    ]


class TestTachyonMatrix:

    def test_from_lines(self, sample_input):
        matrix = TachyonMatrix.from_lines(sample_input)
        assert matrix.data == sample_input

    def test_count_splits(self, sample_input):
        matrix = TachyonMatrix.from_lines(sample_input)
        assert matrix.count_splits() == 21

    def test_count_timelines(self, sample_input):
        matrix = TachyonMatrix.from_lines(sample_input)
        assert matrix.count_timelines() == 40