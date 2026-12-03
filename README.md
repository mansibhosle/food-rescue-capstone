# Food Rescue Logistics & Fair Allocation

A reproducible data engineering and optimization portfolio demonstration focused on distributing donated food equitably across food pantries.

> **Provenance:** This is a reconstructed demonstration based on the resume project description. It uses synthetic data and does not reproduce the original capstone's reported 13.9 million record benchmark, 103-second runtime, or 69.7% minimum fill rate. No partner or real beneficiary data is included.

## Business problem
Food donations are variable, perishability limits usable supply, and scarce inventory must be distributed fairly. This demonstration combines demand forecasting with a linear-programming allocator that maximizes the minimum pantry fill rate.

## Architecture
```mermaid
flowchart LR
 A[Synthetic demand + simulated pooled supply] --> B[Validation and quarantine]
 B --> C[Curated weekly data]
 C --> D[Gradient boosting forecast]
 D --> E[Fair allocation LP]
 B --> E
 E --> F[Metrics and dashboard]
```

## Quickstart
```bash
python -m pip install -r requirements.txt
python run.py
python -m unittest test_demo
streamlit run app.py
```

## Engineering design
- Deterministic synthetic weekly demand records and simulated pooled supply.
- Validation, duplicate handling, quarantine and quality gate.
- Gradient boosting trained on earlier weeks and evaluated on held-out later weeks.
- Linear programming maximizing the worst-served pantry's fraction of forecast demand, followed by maximizing total allocated volume at the optimal fairness level.
- Greedy allocation baseline for comparison; explicit supply and demand constraints.
- Repeatable output files, automated tests and an optional Airflow DAG.

## Outputs
The pipeline writes forecasts, allocations, validation results, metrics and PNG charts to data/ and assets/. The dashboard visualizes forecast errors and compares pantry fill rates. All generated results are synthetic.

## Limitations
The allocation demonstration uses a single pooled food category and does not model actual transport routes, expiration dates, pantry capacities or nutritional requirements. It is not a deployed production system. The original source code and benchmarks have not been verified.


## Verification and dashboard
[![CI](https://github.com/mansibhosle/food-rescue-capstone/actions/workflows/demo.yml/badge.svg)](https://github.com/mansibhosle/food-rescue-capstone/actions/workflows/demo.yml)

The Streamlit app initializes synthetic outputs on first launch. For a clean local run, use `python run.py` and `python -m unittest test_demo`. Generated outputs are demonstration results, not original project evidence.

## Original academic project results (resume-reported)

Source: Mansi Bhosle's AI/Data Engineer resume, provided by the project owner. These are historical claims from the original academic work, not measurements produced by the current GitHub demo. They have not been independently reproduced or verified.

| Metric | Original resume-reported result |
|---|---:|
| Records processed | 13.9 million |
| ETL runtime | 103 seconds |
| Worst-served pantry fill rate, baseline | 0% |
| Worst-served pantry fill rate, optimized | 69.7% |
| Automated tests | 10 |

The original project used synthetic data, an idempotent ETL pipeline, validation, quarantine, quality gates, Airflow, gradient-boosting forecasts, fairness-aware linear programming and Streamlit. Original benchmark inputs, hardware, timing logs and test outputs have not been supplied for verification.

### Metric calculation guide

| Metric | Calculation or interpretation |
|---|---|
| Approximate throughput | 13,900,000 / 103 ≈ 134,951 records/second, derived from rounded reported values |
| Pantry fill rate | Allocated quantity / demand quantity × 100, for positive demand |
| Worst-served pantry fill rate | Minimum pantry fill rate across the defined eligible pantry population |
| Equity improvement | 69.7 − 0 = 69.7 percentage points |
| Relative improvement from zero | Undefined; do not describe this as a 69.7% relative increase |

The original timing boundary, row-count convention and demand denominator require confirmation from original benchmark logs. The current demo optimizes against forecast demand, not measured real-world fulfillment. Run python run.py and python -m unittest test_demo to produce and validate new synthetic outputs; inspect data/metrics.json, data/allocation.csv and assets/. The demo contains six tests, not the ten reported for the original project.

**Evidence needed:** original input manifest, row counts at each ETL stage, elapsed time and hardware, baseline and optimized allocations, demand denominators and original test report.
