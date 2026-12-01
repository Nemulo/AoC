import numpy as np


class WarehouseMap:
    def __init__(self, data: np.ndarray):
        self.warehouse = data

    @property
    def height(self) -> int:
        return self.warehouse.shape[0]

    @property
    def width(self) -> int:
        return self.warehouse.shape[1]

    @staticmethod
    def space_occupied(warehouse_map: np.ndarray, position: tuple[int, int]) -> bool:
        """
        Check whether the given position is occupied by an obstacle.
        """
        x, y = position
        return warehouse_map[y, x] == 1  # Assuming 1 represents an obstacle

    @classmethod
    def load_from_file(cls, file_path: str) -> "WarehouseMap":
        cols = []
        with open(file_path, "r") as f:
            for line in f:
                current_row = []
                for char in line.strip():
                    if char == "@":
                        current_row.append(1)  # item
                    else:
                        current_row.append(0)  # Free space
                cols.append(current_row)
        data = np.asarray(cols, dtype=np.int8)
        return cls(data)

    @staticmethod
    def item_accessible(warehouse_map: np.ndarray, position: tuple[int, int]) -> bool:
        """
        Check whether item is accessible
        at the given position - item is only accessible if there are <4 adjacent items (8 surrounding cells).
        :param position: (x, y) coordinates of the item
        :return: True if accessible, False otherwise
        """
        # solve first for corner cases
        check_indexes = [
            # top-left corner
            (-1, -1),
            # top edge
            (0, -1),
            # top-right corner
            (1, -1),
            # left edge
            (-1, 0),
            # right edge
            (1, 0),
            # bottom-left corner
            (-1, 1),
            # bottom edge
            (0, 1),
            # bottom-right corner
            (1, 1),
        ]
        # now check whether top edge is accesible - if y == 0
        x, y = position
        if y == 0:
            check_indexes = [(dx, dy) for dx, dy in check_indexes if dy != -1]
        if y == warehouse_map.shape[0] - 1:
            check_indexes = [(dx, dy) for dx, dy in check_indexes if dy != 1]
        if x == 0:
            check_indexes = [(dx, dy) for dx, dy in check_indexes if dx != -1]
        if x == warehouse_map.shape[1] - 1:
            check_indexes = [(dx, dy) for dx, dy in check_indexes if dx != 1]
        # now that we have solved all edge cases we can count adjacent items
        adjacent_items = 0
        for dx, dy in check_indexes:
            neighbor_x = x + dx
            neighbor_y = y + dy
            if warehouse_map[neighbor_y, neighbor_x] == 1:
                adjacent_items += 1
        return adjacent_items < 4

    def count_accesible_items(self) -> int:
        """
        Count the number of accessible items in the warehouse.
        :return: Number of accessible items
        """
        accessible_count = 0
        for y in range(self.height):
            for x in range(self.width):
                if self.space_occupied(self.warehouse, (x, y)):
                    if self.item_accessible(self.warehouse, (x, y)):
                        accessible_count += 1
        return accessible_count

    def advanced_count_accessible_items(self) -> int:
        """
        Advanced method to count the number of accessible items in the warehouse.
        This method upgrades original method by using multiple iterations while removing
        already counted items from the warehouse map until no more items can be removed.
        :return: Number of accessible items
        """
        warehouse_map_copy = self.warehouse.copy()
        # perform first iteration
        indexes_to_clear = []
        total_accessible_count = 0
        for x in range(self.width):
            for y in range(self.height):
                if self.space_occupied(warehouse_map_copy, (x, y)):
                    if self.item_accessible(warehouse_map_copy, (x, y)):
                        indexes_to_clear.append((x, y))
                        total_accessible_count += 1
        while indexes_to_clear:
            for x, y in indexes_to_clear:
                warehouse_map_copy[y, x] = 0  # Clear the item
            indexes_to_clear = []
            for x in range(self.width):
                for y in range(self.height):
                    if self.space_occupied(warehouse_map_copy, (x, y)):
                        if self.item_accessible(warehouse_map_copy, (x, y)):
                            indexes_to_clear.append((x, y))
                            total_accessible_count += 1
        return total_accessible_count


# Good job! both parts are complete.

if __name__ == "__main__":
    warehouse_map = WarehouseMap.load_from_file("input.txt")
    accessible_items = warehouse_map.advanced_count_accessible_items()
    print(f"Number of accessible items: {accessible_items}")
