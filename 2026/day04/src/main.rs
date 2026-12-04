use std::io;

// each line of text represets a single barcode, items: r,o,y,g,b,v
// none of them are in good conditions, missing colors are "?"
// the printer prints repeated patterns until desired length is acheived
// Examples:
// rgbrgbrgbr -> rgb
// ?rv -> ? is a wildcard: vr -> vrv
// o??v???y -> ovyvo
// ??bg?v??
// ??b?????
// ???
// one sign in solution for each is called instruction ->
// 1. 3 instructions,
// 2. 2instructions,
// 3.5 instructions
// 4. 4
// 5. 1
// 6. 1
// Total: 16
// Part 1 : count minimum instructions
// Intended solution:
// ? -> wildcard
// 1. structure, starts with first item as initial solution
// check if by repeating the solution over and over sits with result
// if yes return length of solution
// if not, take, subsequent item (specific color or wildcard)
// when asserting against the original string, if from original string there is a wildcard, it can be matched to anything
// if in original string there is a color it can be only matched with that color
// or a wildcard, if that wildcard does not have a candidate yet. Wildcard gets assigned candidate for the first time
// it is matched against real color
// Example:
// o _ _ v _ _ _ y ->
// 1. o o o o!=v -> since o doesnt match v, repeater adds next item - wildcard, thus o _
// 2. o _ o _/v o _ v o _/y! -> the wildcard was first assigned v but then was matched against y, no match, next item: another wildcard
// 3. o _ _ o!=v -> since o doesnt match v repeater adds next item: v
// 4. o _ _ v o _ _ v!=y -> since v doesnt match y repeater adds next item, another wildcard
// 5. o _ _ v _ o _ _ _/y -> wildcard is unassigned and can take y, whole string is matched, length of repeater is 5
//
// another example
// _ _ b g _ v _ _
// 1. _ _ _/b _/g! -> _ _
// 2. _ _ _/b _/g _/b _/g != v -> _ _ b
// _ _ b _/g _ b!=v -> _ _ b g
// _ _ b g _ _/v ... solved 4
fn read_input() -> io::Result<String> {
    std::fs::read_to_string("input.txt")
}

/// Marks a repeater item that has not met a real color yet (colors are never byte 0).
const UNASSIGNED: u8 = 0;

fn min_instructions_buf(bytes: &[u8], repeater: &mut Vec<u8>) -> usize {
    for len in 1..=bytes.len() {
        repeater.clear();
        repeater.resize(len, UNASSIGNED);

        // walk the barcode; `item` is i % len, counted up instead of divided
        let mut item = 0;
        let mut fits = true;
        for &b in bytes {
            if b != b'?' {
                let c = repeater[item];
                if c == UNASSIGNED {
                    repeater[item] = b; // first real color this item meets
                } else if c != b {
                    fits = false; // mismatch -> try a longer repeater
                    break;
                }
            }
            item += 1;
            if item == len {
                item = 0;
            }
        }

        if fits {
            return len;
        }
    }
    // only reached for an empty line
    bytes.len()
}

/// Convenience wrapper for a single barcode (used by the tests).
#[cfg(test)]
fn min_instructions(barcode: &str) -> usize {
    min_instructions_buf(barcode.as_bytes(), &mut Vec::new())
}

fn part01(input: &str) -> usize {
    let mut repeater = Vec::new();
    input
        .lines()
        .map(|line| min_instructions_buf(line.as_bytes(), &mut repeater))
        .sum()
}

fn part02(input: &str) -> usize {
    // all barcodes glued into one long barcode, without the line breaks
    let barcode: Vec<u8> = input
        .bytes()
        .filter(|&b| b != b'\n' && b != b'\r')
        .collect();
    min_instructions_buf(&barcode, &mut Vec::new())
}

fn main() {
    let input = aoc_utils::timed!("read input", read_input().unwrap());
    let p1 = aoc_utils::timed!("part01", part01(&input));
    let p2 = aoc_utils::timed!("part02", part02(&input));
    println!("Part01: {}", p1);
    println!("Part02: {}", p2);
}

#[cfg(test)]
mod tests {
    use super::*;

    const EXAMPLE: &str = "rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????\n???";

    #[test]
    fn min_instructions_per_line() {
        let got: Vec<usize> = EXAMPLE.lines().map(min_instructions).collect();
        assert_eq!(got, [3, 2, 5, 4, 1, 1]);
    }

    #[test]
    fn part01_example_total() {
        assert_eq!(part01(EXAMPLE), 16);
    }

    const EXAMPLE_P2: &str =
        "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r";

    #[test]
    fn part02_example() {
        assert_eq!(min_instructions(EXAMPLE_P2), 16);
        assert_eq!(part02(EXAMPLE_P2), 16);
    }
}
