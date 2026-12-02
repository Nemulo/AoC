use std::io;

// Colors in order: r, o, y, g, b, v (6)

fn read_input() -> io::Result<String> {
    let inventory = std::fs::read_to_string("input.txt")?;
    Ok(inventory)
}

/// Index of a color byte. A `match` jumps straight to the answer instead of
/// scanning a KEYS array with `position()` for every character.
/// Works on bytes (u8) because the input is plain ASCII: no UTF-8 decoding.
#[inline]
fn color_index(b: u8) -> i64 {
    match b {
        b'r' => 0,
        b'o' => 1,
        b'y' => 2,
        b'g' => 3,
        b'b' => 4,
        b'v' => 5,
        _ => panic!("unexpected character {:?}", b as char),
    }
}

fn part1(input: &str) -> io::Result<i64> {
    let mut pos: i64 = 0;
    let mut steps: i64 = 0;
    for b in input.trim().bytes() {
        let next_pos = color_index(b);
        let shift = pos - next_pos;
        if shift < 0 {
            steps -= shift;
        } else {
            steps += 6 - shift;
        }
        pos = next_pos;
    }
    Ok(steps)
}

fn part2(input: &str) -> io::Result<i64> {
    let s = input.trim();
    // Before: unique colors in a HashSet -> Vec of indexes (0 mapped to 6) -> sort -> take first.
    // That is the minimum of the mapped indexes, so track the minimum directly:
    // one pass, no HashSet, no Vec, no sort.
    let mut smallest = 6;
    for b in s.bytes() {
        let idx = match color_index(b) {
            0 => 6,
            i => i,
        };
        if idx < smallest {
            smallest = idx;
            if smallest == 1 {
                break; // 1 is the lowest possible value, nothing left to find
            }
        }
    }
    Ok(6 * s.len() as i64 - (6 - smallest))
}

fn main() {
    let input: String = aoc_utils::timed!("read input", read_input().unwrap());
    let p1: i64 = aoc_utils::timed!("part01", part1(&input).unwrap());
    let p2: i64 = aoc_utils::timed!("part02", part2(&input).unwrap());
    println!("Part01: {}", p1);
    println!("Part02: {}", p2);
}
