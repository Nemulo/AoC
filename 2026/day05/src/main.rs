use std::collections::HashSet;
use std::io;

#[derive(Debug, Clone, Copy, PartialEq)]
enum Op {
    Append(u64),       // [A]
    Mul(u64),          // [*A]
    Div(u64),          // [/A]
    Replace(u64, u64), // [A->B]
    Oct,               // [oct]
    Backspace,         // [bksp]
}

impl Op {
    /// Parse the text between the brackets, e.g. "*9", "1 -> 5", "oct".
    fn parse(text: &str) -> Op {
        let t = text.trim();
        if t == "oct" {
            Op::Oct
        } else if t == "bksp" {
            Op::Backspace
        } else if let Some((a, b)) = t.split_once("->") {
            Op::Replace(a.trim().parse().unwrap(), b.trim().parse().unwrap())
        } else if let Some(a) = t.strip_prefix('*') {
            Op::Mul(a.trim().parse().unwrap())
        } else if let Some(a) = t.strip_prefix('/') {
            Op::Div(a.trim().parse().unwrap())
        } else {
            Op::Append(t.parse().unwrap_or_else(|_| panic!("unknown button [{t}]")))
        }
    }

    /// Press this button while `value` is displayed; returns the new display value.
    fn apply(self, value: u64) -> u64 {
        match self {
            Op::Append(a) => value * 10u64.pow(digits(a)) + a,
            Op::Mul(a) => value * a,
            Op::Div(a) => value / a, // integer division already rounds down
            // single digits (all the input has): digit by digit, no strings
            Op::Replace(what, with) if what < 10 && with < 10 => replace_digit(value, what, with),
            // multi-digit replacements: fall back to the text version
            Op::Replace(what, with) => replace_text(value, what, with),
            Op::Oct => to_octal_digits(value),
            Op::Backspace => value / 10,
        }
    }
}

fn replace_digit(value: u64, what: u64, with: u64) -> u64 {
    let mut n = value;
    let mut result = 0;
    let mut place = 1;
    loop {
        let d = n % 10;
        result += if d == what { with } else { d } * place;
        place *= 10;
        n /= 10;
        if n == 0 {
            break; // runs at least once, so 0 itself is handled as the digit "0"
        }
    }
    result
}

/// [A->B] via text: int(str(value).replace(str(A), str(B))).
fn replace_text(value: u64, what: u64, with: u64) -> u64 {
    value
        .to_string()
        .replace(&what.to_string(), &with.to_string())
        .parse()
        .unwrap()
}

fn to_octal_digits(value: u64) -> u64 {
    let mut n = value;
    let mut result = 0;
    let mut place = 1;
    while n > 0 {
        result += (n % 8) * place;
        place *= 10;
        n /= 8;
    }
    result
}

/// Number of decimal digits (0 counts as 1 digit).
fn digits(n: u64) -> u32 {
    n.checked_ilog10().unwrap_or(0) + 1
}

fn read_input() -> io::Result<String> {
    std::fs::read_to_string("input.txt")
}

/// All buttons: every "[...]" in the input.
fn parse_buttons(input: &str) -> Vec<Op> {
    input
        .split('[')
        .filter_map(|part| part.split_once(']'))
        .map(|(inside, _)| Op::parse(inside))
        .collect()
}

/// Every distinct value reachable with at most 3 presses (0 = nothing pressed).
fn reachable(buttons: &[Op]) -> HashSet<u64> {
    let mut seen = HashSet::from([0]);
    for &first in buttons {
        let res = first.apply(0);
        if res == 0 {
            continue;
        }
        seen.insert(res);
        for &second in buttons {
            let res2 = second.apply(res);
            if res2 == res {
                continue;
            }
            seen.insert(res2);
            for &third in buttons {
                let res3 = third.apply(res2);
                seen.insert(res3);
            }
        }
    }
    seen
}

/// Largest value with at most 4 digits.
const MAX_4_DIGITS: u64 = 9999;

/// `seen[v]` is true if value `v` can be reached. Every value is at most 9999,
/// so a plain array works as the set: no hashing, one read per check.
fn reachable_4_digits(buttons: &[Op]) -> Vec<bool> {
    let mut seen = vec![false; MAX_4_DIGITS as usize + 1];
    seen[0] = true;
    let mut to_visit = Vec::with_capacity(seen.len());
    to_visit.push(0);
    while let Some(current) = to_visit.pop() {
        for op in buttons {
            let res = op.apply(current);
            if res == current || res > MAX_4_DIGITS {
                continue;
            }
            // if we havent seen this value yet, we should revisit it in next iteration
            // otherwise we could end up in infinite loop
            let slot = &mut seen[res as usize];
            if !*slot {
                *slot = true;
                to_visit.push(res);
            }
        }
    }
    seen
}

fn part01(input: &str) -> u64 {
    reachable(&parse_buttons(input)).iter().sum()
}

fn part02(input: &str) -> u64 {
    reachable_4_digits(&parse_buttons(input))
        .iter()
        .enumerate()
        .filter(|&(_, &reached)| reached)
        .map(|(value, _)| value as u64)
        .sum()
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

    const EXAMPLE: &str = "[9] [*9] [/2] [1->9] [oct] [bksp]";

    #[test]
    fn parses_buttons() {
        assert_eq!(
            parse_buttons(EXAMPLE),
            [
                Op::Append(9),
                Op::Mul(9),
                Op::Div(2),
                Op::Replace(1, 9),
                Op::Oct,
                Op::Backspace
            ]
        );
    }

    #[test]
    fn single_operations() {
        assert_eq!(Op::Append(5).apply(9), 95);
        assert_eq!(Op::Replace(2, 3).apply(Op::Replace(1, 5).apply(1218)), 5358);
        assert_eq!(Op::Oct.apply(123), 173);
        assert_eq!(Op::Oct.apply(173), 255);
        assert_eq!(Op::Backspace.apply(7), 0);
    }

    /// The arithmetic oct/replace must give exactly what the text versions gave.
    #[test]
    fn arithmetic_matches_text_versions() {
        for v in 0..100_000u64 {
            assert_eq!(
                to_octal_digits(v),
                format!("{v:o}").parse::<u64>().unwrap(),
                "oct {v}"
            );
            for what in 0..10 {
                for with in 0..10 {
                    assert_eq!(replace_digit(v, what, with), replace_text(v, what, with));
                }
            }
        }
    }

    #[test]
    fn part02_example() {
        assert_eq!(part02(EXAMPLE), 35332647);
    }

    #[test]
    fn example_reachable_values() {
        let mut got: Vec<u64> = reachable(&parse_buttons(EXAMPLE)).into_iter().collect();
        got.sort();
        assert_eq!(
            got,
            [
                0, 1, 2, 4, 5, 8, 9, 11, 13, 36, 40, 49, 81, 89, 99, 119, 121, 143, 729, 819, 891,
                999
            ]
        );
    }
}
