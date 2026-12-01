// Day 10

use std::collections::HashMap;
use std::fs::File;
use std::io::prelude::*;

#[derive(Clone, Copy)]
enum Target {
    Bot(i32),
    Output(i32),
}

fn target(kind: &str, id: &str) -> Target {
    let id = id.parse().unwrap();
    match kind {
        "bot" => Target::Bot(id),
        _ => Target::Output(id),
    }
}

fn give(
    chip: i32,
    to: Target,
    bots: &mut HashMap<i32, Vec<i32>>,
    outputs: &mut HashMap<i32, i32>,
    ready: &mut Vec<i32>,
) {
    match to {
        Target::Output(id) => {
            outputs.insert(id, chip);
        }
        Target::Bot(id) => {
            let chips = bots.entry(id).or_default();
            chips.push(chip);
            if chips.len() == 2 {
                ready.push(id);
            }
        }
    }
}

fn main() {
    let mut f = File::open("input.txt").expect("File not found.");

    let mut contents = String::new();
    f.read_to_string(&mut contents)
        .expect("Something went wrong reading the file.");

    let mut bots: HashMap<i32, Vec<i32>> = HashMap::new();
    let mut outputs: HashMap<i32, i32> = HashMap::new();
    let mut rules: HashMap<i32, (Target, Target)> = HashMap::new();
    let mut ready: Vec<i32> = Vec::new();

    for line in contents.lines() {
        let words: Vec<&str> = line.split_whitespace().collect();
        if words[0] == "value" {
            let chip = words[1].parse().unwrap();
            let bot = words[5].parse().unwrap();
            give(chip, Target::Bot(bot), &mut bots, &mut outputs, &mut ready);
        } else {
            // bot N gives low to (bot|output) X and high to (bot|output) Y
            let bot = words[1].parse().unwrap();
            rules.insert(bot, (target(words[5], words[6]), target(words[10], words[11])));
        }
    }

    let mut part1 = None;
    while let Some(bot) = ready.pop() {
        let mut chips = bots.get_mut(&bot).unwrap().split_off(0);
        chips.sort();
        let (low, high) = rules[&bot];
        if chips == [17, 61] {
            part1 = Some(bot);
        }
        give(chips[0], low, &mut bots, &mut outputs, &mut ready);
        give(chips[1], high, &mut bots, &mut outputs, &mut ready);
    }

    println!("Part 1: {}", part1.expect("no bot compared 17 and 61"));
    println!("Part 2: {}", outputs[&0] * outputs[&1] * outputs[&2]);
}
