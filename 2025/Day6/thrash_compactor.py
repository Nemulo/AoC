import numpy as np


class Equation:
    def __init__(self):
        self.numbers = []
        self.operator = ""

    def add_number(self, number: int):
        self.numbers.append(number)

    def set_operator(self, operator: str):
        self.operator = operator

    def evaluate(self) -> int:
        if self.operator == "+":
            return sum(self.numbers)
        elif self.operator == "*":
            result = 1
            for number in self.numbers:
                result *= number
            return result
        else:
            raise ValueError(f"Unknown operator: {self.operator}")


class Homework:
    def __init__(self, data: list[Equation]):
        self.data = data

    @classmethod
    def load_from_file(cls, filepath: str) -> "Homework":
        data: list[Equation] = []
        with open(filepath, "r") as file:
            for idx, line in enumerate(file):
                line = line.strip()
                items_in_line = line.split()
                if idx == 0:
                    for item in items_in_line:
                        equation = Equation()
                        equation.add_number(int(item))
                        data.append(equation)
                else:
                    for item_idx, item in enumerate(items_in_line):
                        if item in ["+", "*"]:
                            data[item_idx].set_operator(item)
                        else:
                            data[item_idx].add_number(int(item))
        return cls(data)

    @classmethod
    def advanced_load_from_file(cls, filepath: str) -> "Homework":
        data_matrix = []
        with open(filepath, "r") as file:
            for line in file:
                # do not strip the line to perserve spaces
                row_data = []
                for item in line:
                    if item == "\n":
                        continue
                    if item in ["+", "*"]:
                        row_data.append(item)
                    elif item.isdigit():
                        row_data.append(int(item))
                    else:  # probably a space
                        row_data.append(None)
                data_matrix.append(row_data)
        fixed_data_array = cls.fix_data_matrix(data_matrix)
        # after we fixed the data matrix, we can now create Equation instances
        # but first -> data are read right to left so we need to reverse the columns
        fixed_data_array = np.fliplr(fixed_data_array)
        # and additionally, data are read top to bottom, so we need to transpose the array
        fixed_data_array = fixed_data_array.T
        # and now we can create equations -> rows with np.nans will be skipped
        data = []
        equation = Equation()
        for row in fixed_data_array:
            if all((item is np.nan) or (item is None) for item in row):
                if equation is not None:
                    data.append(equation)
                equation = Equation()
                continue
            row_as_list: list = row.tolist()
            row_as_list = [row_item for row_item in row_as_list if row_item is not None]
            if row_as_list[-1] in ["+", "*"]:
                operator = row_as_list.pop(-1)
                equation.set_operator(operator)
            number = 0
            for idx, item in enumerate(row_as_list):
                number += item * (10 ** (len(row_as_list) - idx - 1))
            equation.add_number(number)
        if equation is not None:
            data.append(equation)
        return cls(data)

    @staticmethod
    def fix_data_matrix(data_matrix: list[list]) -> np.ndarray:
        # first things first: all columns that contain only `None` will be replaced with np.nan
        data_array = np.asarray(data_matrix, dtype=object)
        for col_idx in range(data_array.shape[1]):
            column = data_array[:, col_idx]
            if all(item is None for item in column):
                data_array[:, col_idx] = np.nan
        return data_array

    def grand_total(self) -> int:
        return sum(equation.evaluate() for equation in self.data)


# sub optimal solution but correct! good job!

if __name__ == "__main__":
    # Example usage
    homework = Homework.advanced_load_from_file("input.txt")
    print(f"Grand Total: {homework.grand_total()}")
