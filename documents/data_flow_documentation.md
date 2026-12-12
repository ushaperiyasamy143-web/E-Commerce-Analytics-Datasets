# Data Flow

```text
Dataset/Ecommerce_Delivery_Analytics_New.csv (uploaded source)
                 │ copy, unchanged
                 ▼
dataset/raw_dataset.csv
                 │ pandas read + source profiling
                 ▼
backend/data_exploration.py ──► reports/eda_report.md
                 │
                 ▼
backend/data_cleaning.py ──► validation audit + standardized columns
                 │
                 ▼
backend/feature_engineering.py ──► derived indicators (no row removal)
                 ├─────────────► dataset/cleaned_dataset.csv
                 ├─────────────► KPI calculations ──► reports/kpi_summary.json
                 ├─────────────► EDA charts ──► reports/charts/*.png
                 └─────────────► insights/recommendations ──► reports/*.md

dataset/cleaned_dataset.csv ── HTTP fetch ──► frontend filters/charts/tables
```

Only exact full-row duplicates are removed. Missing/invalid values are surfaced and excluded only from the specific metric requiring them. Outlier indicators do not alter the underlying measurement.
