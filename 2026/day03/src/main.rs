use std::io;
// we collect the idxes of where the # is - not per line, but sequentially
//  then for each item we first check next index - technically this is the smaller square
// or rather read per line only indexes, check always first against all the other in the given line,
// or better take both at the same time ?
// basically for idx in idxs[..idxs.len() - 1]
// for neigh_idx in idxs[1..]
fn read_input() -> io::Result<String> {
    let forest = std::fs::read_to_string("input.txt")?;
    Ok(forest)
}

/// The forest in two forms:
/// - `trees`: per row, the sorted columns that have a tree (what the loops walk over)
/// - `grid`:  one flat bool per cell, so "is there a tree at (r, c)?" is a single read
struct Forest {
    trees: Vec<Vec<usize>>,
    grid: Vec<bool>,
    width: usize,
    height: usize,
}

impl Forest {
    /// Is there a tree at (row, col)? Anything outside the map is simply false.
    #[inline]
    fn has_tree(&self, row: usize, col: usize) -> bool {
        row < self.height && col < self.width && self.grid[row * self.width + col]
    }
}

fn process_input(input: &str) -> Forest {
    let lines: Vec<&str> = input.lines().collect();
    let height = lines.len();
    let width = lines.iter().map(|l| l.len()).max().unwrap_or(0);

    let mut trees: Vec<Vec<usize>> = Vec::with_capacity(height);
    let mut grid = vec![false; width * height];
    for (r, line) in lines.iter().enumerate() {
        // bytes instead of chars: the input is plain ASCII
        let tree_idxs: Vec<usize> = line
            .bytes()
            .enumerate()
            .filter(|&(_, b)| b == b'#')
            .map(|(i, _)| i)
            .collect();
        for &c in &tree_idxs {
            grid[r * width + c] = true;
        }
        trees.push(tree_idxs);
    }
    Forest { trees, grid, width, height }
}

fn part01(forest: &Forest) -> usize {
    let mut tree_count: usize = 0;
    for (row_idx, row) in forest.trees.iter().enumerate() {
        if row.len() < 2 {
            continue;
        }
        for (s, &idx_start) in row[..row.len() - 1].iter().enumerate() {
            for &idx_next in &row[s + 1..] {
                let dist = idx_next - idx_start;
                // the row is sorted, so dist only grows: once the square
                // would end below the last row, no later idx_next can fit either
                if row_idx + dist >= forest.height {
                    break;
                }
                if forest.has_tree(row_idx + dist, idx_start)
                    && forest.has_tree(row_idx + dist, idx_next)
                {
                    tree_count += 1;
                }
            }
        }
    }
    tree_count
}

fn part02(forest: &Forest) -> usize {
    let mut tree_count: usize = 0;
    for (sr, srow) in forest.trees.iter().enumerate() {
        for &sc in srow {
            // e = second corner: same row or below, strictly to the right of s
            for (er, erow) in forest.trees.iter().enumerate().skip(sr) {
                // side v = (dr, dc); the side turning down from it is w = (dc, -dr)
                let dr = er - sr;
                // the other corners sit at column (col - dr). dr only grows with each
                // row, so once it is past sc, this row and every row below are impossible
                if dr > sc {
                    break;
                }
                // rows are sorted left to right, so walk from the right and stop at s's column
                for &ec in erow.iter().rev() {
                    if ec <= sc {
                        break;
                    }
                    let dc = ec - sc;
                    // lowest corner is at row er + dc; off the map -> try a smaller dc
                    if er + dc >= forest.height {
                        continue;
                    }
                    if forest.has_tree(sr + dc, sc - dr) && forest.has_tree(er + dc, ec - dr) {
                        tree_count += 1;
                    }
                }
            }
        }
    }
    tree_count
}

fn main() {
    let input = aoc_utils::timed!("read input", read_input().unwrap());
    let tree_map = aoc_utils::timed!("process input", process_input(&input));
    let p1 = aoc_utils::timed!("part01", part01(&tree_map));
    let p2 = aoc_utils::timed!("part02", part02(&tree_map));
    println!("Part01: {}", p1);
    println!("Part02: {}", p2);
}

#[cfg(test)]
mod tests {
    use super::*;

    const EXAMPLES: [&str; 6] = [
        "#...#\n.....\n.....\n.....\n#...#",
        "#.###\n.##.#\n##.##\n.#.#.\n.##.#",
        "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#",
        "#.#.#\n.....\n#.#.#\n.....\n#.#.#",
        "#####\n#####\n#####\n#####\n#####",
        "#..#\n.##.\n.##.\n#..#",
    ];

    const EXPECTED: [usize; 6] = [1, 1, 2, 5, 30, 2];

    #[test]
    fn part01_examples() {
        let got: Vec<usize> = EXAMPLES.iter().map(|e| part01(&process_input(e))).collect();
        println!("part01 on examples: {:?}", got);
        assert_eq!(got, EXPECTED);
    }

    const EXAMPLES_P2: [&str; 5] = [
        ".#...\n....#\n.....\n#....\n...#.",
        "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#",
        "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..",
        "#.###\n.##.#\n##.##\n.#.#.\n.##.#",
        "#######\n#######\n#######\n#######\n#######\n#######\n#######",
    ];

    const EXPECTED_P2: [usize; 5] = [1, 6, 6, 5, 196];

    #[test]
    fn part02_examples() {
        let got: Vec<usize> = EXAMPLES_P2
            .iter()
            .map(|e| part02(&process_input(e)))
            .collect();
        println!("part02 on examples: {:?}", got);
        assert_eq!(got, EXPECTED_P2);
    }
}
