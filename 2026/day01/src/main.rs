//Import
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
    let input = sort_inputs(&count_inputs().unwrap());
    let part01: i64 = input[..3].iter().map(|(k, _)| *k).product();
    let part02: i64 = input[input.len() - 3..].iter().map(|(k, _)| *k).product();
    println!("Part 1: {}", part01);
    println!("Part 2: {}", part02)
}
