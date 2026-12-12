# Functional Requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| FR-01 | Load the configured CSV without changing it. | Raw file remains unchanged; missing path raises `FileNotFoundError`. |
| FR-02 | Validate the actual required source schema. | Missing fields raise an explicit `ValueError`. |
| FR-03 | Produce shape, types, missingness, uniqueness, descriptive statistics, and record samples. | `reports/eda_report.md` after pipeline execution. |
| FR-04 | Standardize column names and recognizable platform/Yes/No values. | Cleaned CSV uses snake_case and normalized known labels. |
| FR-05 | Validate identifiers, numeric fields, ratings, delays, and date parsing. | Audit fields and validation flags in output/report. |
| FR-06 | Remove only exact duplicate source rows; preserve other invalid rows. | Audit reports count removed; row-level invalid flags remain. |
| FR-07 | Export a cleaned CSV and generated charts. | Files under `dataset/` and `reports/charts/`. |
| FR-08 | Calculate documented overall and group KPIs. | `reports/kpi_summary.json` after execution. |
| FR-09 | Generate evidence-based insights and recommendations. | Markdown reports derived from KPI/group results. |
| FR-10 | Provide six dashboard views and global platform/category filtering. | Nav links and filter-aware cards/charts/table. |
| FR-11 | Use the actual cleaned dataset in the dashboard. | Dashboard fetches `../dataset/cleaned_dataset.csv`. |
| FR-12 | Provide calendar filtering only if date data is valid. | Date control shown only when parsed order dates exist. |
| FR-13 | Surface missing CSV/network/pipeline errors. | Dashboard status banner and source loading error message. |
