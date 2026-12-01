from .. import WarehouseMap
import pytest
import os
import tempfile
import numpy as np


@pytest.fixture
def warehouse_map_fixture():
    data = [
        [0, 0, 1, 1, 0, 1, 1, 1, 1, 0],
        [1, 1, 1, 0, 1, 0, 1, 0, 1, 1],
        [1, 1, 1, 1, 1, 0, 1, 0, 1, 1],
        [1, 0, 1, 1, 1, 1, 0, 0, 1, 0],
        [1, 1, 0, 1, 1, 1, 1, 0, 1, 1],
        [0, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [0, 1, 0, 1, 0, 1, 0, 1, 1, 1],
        [1, 0, 1, 1, 1, 0, 1, 1, 1, 1],
        [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
        [1, 0, 1, 0, 1, 1, 1, 0, 1, 0],
    ]
    data = np.asarray(data, dtype=np.int8)
    return WarehouseMap(data)


class TestWarehouseMap:
    def test_load_from_file(self):
        # Create a temporary file with test data
        test_data = "@..\n..@\n.@."
        with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
            tmp_file.write(test_data.encode())
            tmp_file_path = tmp_file.name

        try:
            warehouse_map = WarehouseMap.load_from_file(tmp_file_path)
            expected_data = np.asarray([[1, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=np.int8)
            assert (warehouse_map.warehouse == expected_data).all()
        finally:
            os.remove(tmp_file_path)

    def test_map_height_width(self, warehouse_map_fixture: WarehouseMap):
        assert warehouse_map_fixture.height == 10
        assert warehouse_map_fixture.width == 10

    @pytest.mark.parametrize(
        "position, expected",
        [
            # just test whole first row
            ((0, 0), False),
            ((1, 0), False),
            ((2, 0), True),
            ((3, 0), True),
            ((4, 0), False),
            ((5, 0), True),
            ((6, 0), True),
            ((7, 0), True),
            ((8, 0), True),
            ((9, 0), False),
        ],
    )
    def test_space_occupied(
        self,
        warehouse_map_fixture: WarehouseMap,
        position: tuple[int, int],
        expected: bool,
    ):
        assert (
            warehouse_map_fixture.space_occupied(
                warehouse_map_fixture.warehouse, position
            )
            == expected
        )

    @pytest.mark.parametrize(
        "position, expected",
        [
            # test first two rows
            ((2, 0), True),
            ((3, 0), True),
            ((5, 0), True),
            ((6, 0), True),
            ((7, 0), False),
            ((8, 0), True),
            ((0, 1), True),
            ((1, 1), False),
            ((2, 1), False),
            ((4, 1), False),
            ((6, 1), False),
            ((8, 1), False),
            ((9, 1), False),
        ],
    )
    def test_item_accesible(
        self,
        warehouse_map_fixture: WarehouseMap,
        position: tuple[int, int],
        expected: bool,
    ):
        assert (
            warehouse_map_fixture.item_accessible(
                warehouse_map_fixture.warehouse, position
            )
            == expected
        )

    def test_count_accesible_items(self, warehouse_map_fixture: WarehouseMap):
        assert warehouse_map_fixture.count_accesible_items() == 13

    def test_advanced_count_accessible_items(self, warehouse_map_fixture: WarehouseMap):
        assert warehouse_map_fixture.advanced_count_accessible_items() == 43
