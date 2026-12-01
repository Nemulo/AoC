class TachyonMatrix:
    def __init__(self, data: list[str]):
        self.data = data

    def count_splits(self):
        current_count = 0
        current_beams = []
        next_beams = []
        for row in self.data:
            for idx, char in enumerate(row):
                if char == "S":
                    next_beams.append(idx)
                elif char == "^" and idx in current_beams:
                    current_count += 1
                    next_beams.append(idx + 1)
                    next_beams.append(idx - 1)
                else:
                    if idx in current_beams:
                        next_beams.append(idx)
            # prune next_beams to valid indices
            current_beams = [idx for idx in next_beams if 0 <= idx < len(row)]
            current_beams = list(set(current_beams))  # remove duplicates
            next_beams = []
        return current_count

    def count_timelines(self):
        start_point = self.data[0].index("S")
        current_paths = {start_point: 1}
        next_paths = {}
        for r in range(1, len(self.data)):
            print(f"Row {r}, current paths: {len(current_paths)}")
            for path, encountered in current_paths.items():
                char = self.data[r][path]
                if char == "^":
                    if path + 1 not in next_paths:
                        next_paths[path + 1] = encountered
                    else:
                        next_paths[path + 1] += encountered
                    if path - 1 not in next_paths:
                        next_paths[path - 1] = encountered
                    else:
                        next_paths[path - 1] += encountered
                else:
                    if path in next_paths:
                        next_paths[path] += encountered
                    else:
                        next_paths[path] = encountered
            current_paths = {
                idx: count
                for idx, count in next_paths.items()
                if 0 <= idx < len(self.data[r])
            }
            next_paths = {}
        return sum(current_paths.values())

    @classmethod
    def from_lines(cls, lines):
        return cls(lines)

# Sucess! Good job on both parts of the lab.

if __name__ == "__main__":
    with open("input.txt") as f:
        lines = [line.strip() for line in f.readlines()]
    matrix = TachyonMatrix.from_lines(lines)
    timeline_count = matrix.count_timelines()
    print("Total timelines:", timeline_count)
