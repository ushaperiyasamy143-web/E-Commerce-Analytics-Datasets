"""Dataset profiling and exploration report generation."""

from pathlib import Path

import pandas as pd


def explore_dataset(data: pd.DataFrame) -> dict[str, object]:
    """Build a reproducible profile of the loaded source data."""
    date_column = next(
        (column for column in data.columns if "date" in column.casefold()
         or "time" in column.casefold()),
        None,
    )
    profile = {
        "shape": [int(data.shape[0]), int(data.shape[1])],
        "columns": list(data.columns),
        "dtypes": {key: str(value) for key, value in data.dtypes.items()},
        "missing_values": {key: int(value) for key, value in data.isna().sum().items()},
        "exact_duplicate_rows": int(data.duplicated().sum()),
        "unique_counts": {key: int(value) for key, value in data.nunique(dropna=False).items()},
        "unique_values": {
            key: data[key].dropna().astype(str).drop_duplicates().tolist()
            for key in data.columns if data[key].nunique(dropna=True) <= 50
        },
        "categorical_columns": data.select_dtypes(include=["object", "category"]).columns.tolist(),
        "numerical_columns": data.select_dtypes(include="number").columns.tolist(),
        "datetime_column": date_column,
        "datetime_unique_values": (
            int(data[date_column].nunique(dropna=False)) if date_column else None
        ),
        "descriptive_statistics": data.describe(include="all").fillna("").to_dict(),
        "first_five": data.head().fillna("").to_dict(orient="records"),
        "last_five": data.tail().fillna("").to_dict(orient="records"),
    }
    return profile


def _markdown_table(frame: pd.DataFrame) -> str:
    """Render a small DataFrame as a Markdown table without optional dependencies."""
    if frame.empty:
        return "_No rows._"
    headers = [str(column) for column in frame.columns]
    lines = ["| " + " | ".join(headers) + " |",
             "| " + " | ".join("---" for _ in headers) + " |"]
    for row in frame.astype(str).itertuples(index=False, name=None):
        lines.append("| " + " | ".join(value.replace("|", "\\|") for value in row) + " |")
    return "\n".join(lines)


def write_exploration_report(
    profile: dict[str, object], output_path: str | Path
) -> None:
    """Write observed dataset structure and quality results to Markdown."""
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    columns = pd.DataFrame({
        "Column": profile["columns"],
        "Data type": [profile["dtypes"][name] for name in profile["columns"]],
        "Missing": [profile["missing_values"][name] for name in profile["columns"]],
        "Unique": [profile["unique_counts"][name] for name in profile["columns"]],
    })
    first = pd.DataFrame(profile["first_five"])
    last = pd.DataFrame(profile["last_five"])
    statistics = pd.DataFrame(profile["descriptive_statistics"]).T
    unique_values = profile["unique_values"]
    text = [
        "# Dataset Exploration Report",
        "",
        f"- **Shape:** {profile['shape'][0]:,} rows × {profile['shape'][1]} columns",
        f"- **Exact duplicate rows:** {profile['exact_duplicate_rows']:,}",
        f"- **Date/time-like source column:** {profile['datetime_column'] or 'None detected'}",
        f"- **Distinct values in date/time-like column:** "
        f"{profile['datetime_unique_values'] if profile['datetime_unique_values'] is not None else 'N/A'}",
        "",
        "## Column profile",
        _markdown_table(columns),
        "",
        "## First five records",
        _markdown_table(first),
        "",
        "## Last five records",
        _markdown_table(last),
        "",
        "## Data type groups",
        f"- Categorical/object: {', '.join(profile['categorical_columns']) or 'None'}",
        f"- Numerical: {', '.join(profile['numerical_columns']) or 'None'}",
        "",
        "## Descriptive statistics",
        _markdown_table(statistics.reset_index(names="Column")),
        "",
        "## Unique values (fields with at most 50 distinct non-null values)",
        *[
            f"- **{column}:** " + ", ".join(f"`{value}`" for value in values)
            for column, values in unique_values.items()
        ],
        "",
        "## Data quality notes",
        "Date and time parsing is evaluated by the cleaning pipeline. Source values are retained "
        "in the cleaned output; values without a valid full calendar date are not used for date "
        "filtering or trend claims.",
        "",
    ]
    out.write_text("\n".join(text), encoding="utf-8")
