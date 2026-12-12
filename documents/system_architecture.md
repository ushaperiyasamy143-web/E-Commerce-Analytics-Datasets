# System Architecture

## Components
- **Source layer:** uploaded CSV copied into `dataset/raw_dataset.csv`.
- **Analytics layer:** Python 3, pandas, NumPy, Matplotlib, and Seaborn scripts under `backend/`.
- **Output layer:** cleaned CSV, Markdown/JSON reports, and static PNG charts.
- **Presentation layer:** HTML/CSS/JavaScript dashboard; Chart.js for interactive charts.
- **Transport:** local static HTTP server serves the project root and the processed CSV.

## Design choices
- Each backend concern has a focused module; `backend.main` coordinates the full run.
- Raw input is immutable; transformation is explicit and repeatable.
- No invalid records are silently discarded other than exact duplicate source rows.
- Dashboard metrics are computed from the processed records and update together under global filters.
- A valid full calendar date is required before date filtering is exposed.

## Operational boundary
This is a local analytics deliverable, not an authenticated or hosted production service. External CDN references are used for Chart.js and web fonts; dataset loading remains a same-origin local fetch.
