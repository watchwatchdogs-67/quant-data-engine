# Fast Finance: CSV Parser Accelerator 🚀

A high-performance financial data processor built with Rust and `PyO3` for Python integration.

## Use Case
Algorithmic trading platforms and fintech startups process millions of historical trades to calculate metrics like VWAP (Volume Weighted Average Price). Python's standard `csv` module is slow and memory-intensive for large datasets.

## Solution
This module reads and parses CSVs directly in Rust using the `csv` and `serde` crates, exposing a fast API to Python.

## Benchmark: VWAP Calculation (5 Million Trades, ~250MB)
- **Standard Python (`csv` module):** 3.31 seconds
- **Rust PyO3 Module:** 0.62 seconds
- **Result:** ~5.3x Speedup (80% cost reduction on data pipelines) 🔥
