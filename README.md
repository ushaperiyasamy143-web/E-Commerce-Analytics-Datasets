<<<<<<< HEAD
# E-Commerce Delivery Analytics

End-to-end, dataset-driven delivery analytics project using Python, pandas, HTML, CSS, JavaScript, and Chart.js.

## Source data

The uploaded source is `Dataset/Ecommerce_Delivery_Analytics_New.csv`. It is copied unchanged to `dataset/raw_dataset.csv` for this project layout. The observed file has 100,000 records and these 11 columns:

`Order ID`, `Customer ID`, `Platform`, `Order Date & Time`, `Delivery Time (Minutes)`, `Product Category`, `Order Value (INR)`, `Customer Feedback`, `Service Rating`, `Delivery Delay`, `Refund Requested`.

The source timestamp values are fragments (for example, `19:29.5`) with 60 distinct values and no calendar date. They are preserved but not interpreted as full timestamps; date filtering and calendar trends are unavailable unless the source is corrected.

## Run the analysis

From this project root:

```powershell
python -m pip install -r requirements.txt
python -m backend.main
```

The pipeline writes `dataset/cleaned_dataset.csv`, Markdown/JSON reports under `reports/`, and chart PNGs under `reports/charts/`. It removes exact duplicate rows only; it retains records with invalid values, flags them, and does not remove outliers.

## Run the dashboard

From this project root, after running the pipeline:

```powershell
python -m http.server 8000
```

Open `http://localhost:8000/frontend/`. Serve the root over HTTP because browsers may block CSV `fetch` from a `file://` page. The dashboard reads the generated cleaned CSV and applies platform/category filters to KPIs, charts, and the order table. Date filtering appears only when parsed calendar dates exist. Chart.js and fonts are loaded from public CDNs.

## Project map

- `business/`: BRD, business problems, question catalogue, scope, KPI definitions.
- `backend/`: loading, exploration, cleaning, transformations, feature engineering, EDA, KPIs, insights, pipeline entry point.
- `frontend/`: six dashboard sections, shared responsive styles, CSV loader, filters, charts.
- `documents/`: architecture, functional and function-level documentation, data flow/connectivity, dictionary.
- `dataset/`: unchanged project copy of the input and generated cleaned output.
- `reports/`: generated exploration, analysis, visualization, KPI, insights, recommendations, and charts.

See [business requirements](business/business_requirements.md), [functional requirements](documents/functional_requirements.md), and [KPI definitions](business/kpi_definitions.md).
=======
# E-Commerce-Analytics-Datasets
E-Commerce Analysis is a data analytics project used to analyze online shopping data. It helps understand customer behavior, product sales, revenue, orders, and business performance.
>>>>>>> 215fe948c28433a2120104020d3607b563573535
