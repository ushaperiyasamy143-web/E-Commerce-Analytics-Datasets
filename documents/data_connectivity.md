# Data Connectivity

## Source
- Local UTF-8/standard CSV at `dataset/raw_dataset.csv`.
- Loaded by `pandas.read_csv`; the original is never written by the pipeline.
- The source schema is validated against the observed 11 required fields; missing columns raise an error rather than being guessed.

## Processing output
- `dataset/cleaned_dataset.csv` is the dashboard source.
- The dashboard requests `../dataset/cleaned_dataset.csv` using `fetch`.
- Serve the project root over HTTP. Opening the HTML directly as `file://` is not supported because browsers commonly block local fetch requests.

## Refresh
Replace the raw input only when the user explicitly intends to update the dataset, then rerun `python -m backend.main`. This regenerates the cleaned CSV, reports, and visualizations.

## Error behavior
Missing source files and missing required columns raise explicit Python exceptions. Frontend HTTP and parsing failures appear in the visible dashboard status banner.

## Privacy
No remote API or database is used. Chart.js and font files are loaded from public CDNs in the static page; the order data itself is requested locally and is not sent by application code to those hosts.
