class Ingredients:
    def __init__(
        self, fresh_ranges: list[tuple[int, int]], available_ingredients: list[int]
    ):
        self.fresh_ranges = fresh_ranges
        self.available_ingredients = available_ingredients

    @classmethod
    def load_from_file(cls, file_path: str) -> "Ingredients":
        fresh_ranges = []
        available_ingredients = []
        with open(file_path, "r") as file:
            reading_range = True
            for line in file:
                if line.strip() == "":
                    reading_range = False
                    continue
                if reading_range:
                    start, end = map(int, line.strip().split("-"))
                    fresh_ranges.append((start, end))
                else:
                    available_ingredients.append(int(line.strip()))
        return cls(fresh_ranges, available_ingredients)

    def is_fresh(self, ingredient: int) -> bool:
        for start, end in self.fresh_ranges:
            if start <= ingredient <= end:
                return True
        return False

    def count_fresh_ingredients(self) -> int:
        return sum(
            1 for ingredient in self.available_ingredients if self.is_fresh(ingredient)
        )

    def all_fresh_ingredients(self) -> int:
        reduced_ranges = self.reduce_ranges(self.fresh_ranges)
        fresh_count = 0
        for start, end in reduced_ranges:
            fresh_count += end - start + 1
        return fresh_count

    @staticmethod
    def reduce_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
        """
        Get a list of ranges and reduce them by merging overlapping or contiguous ranges.
        :param ranges: List of tuples representing ranges (start, end)
        :return: Reduced list of ranges
        """
        if not ranges:
            return []

        # Sort ranges by their start value
        sorted_ranges = sorted(ranges, key=lambda x: x[0])
        reduced = [sorted_ranges[0]]
        for current in sorted_ranges[1:]:
            last = reduced[-1]
            if current[0] <= last[1] + 1:  # Overlapping or contiguous ranges
                reduced[-1] = (last[0], max(last[1], current[1]))  # Merge
            else:
                reduced.append(current)
        return reduced


# Good job! correct solution.

if __name__ == "__main__":
    # Example usage
    ingredients = Ingredients.load_from_file("input.txt")
    print("Number of fresh ingredients:", ingredients.all_fresh_ingredients())
