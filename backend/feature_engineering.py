"""Derived fields used for analytics and dashboard filters."""

import pandas as pd


def add_analytics_features(data: pd.DataFrame) -> pd.DataFrame:
    """Add delay, on-time, calendar, and non-destructive outlier indicators."""
    result = data.copy()
    result["is_delayed"] = result["delivery_delay"].map({"Yes": True, "No": False}).astype("boolean")
    result["on_time_delivery"] = (~result["is_delayed"]).astype("boolean")
    result["order_date"] = result["order_datetime"].dt.date.astype("string")

    for source, target in (
        ("order_value_inr", "order_value_outlier"),
        ("delivery_time_minutes", "delivery_time_outlier"),
    ):
        series = result[source].dropna()
        if series.empty:
            result[target] = False
            continue
        lower_quartile = series.quantile(0.25)
        upper_quartile = series.quantile(0.75)
        spread = upper_quartile - lower_quartile
        lower_bound = lower_quartile - 1.5 * spread
        upper_bound = upper_quartile + 1.5 * spread
        result[target] = result[source].lt(lower_bound) | result[source].gt(upper_bound)
        result[target] = result[target].fillna(False)
    return result
