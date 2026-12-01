from bisect import bisect_left, bisect_right


class OrthogonalPolygon:
    def __init__(self, vertices):
        self.vertices = vertices
        self._preprocess()

    def _preprocess(self):
        xs = [p[0] for p in self.vertices]
        ys = [p[1] for p in self.vertices]
        self.bbox = (min(xs), min(ys), max(xs), max(ys))

        self.vertical = []  # (x, y_min, y_max)
        self.horizontal = []  # (y, x_min, x_max)

        n = len(self.vertices)
        for i in range(n):
            x1, y1 = self.vertices[i]
            x2, y2 = self.vertices[(i + 1) % n]

            if x1 == x2:
                self.vertical.append((x1, min(y1, y2), max(y1, y2)))
            else:
                self.horizontal.append((y1, min(x1, x2), max(x1, x2)))

        # Sort for fast searching
        self.vertical.sort()
        self.horizontal.sort()

    def find_biggest_limited_area(self):
        max_area = 0
        max_area_points = None
        for start_vertex in self.vertices:
            for end_vertex in self.vertices:
                if start_vertex == end_vertex:
                    continue
                rect_points = rect_from_points(start_vertex, end_vertex)
                rect_segments = [
                    (rect_points[i], rect_points[(i + 1) % 4]) for i in range(4)
                ]
                if all(segment_inside(seg, self) for seg in rect_segments):
                    area = calculate_area(start_vertex, end_vertex)
                    if area > max_area:
                        max_area = area
                        max_area_points = (start_vertex, end_vertex)
        return max_area, max_area_points


def rect_from_points(p1: tuple[int, int], p2: tuple[int, int]) -> list[tuple[int, int]]:
    rect_start = (min(p1[0], p2[0]), min(p1[1], p2[1]))
    rect_end = (max(p1[0], p2[0]), max(p1[1], p2[1]))
    return [
        rect_start,
        (rect_start[0], rect_end[1]),
        rect_end,
        (rect_end[0], rect_start[1]),
    ]


def load_from_input(data: list[str]) -> list[tuple[int, int]]:
    """
    Load theater tiles data from input strings.

    Each string in the input list represents either regular tile '.' or special tile '#'.
    returns a list of tuples where each tuple contains the row index and column index
    of special tiles.
    :param data: List of strings representing the theater layout.
    :return: List of tuples with coordinates of special tiles.
    """
    special_tiles = []
    for line in data:
        special_tiles.append(tuple(map(int, line.strip().split(","))))
    return special_tiles


def bbox_overlap(a, b):
    return not (a[2] < b[0] or a[0] > b[2] or a[3] < b[1] or a[1] > b[3])


def point_inside(x, y, poly: OrthogonalPolygon):
    minx, miny, maxx, maxy = poly.bbox
    if not (minx <= x <= maxx and miny <= y <= maxy):
        return False

    crossings = 0
    for ey, x1, x2 in poly.horizontal:
        if ey == y and x1 <= x <= x2:
            return True  # on boundary

        if ey > y:
            break

        if ey <= y:
            continue

        if x < x1:
            crossings += 1

    return crossings % 2 == 1


def segment_inside(segment, poly: OrthogonalPolygon):
    (x1, y1), (x2, y2) = segment

    # Segment bbox
    seg_bbox = (min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))
    if not bbox_overlap(seg_bbox, poly.bbox):
        return False

    horizontal = y1 == y2

    if horizontal:
        y = y1
        xmin, xmax = min(x1, x2), max(x1, x2)

        for ex, ey1, ey2 in poly.vertical:
            if ex <= xmin or ex >= xmax:
                continue
            if ey1 < y < ey2:
                return False  # crosses boundary

    else:  # vertical segment
        x = x1
        ymin, ymax = min(y1, y2), max(y1, y2)

        for ey, ex1, ex2 in poly.horizontal:
            if ey <= ymin or ey >= ymax:
                continue
            if ex1 < x < ex2:
                return False

    if horizontal:
        for ey, ex1, ex2 in poly.horizontal:
            if ey == y1 and xmin >= ex1 and xmax <= ex2:
                return True
    else:
        for ex, ey1, ey2 in poly.vertical:
            if ex == x1 and ymin >= ey1 and ymax <= ey2:
                return True

    if not point_inside(x1, y1, poly):
        return False
    if not point_inside(x2, y2, poly):
        return False

    return True


def find_biggest_area(tiles: list[tuple[int, int]]) -> int:
    """
    Find the size of the biggest rectangular area that can be formed
    using the special tiles.

    :param tiles: List of tuples with coordinates of special tiles.
    :return: Size of the biggest rectangular area.
    """
    if not tiles:
        return 0
    max_area = 0

    for start_tile in tiles:
        for end_tile in tiles:
            area = calculate_area(start_tile, end_tile)
            max_area = max(max_area, area)
    return max_area


def on_segment(px, py, ax, ay, bx, by):
    return min(ax, bx) <= px <= max(ax, bx) and min(ay, by) <= py <= max(ay, by)


def calculate_area(start: tuple[int, int], end: tuple[int, int]) -> int:
    return (abs(start[0] - end[0]) + 1) * (abs(start[1] - end[1]) + 1)


if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.readlines()
    tiles = load_from_input(data)
    biggest_area = find_biggest_area(tiles)
    print(f"The biggest area is: {biggest_area}")
