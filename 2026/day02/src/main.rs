use aoc_utils;
use std::collections::HashSet;
use std::io;

const KEYS: [char; 6] = ['r', 'o', 'y', 'g', 'b', 'v'];

fn read_input() -> io::Result<String> {
    let inventory = std::fs::read_to_string("input.txt")?;
    Ok(inventory)
}

fn part1(input: &str) -> io::Result<i64> {
    let mut pos: i64 = 0;
    let mut steps: i64 = 0;
    for c in input.trim().chars() {
        let next_pos = KEYS.iter().position(|&k| k == c).unwrap() as i64;
        let shift: i64 = &pos - &next_pos;
        if shift < 0 {
            steps -= shift;
        } else {
            steps += 6 - shift;
        };
        pos = next_pos;
    }
    Ok(steps)
}

fn part2(input: &str) -> io::Result<i64> {
    let unique: HashSet<char> = input.trim().chars().collect();
    let mut present_idxs: Vec<i64> = unique
        .iter()
        .map(|&c| {
            let idx = KEYS.iter().position(|&k| k == c).unwrap() as i64;
            if idx == 0 { 6 } else { idx }
        })
        .collect();

    present_idxs.sort();
    Ok(6 * input.trim().len() as i64 - (6 - present_idxs[0]))
}

fn main() {
    let input: String = aoc_utils::timed!("read input", read_input().unwrap());
    let p1: i64 = aoc_utils::timed!("part01", part1(&input).unwrap());
    let p2: i64 = aoc_utils::timed!("part02", part2(&input).unwrap());
    println!("Part01: {}", p1);
    println!("Part02: {}", p2);
}
