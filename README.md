# Food Rescue Logistics & Fair Allocation

A reproducible data engineering and optimization portfolio demonstration focused on distributing donated food equitably across food pantries.

> **Provenance:** This is a reconstructed demonstration based on the resume project description. It uses synthetic data and does not reproduce the original capstone's reported 13.9 million record benchmark, 103-second runtime, or 69.7% minimum fill rate. No partner or real beneficiary data is included.

## Business problem
Food donations are variable, perishability limits usable supply, and scarce inventory must be distributed fairly. This demonstration combines demand forecasting with a linear-programming allocator that maximizes the minimum pantry fill rate.

## Architecture
```mermaid
flowchart LR
 A[Synthetic donations and demand] --> B[Validation and quarantine]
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
- Deterministic synthetic weekly demand and donation records.
- Validation, duplicate handling, quarantine and quality gate.
- Gradient boosting trained on earlier weeks and evaluated on held-out later weeks.
- Linear programming maximizing the worst-served pantry's fraction of forecast demand, followed by maximizing total allocated volume at the optimal fairness level.
- Greedy allocation baseline for comparison; explicit supply and demand constraints.
- Repeatable output files, automated tests and an optional Airflow DAG.

## Outputs
The pipeline writes forecasts, allocations, validation results, metrics and PNG charts to data/ and assets/. The dashboard visualizes forecast errors and compares pantry fill rates. All generated results are synthetic.

## Limitations
The allocation demonstration uses a single pooled food category and does not model actual transport routes, expiration dates, pantry capacities or nutritional requirements. It is not a deployed production system. The original source code and benchmarks have not been verified.
