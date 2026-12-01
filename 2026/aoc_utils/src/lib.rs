//! Small timing helpers for Advent of Code.
//!
//! Three ways to measure, pick whichever fits:
//!
//! 1. `Profiler` – put `start`/`stop` lines around code in `main`, print a summary at the end.
//! 2. `timed!`   – wrap a single expression, prints how long it took, returns its value.
//! 3. `bench`    – run a function N times and print min / median / mean / max.
//!
//! Tip: measure with `cargo run --release`; debug builds can be 10-50x slower.

use std::time::{Duration, Instant};

/// Collects named timings. Same name used multiple times = multiple samples for that name.
pub struct Profiler {
    open: Vec<(String, Instant)>,
    // Vec instead of HashMap so the report keeps the order you measured things in.
    samples: Vec<(String, Vec<Duration>)>,
}

impl Profiler {
    pub fn new() -> Self {
        Profiler { open: Vec::new(), samples: Vec::new() }
    }

    /// Start a timer called `name`.
    pub fn start(&mut self, name: &str) {
        self.open.push((name.to_string(), Instant::now()));
    }

    /// Stop the timer called `name`, record it and return how long it took.
    /// Panics if there is no running timer with that name.
    pub fn stop(&mut self, name: &str) -> Duration {
        let pos = self
            .open
            .iter()
            .rposition(|(n, _)| n == name)
            .unwrap_or_else(|| panic!("Profiler::stop(\"{name}\") without a matching start"));
        let (_, started) = self.open.remove(pos);
        let elapsed = started.elapsed();
        self.record(name, elapsed);
        elapsed
    }

    /// Time a closure and record it under `name`; returns the closure's result.
    /// `let answer = prof.time("part 1", || part_1(&data));`
    pub fn time<T>(&mut self, name: &str, f: impl FnOnce() -> T) -> T {
        let started = Instant::now();
        let result = f();
        self.record(name, started.elapsed());
        result
    }

    fn record(&mut self, name: &str, d: Duration) {
        match self.samples.iter_mut().find(|(n, _)| n == name) {
            Some((_, list)) => list.push(d),
            None => self.samples.push((name.to_string(), vec![d])),
        }
    }

    /// Print a table of everything measured so far.
    pub fn report(&self) {
        if !self.open.is_empty() {
            let names: Vec<&str> = self.open.iter().map(|(n, _)| n.as_str()).collect();
            eprintln!("[profiler] warning: never stopped: {names:?}");
        }
        let width = self.samples.iter().map(|(n, _)| n.len()).max().unwrap_or(4).max(4);
        eprintln!(
            "{:<width$}  {:>5}  {:>12}  {:>12}  {:>12}  {:>12}",
            "name", "runs", "total", "min", "mean", "max"
        );
        for (name, list) in &self.samples {
            let s = Stats::from(list);
            eprintln!(
                "{:<width$}  {:>5}  {:>12}  {:>12}  {:>12}  {:>12}",
                name,
                s.runs,
                fmt(s.total),
                fmt(s.min),
                fmt(s.mean),
                fmt(s.max)
            );
        }
    }
}

impl Default for Profiler {
    fn default() -> Self {
        Self::new()
    }
}

/// Run `f` `runs` times, print statistics, return the result of the last run.
/// `let answer = aoc_utils::bench("part 1", 100, || part_1(&data));`
pub fn bench<T>(name: &str, runs: usize, mut f: impl FnMut() -> T) -> T {
    assert!(runs > 0, "bench needs at least 1 run");
    let mut times = Vec::with_capacity(runs);
    let mut result = None;
    for _ in 0..runs {
        let started = Instant::now();
        // black_box stops the compiler from optimising the call away in --release
        let r = std::hint::black_box(f());
        times.push(started.elapsed());
        result = Some(r);
    }
    let s = Stats::from(&times);
    eprintln!(
        "[bench] {name}: {runs} runs | min {} | median {} | mean {} | max {}",
        fmt(s.min),
        fmt(s.median),
        fmt(s.mean),
        fmt(s.max)
    );
    result.unwrap()
}

/// Time one expression and print it; evaluates to the expression's value.
/// `let answer = timed!("part 1", part_1(&data));`
#[macro_export]
macro_rules! timed {
    ($name:expr, $e:expr) => {{
        let __started = ::std::time::Instant::now();
        let __result = $e;
        eprintln!("[timed] {}: {:?}", $name, __started.elapsed());
        __result
    }};
}

struct Stats {
    runs: usize,
    total: Duration,
    min: Duration,
    max: Duration,
    mean: Duration,
    median: Duration,
}

impl Stats {
    fn from(list: &[Duration]) -> Self {
        let mut sorted = list.to_vec();
        sorted.sort();
        let total: Duration = sorted.iter().sum();
        Stats {
            runs: sorted.len(),
            total,
            min: sorted[0],
            max: sorted[sorted.len() - 1],
            mean: total / sorted.len() as u32,
            median: sorted[sorted.len() / 2],
        }
    }
}

/// Duration's {:?} already picks a nice unit (ns/µs/ms/s); just limit decimals.
fn fmt(d: Duration) -> String {
    format!("{d:.2?}")
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn profiler_records_and_reports() {
        let mut p = Profiler::new();
        p.start("a");
        p.stop("a");
        p.start("a");
        p.stop("a");
        let x = p.time("b", || 2 + 2);
        assert_eq!(x, 4);
        assert_eq!(p.samples.len(), 2);
        assert_eq!(p.samples[0].1.len(), 2);
        p.report();
    }

    #[test]
    fn bench_and_timed_return_values() {
        assert_eq!(bench("sum", 5, || (1..=10).sum::<i32>()), 55);
        assert_eq!(timed!("mul", 6 * 7), 42);
    }

    #[test]
    #[should_panic]
    fn stop_without_start_panics() {
        Profiler::new().stop("nope");
    }
}
