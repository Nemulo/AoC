def has_repeated_pattern(number: str) -> bool:
    """
    Check if a given string has repeated patterns in its digits - twice the same sequence of digits.
    For example:
    - 11 has repeated pattern "1"
    - 1212 has repeated pattern "12"
    - 123123 has repeated pattern "123"
    and so on.
    :param number: The integer to check for repeated patterns.
    :return: True if the number has repeated patterns, False otherwise.
    """
    if len(number) % 2 != 0:
        return False

    prefix = number[: len(number) // 2]
    suffix = number[len(number) // 2 :]

    if prefix == suffix:
        return True
    return False


def split_string_equally(data: str, part_length: int):
    if len(data) <= part_length:
        raise ValueError(
            f"Cannot split string of length {len(data)} into multiple equal parts of {part_length} strings"
        )
    result = [data[i : i + part_length] for i in range(0, len(data), part_length)]
    first_part_length = len(result[0])
    if not all(len(item) == first_part_length for item in result):
        raise ValueError(f"Not all parts are equally long - string is invalid")
    return result


def has_advanced_repeated_pattern(number: str) -> bool:
    """
    Advanced version of method "has repeated_pattern"
    instead of looking for exactly 2 occurences in id
    this one looks for at least 2 occurences (and more)
    e.g. 121212 has "12" repeating etc.
    """
    possible_groups = repeating_groups(len(number))
    for group_length in possible_groups:
        parts = split_string_equally(number, group_length)
        first_part = parts[0]
        if all(part == first_part for part in parts):
            return True
    return False


def repeating_groups(number: int) -> list[int]:
    """
    Method to calculate how can number be split into repeating groups
    E.g.
    2 can be 1 + 1
    4 can be 1 + 1 + 1 + 1 but also 2 + 2
    etc
    """
    divisors = []
    for i in range(1, number):
        if number % i == 0:
            divisors.append(i)
    return divisors


def parse_input_file(file_path: str) -> list[tuple[str, str]]:
    """
    Parses the input file and returns a list of tuples containing range pairs.
    :param file_path: Path to the input file.
    :return: List of tuples with range pairs.
    """
    range_pairs = []
    with open(file_path, "r") as file:
        # all in one line, comma separated
        line = file.readline().strip()
        ranges = line.split(",")
        for r in ranges:
            start, end = r.split("-")
            range_pairs.append((start, end))
    return range_pairs


def check_range(id_range: tuple[str, str]) -> int:
    """Checks range for repeated patterns and returns the sum of repeated ids in range
    :param id_range: tuple of strings representing start of id range and end of id range (last number included)
    """
    range_start_int = int(id_range[0])
    range_end_int = int(id_range[1])
    faulty_id_sum = 0
    for i in range(range_start_int, range_end_int + 1):
        if has_repeated_pattern(str(i)):
            faulty_id_sum += i
    return faulty_id_sum


def advanced_check_range(id_range: tuple[str, str]) -> int:
    range_start_int = int(id_range[0])
    range_end_int = int(id_range[1])
    faulty_id_sum = 0
    for i in range(range_start_int, range_end_int + 1):
        if has_advanced_repeated_pattern(str(i)):
            faulty_id_sum += i
    return faulty_id_sum


def calculate_faulty_ids_sum(range_pairs: list[tuple[str, str]]) -> int:
    """
    Calculate the sum of faulty gift IDs from the input file.
    :param file_path: Path to the input file.
    :return: Sum of faulty gift IDs.
    """
    total_faulty_sum = 0
    for id_range in range_pairs:
        total_faulty_sum += check_range(id_range)
    return total_faulty_sum


def advanced_calculate_faulty_ids_sum(range_pairs: list[tuple[str, str]]) -> int:
    total_faulty_sum = 0
    for id_range in range_pairs:
        total_faulty_sum += advanced_check_range(id_range)
    return total_faulty_sum


# first part correct!
# second part correct!


if __name__ == "__main__":
    input_file_path = "input.txt"
    range_pairs = parse_input_file(input_file_path)
    total_sum = advanced_calculate_faulty_ids_sum(range_pairs)
    print(f"Total sum of faulty gift IDs: {total_sum}")
