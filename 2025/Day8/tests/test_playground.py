from .. import (
    JunctionBox as JB,
    get_distances,
    create_circuits,
    Circuit as C,
    from_lines,
    create_single_circuit,
)
import pytest
import numpy as np


@pytest.fixture
def test_input():
    return [
        "162,817,812",
        "57,618,57",
        "906,360,560",
        "592,479,940",
        "352,342,300",
        "466,668,158",
        "542,29,236",
        "431,825,988",
        "739,650,466",
        "52,470,668",
        "216,146,977",
        "819,987,18",
        "117,168,530",
        "805,96,715",
        "346,949,466",
        "970,615,88",
        "941,993,340",
        "862,61,35",
        "984,92,344",
        "425,690,689",
    ]


class TestPlayground:
    @pytest.mark.parametrize(
        ("source", "target", "equal"),
        [
            (JB((0, 0, 0)), JB((0, 0, 0)), True),
            (JB((1, 2, 3)), JB((1, 2, 3)), True),
            (JB((1, 2, 3)), JB((4, 5, 6)), False),
            (JB((1, 0, 0)), JB((0, 1, 0)), False),
        ],
    )
    def test_junction_box_equality(self, source, target, equal):
        assert (source == target) is equal

    @pytest.mark.parametrize(
        ("source", "target", "expected_distance"),
        [
            (JB((0, 0, 0)), JB((1, 0, 0)), 1.0),
            (JB((0, 0, 0)), JB((0, 3, 4)), 5.0),
            (JB((1, 2, 3)), JB((4, 6, 8)), ((3**2 + 4**2 + 5**2) ** 0.5)),
        ],
    )
    def test_distance_to(self, source, target, expected_distance):
        assert np.isclose(source.distance_to(target), expected_distance)

    @pytest.mark.parametrize(
        ("source", "target", "expected_source", "expected_target"),
        [
            (
                C([JB((0, 0, 0))]),
                C([JB((1, 0, 0))]),
                [JB((0, 0, 0)), JB((1, 0, 0))],
                [],
            ),
            (
                C([JB((0, 0, 0)), JB((2, 2, 2))]),
                C([JB((1, 1, 1))]),
                [JB((0, 0, 0)), JB((2, 2, 2)), JB((1, 1, 1))],
                [],
            ),
        ],
    )
    def test_circuit_merge(self, source, target, expected_source, expected_target):
        source.merge(target)
        assert source.junction_boxes == expected_source
        assert target.junction_boxes == expected_target

    @pytest.mark.parametrize(
        ("circuit", "jb", "expected"),
        [
            (C([JB((0, 0, 0)), JB((1, 1, 1))]), JB((0, 0, 0)), True),
            (C([JB((0, 0, 0)), JB((1, 1, 1))]), JB((2, 2, 2)), False),
        ],
    )
    def test_circuit_has_junction_box(self, circuit, jb, expected):
        assert circuit.has_junction_box(jb) is expected

    def test_from_lines(self, test_input):
        junction_boxes = from_lines(test_input)
        expected_positions = [
            (162, 817, 812),
            (57, 618, 57),
            (906, 360, 560),
            (592, 479, 940),
            (352, 342, 300),
            (466, 668, 158),
            (542, 29, 236),
            (431, 825, 988),
            (739, 650, 466),
            (52, 470, 668),
            (216, 146, 977),
            (819, 987, 18),
            (117, 168, 530),
            (805, 96, 715),
            (346, 949, 466),
            (970, 615, 88),
            (941, 993, 340),
            (862, 61, 35),
            (984, 92, 344),
            (425, 690, 689),
        ]
        for jb, expected_position in zip(junction_boxes, expected_positions):
            assert jb.position == expected_position

    def test_create_circuits(self, test_input):
        junction_boxes = from_lines(test_input)
        distances = get_distances(junction_boxes)
        circuits = create_circuits(junction_boxes, distances, connection_count=10)
        # Just check the number of circuits created for this test input
        assert circuits == 40

    def test_create_single_circuit(self, test_input):
        junction_boxes = from_lines(test_input)
        distances = get_distances(junction_boxes)
        result = create_single_circuit(junction_boxes, distances)
        # Just check the result for this test input
        assert result == 25272