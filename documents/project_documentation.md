# Project Documentation

## Purpose
Create a reproducible local analytics workflow and interactive dashboard from the user-provided e-commerce delivery CSV.

## Pipeline
1. `backend.data_loading` reads the raw CSV.
2. `backend.data_exploration` profiles schema, shape, types, values, missingness, and duplicates.
3. `backend.data_cleaning` standardizes known fields and reports validation problems.
4. `backend.feature_engineering` adds delay, on-time, calendar, and IQR outlier flags.
5. `backend.kpi_calculation` calculates overall and grouped measures.
6. `backend.exploratory_analysis` generates report charts.
7. `backend.business_insights` writes measured findings and cautious recommendations.
8. The frontend fetches `dataset/cleaned_dataset.csv` and computes current filter-aware visualizations.

## Data handling
The raw dataset is retained unchanged at `dataset/raw_dataset.csv`. Exact duplicate source rows are removed by the cleaning function; invalid or incomplete records are otherwise retained and flagged. Outliers are annotated, not deleted. The timestamp source is preserved as text and only full calendar dates are parsed.

## Execution
From the project root, install `requirements.txt`, run `python -m backend.main`, then serve the project root over HTTP (for example `python -m http.server 8000`) and open `/frontend/`.

## Data provenance and limitations
The only input is the supplied CSV. No values are hardcoded into dashboard analytics. The provided timestamp-like values do not support calendar analysis. The source contains customer IDs, not verified unique individuals. Platform comparisons and co-occurrences are descriptive and not causal.

## Outputs
`dataset/cleaned_dataset.csv`, dynamic Markdown/JSON reports under `reports/`, and chart PNGs under `reports/charts/`.
