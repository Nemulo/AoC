//Import
use std::collections::HashMap;
use std::io::{self};

fn count_inputs() -> io::Result<HashMap<i32, i32>> {
    // read file line by line
    let inventory = std::fs::read_to_string("input.txt")?;

    let mut inventory_ids: HashMap<i32, i32> = HashMap::new();
    for line in inventory.lines() {
        let item_id: i32 = line.parse().unwrap();
        *inventory_ids.entry(item_id).or_insert(0) += 1;
    }
    Ok(inventory_ids)
}

fn part_1(mut input: HashMap<i32, i32>) -> i32 {
    let mut items = vec![];
    for i in 0..3 {
        items.push(*input.iter().max_by_key(|(_, counts)| *counts).unwrap().0);
        input.remove(&items[i]);
    }
    items.iter().product()
}

fn part_2(mut input: HashMap<i32, i32>) -> i32 {
    let mut items = vec![];
    for i in 0..3 {
        items.push(*input.iter().min_by_key(|(_, counts)| *counts).unwrap().0);
        input.remove(&items[i]);
    }
    items.iter().product()
}
fn main() {
    println!("Result: {}", part_2(count_inputs().unwrap()))
}
