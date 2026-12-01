//Import
use aoc_utils::Profiler;
use std::collections::HashMap;
use std::io::{self};

fn count_inputs() -> io::Result<HashMap<i64, i64>> {
    let inventory = std::fs::read_to_string("input.txt")?;

    let mut inventory_ids: HashMap<i64, i64> = HashMap::new();
    for line in inventory.lines() {
        let item_id: i64 = line.parse().unwrap();
        *inventory_ids.entry(item_id).or_insert(0) += 1;
    }
    Ok(inventory_ids)
}

fn sort_inputs(input: &HashMap<i64, i64>) -> Vec<(i64, i64)> {
    let mut sorted_data: Vec<_> = input.iter().map(|(k, v)| (*k, *v)).collect::<Vec<_>>();
    sorted_data.sort_by_key(|(_, count)| *count);
    sorted_data.reverse();
    sorted_data
}

fn main() {
    let mut prof = Profiler::new();
    prof.start("start");
    prof.start("load");
    let input = count_inputs();
    prof.stop("load");
    prof.start("process");
    let sorted_input = sort_inputs(&input.unwrap());
    prof.stop("process");
    prof.start("part01");
    let part01: i64 = sorted_input[..3].iter().map(|(k, _)| *k).product();
    prof.stop("part01");
    prof.start("part02");
    let part02: i64 = sorted_input[sorted_input.len() - 3..]
        .iter()
        .map(|(k, _)| *k)
        .product();
    prof.stop("part02");
    prof.stop("start");
    println!("Part 1: {}", part01);
    println!("Part 2: {}", part02);
    prof.report();
}
