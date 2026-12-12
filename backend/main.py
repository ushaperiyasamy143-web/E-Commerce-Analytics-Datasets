"""Run the end-to-end exploration, cleaning, KPI, and reporting pipeline."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

from .business_insights import build_business_insights, write_insights_report
from .data_cleaning import clean_dataset
from .data_exploration import explore_dataset, write_exploration_report
from .data_loading import DEFAULT_DATASET_PATH, PROJECT_ROOT, load_dataset
from .exploratory_analysis import generate_eda_charts
from .feature_engineering import add_analytics_features
from .kpi_calculation import calculate_kpis


def _json_default(value: object) -> object:
    """Convert common NumPy and pandas values into JSON-compatible values."""
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, (pd.Timestamp,)):
        return value.isoformat()
    if pd.isna(value):
        return None
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")


def _write_json(path: Path, payload: object) -> None:
    """Serialize nested KPI results as readable UTF-8 JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, default=_json_default),
        encoding="utf-8",
    )


def run_pipeline(input_path: str | Path = DEFAULT_DATASET_PATH) -> dict[str, object]:
    """Execute the full project pipeline and return key output locations."""
    reports = PROJECT_ROOT / "reports"
    charts = reports / "charts"
    dataset_directory = PROJECT_ROOT / "dataset"
    raw = load_dataset(input_path)
    profile = explore_dataset(raw)
    clean, audit = clean_dataset(raw)
    clean = add_analytics_features(clean)
    cleaned_path = dataset_directory / "cleaned_dataset.csv"
    clean.to_csv(cleaned_path, index=False, na_rep="")

    kpis = calculate_kpis(clean)
    insights = build_business_insights(kpis)
    chart_paths = generate_eda_charts(clean, charts)
    write_exploration_report(profile, reports / "eda_report.md")
    write_insights_report(kpis, insights, reports / "business_insights_report.md")
    (reports / "data_analysis_report.md").write_text(
        "# Data Analysis Report\n\n"
        "Generated directly from the supplied source dataset. See `eda_report.md` for "
        "the schema profile, descriptive statistics, unique values, and record samples; "
        "`business_insights_report.md` contains measured KPIs and descriptive findings.\n\n"
        f"- Source rows: {profile['shape'][0]:,}\n"
        f"- Cleaned rows: {len(clean):,}\n"
        f"- Exact duplicate rows removed: {audit['exact_duplicate_rows_removed']:,}\n"
        f"- Rows with a parsed full date: {int(clean['order_datetime'].notna().sum()):,}\n"
        f"- Duplicate order IDs in cleaned data: {audit['duplicate_order_ids']:,}\n"
        f"- Missing values before cleaning: {sum(audit['missing_values_before'].values()):,}\n"
        f"- Invalid numeric values coerced to missing: "
        f"{sum(audit['invalid_numeric_values'].values()):,}\n"
        f"- Invalid IDs/order values/delivery times/ratings: "
        f"{audit['invalid_order_ids']:,}/{audit['invalid_order_values']:,}/"
        f"{audit['negative_delivery_times']:,}/{audit['invalid_service_ratings']:,}\n"
        f"- Outlier value flags: {int(clean['order_value_outlier'].sum()):,}; "
        f"delivery-time outlier flags: {int(clean['delivery_time_outlier'].sum()):,}\n"
        "- Outliers and other invalid rows are flagged, not deleted.\n",
        encoding="utf-8",
    )
    (reports / "visualization_report.md").write_text(
        "# Visualization Report\n\n"
        "Charts are regenerated from the cleaned dataset each time the pipeline runs.\n\n"
        + "\n".join(f"- `charts/{path.name}`" for path in chart_paths)
        + "\n",
        encoding="utf-8",
    )
    recommendations = [
        "# Business Recommendations",
        "",
        "Recommendations below are operational next steps based on the observed dataset; "
        "they are not causal conclusions.",
        "",
    ]
    recommendations.extend(f"- {insight}" for insight in insights[:-1])
    recommendations.extend([
        "- Prioritize investigation of delayed orders with low ratings or refund requests.",
        "- Instrument complete order timestamps before enabling time-based trend comparisons.",
        "- Review category and platform sample sizes before setting service targets.",
        "",
    ])
    (reports / "business_recommendations.md").write_text(
        "\n".join(recommendations), encoding="utf-8"
    )
    _write_json(reports / "kpi_summary.json", {"kpis": kpis, "cleaning_audit": audit})
    return {
        "cleaned_dataset": str(cleaned_path),
        "reports_directory": str(reports),
        "chart_paths": [str(path) for path in chart_paths],
        "kpis": kpis,
        "cleaning_audit": audit,
    }


if __name__ == "__main__":
    outputs = run_pipeline()
    print(f"Cleaned dataset: {outputs['cleaned_dataset']}")
    print(f"Reports: {outputs['reports_directory']}")
