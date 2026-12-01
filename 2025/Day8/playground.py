class JunctionBox:
    def __init__(self, position: tuple[int, int, int]):
        self.position = position

    def distance_to(self, other: "JunctionBox") -> float:
        return (
            (self.position[0] - other.position[0]) ** 2
            + (self.position[1] - other.position[1]) ** 2
            + (self.position[2] - other.position[2]) ** 2
        ) ** 0.5

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, JunctionBox):
            return NotImplemented
        return self.position == other.position


def get_distances(
    junction_boxes: list[JunctionBox],
) -> dict[float, list[tuple[JunctionBox, JunctionBox]]]:
    distances = {}
    for i in range(len(junction_boxes)):
        for j in range(i + 1, len(junction_boxes)):
            distance = junction_boxes[i].distance_to(junction_boxes[j])
            if distance not in distances:
                distances[distance] = [(junction_boxes[i], junction_boxes[j])]
            else:
                distances[distance].append((junction_boxes[i], junction_boxes[j]))
    return distances


class Circuit:
    def __init__(self, junction_boxes: list[JunctionBox]):
        self.junction_boxes = junction_boxes

    def merge(self, other: "Circuit"):
        for jb in other.junction_boxes:
            if jb not in self.junction_boxes:
                self.junction_boxes.append(jb)
        other.junction_boxes = []

    def has_junction_box(self, jb: JunctionBox) -> bool:
        return jb in self.junction_boxes


def from_lines(lines: list[str]) -> list[JunctionBox]:
    junction_boxes = []
    for line in lines:
        x, y, z = map(int, line.split(","))
        junction_boxes.append(JunctionBox((x, y, z)))
    return junction_boxes


def create_circuits(
    junction_boxes: list[JunctionBox],
    distances: dict[float, list[tuple[JunctionBox, JunctionBox]]],
    connection_count: int,
) -> int:
    circuits = [Circuit([jb]) for jb in junction_boxes]
    remaining_connections = connection_count
    sorted_distances = sorted(distances.keys())
    for distance in sorted_distances:
        if remaining_connections <= 0:
            break
        for jb1, jb2 in distances[distance]:
            circuit1 = next(c for c in circuits if c.has_junction_box(jb1))
            circuit2 = next(c for c in circuits if c.has_junction_box(jb2))
            if circuit1 != circuit2:
                circuit1.merge(circuit2)
                circuits.remove(circuit2)
            remaining_connections -= 1
            if remaining_connections <= 0:
                break
    sorted_circuits = sorted(
        circuits, key=lambda c: len(c.junction_boxes), reverse=True
    )
    return (
        len(sorted_circuits[0].junction_boxes)
        * len(sorted_circuits[1].junction_boxes)
        * len(sorted_circuits[2].junction_boxes)
    )


def create_single_circuit(
    junction_boxes: list[JunctionBox],
    distances: dict[float, list[tuple[JunctionBox, JunctionBox]]],
) -> int | None:
    circuits = [Circuit([jb]) for jb in junction_boxes]
    sorted_distances = sorted(distances.keys())
    last_pair_of_connected_jbs = (None, None)
    for distance in sorted_distances:
        for jb1, jb2 in distances[distance]:
            circuit1 = next(c for c in circuits if c.has_junction_box(jb1))
            circuit2 = next(c for c in circuits if c.has_junction_box(jb2))
            if circuit1 != circuit2:
                circuit1.merge(circuit2)
                circuits.remove(circuit2)
                last_pair_of_connected_jbs = (jb1, jb2)
            if len(circuits) == 1:
                return (
                    last_pair_of_connected_jbs[0].position[0]
                    * last_pair_of_connected_jbs[1].position[0]
                )
    return None


# Good but maybe sub-optimal solution!

if __name__ == "__main__":
    with open("input.txt") as f:
        lines = f.read().strip().splitlines()
    junction_boxes = from_lines(lines)
    distances = get_distances(junction_boxes)
    result = create_single_circuit(junction_boxes, distances)
    print("Result:", result)
