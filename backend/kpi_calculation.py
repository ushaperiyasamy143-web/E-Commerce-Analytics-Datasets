"""Business KPI calculations."""

import pandas as pd


def _percentage(numerator: int | float, denominator: int | float) -> float | None:
    """Return a percentage, or None when its denominator is unavailable."""
    return float(numerator / denominator * 100) if denominator else None


def calculate_kpis(data: pd.DataFrame) -> dict[str, object]:
    """Calculate overall, platform, category, and feedback metrics from records."""
    rows = len(data)
    valid_delay = data["delivery_delay"].isin(["Yes", "No"])
    delayed = int(data["delivery_delay"].eq("Yes").sum())
    refund_valid = data["refund_requested"].isin(["Yes", "No"])
    refunds = int(data["refund_requested"].eq("Yes").sum())
    ratings = data["service_rating"].dropna()
    customers = int(data["customer_id"].nunique(dropna=True))
    kpis = {
        "total_orders": int(rows),
        "total_order_value_inr": float(data["order_value_inr"].sum(min_count=1))
        if data["order_value_inr"].notna().any() else None,
        "average_order_value_inr": float(data["order_value_inr"].mean())
        if data["order_value_inr"].notna().any() else None,
        "average_delivery_time_minutes": float(data["delivery_time_minutes"].mean())
        if data["delivery_time_minutes"].notna().any() else None,
        "total_customers": customers,
        "average_service_rating": float(ratings.mean()) if not ratings.empty else None,
        "total_refund_requests": refunds,
        "refund_request_percentage": _percentage(
            refunds, int(refund_valid.sum())
        ),
        "delayed_orders": delayed,
        "delivery_delay_percentage": _percentage(delayed, int(valid_delay.sum())),
        "on_time_orders": int(data["delivery_delay"].eq("No").sum()),
        "on_time_delivery_percentage": _percentage(
            int(data["delivery_delay"].eq("No").sum()), int(valid_delay.sum())
        ),
        "customer_satisfaction_percentage": _percentage(
            int(data["service_rating"].ge(4).sum()), int(data["service_rating"].notna().sum())
        ),
    }
    group_columns = ["platform", "product_category"]
    breakdowns = {}
    for column in group_columns:
        grouped = data.groupby(column, dropna=False).agg(
            orders=("order_id", "size"),
            total_order_value_inr=("order_value_inr", "sum"),
            average_order_value_inr=("order_value_inr", "mean"),
            average_delivery_time_minutes=("delivery_time_minutes", "mean"),
            average_service_rating=("service_rating", "mean"),
            refund_requests=("refund_requested", lambda values: values.eq("Yes").sum()),
            refund_request_percentage=(
                "refund_requested",
                lambda values: _percentage(
                    int(values.eq("Yes").sum()), int(values.isin(["Yes", "No"]).sum())
                ),
            ),
            delayed_orders=("delivery_delay", lambda values: values.eq("Yes").sum()),
            delivery_delay_percentage=(
                "delivery_delay",
                lambda values: _percentage(
                    int(values.eq("Yes").sum()), int(values.isin(["Yes", "No"]).sum())
                ),
            ),
        ).reset_index()
        grouped = grouped.astype(object).where(pd.notna(grouped), None)
        breakdowns[column] = grouped.to_dict(orient="records")
    feedback = (
        data["customer_feedback"].fillna("Unknown").value_counts().rename_axis("feedback")
        .reset_index(name="orders").to_dict(orient="records")
    )
    kpis["breakdowns"] = breakdowns
    kpis["feedback_counts"] = feedback
    feedback_summary = data.groupby("customer_feedback", dropna=False).agg(
        orders=("order_id", "size"),
        average_service_rating=("service_rating", "mean"),
        refund_requests=("refund_requested", lambda values: values.eq("Yes").sum()),
        known_refund_statuses=(
            "refund_requested",
            lambda values: values.isin(["Yes", "No"]).sum(),
        ),
    ).reset_index()
    feedback_summary["refund_request_percentage"] = feedback_summary.apply(
        lambda row: _percentage(row["refund_requests"], row["known_refund_statuses"]),
        axis=1,
    )
    feedback_summary = feedback_summary.drop(columns="known_refund_statuses")
    kpis["feedback_summary"] = (
        feedback_summary.astype(object).where(pd.notna(feedback_summary), None)
        .to_dict(orient="records")
    )
    delay_summary = data.groupby("delivery_delay", dropna=False).agg(
        orders=("order_id", "size"),
        average_service_rating=("service_rating", "mean"),
        refund_requests=("refund_requested", lambda values: values.eq("Yes").sum()),
        known_refund_statuses=(
            "refund_requested",
            lambda values: values.isin(["Yes", "No"]).sum(),
        ),
    ).reset_index()
    delay_summary["refund_request_percentage"] = delay_summary.apply(
        lambda row: _percentage(row["refund_requests"], row["known_refund_statuses"]),
        axis=1,
    )
    delay_summary = delay_summary.drop(columns="known_refund_statuses")
    kpis["delay_breakdown"] = (
        delay_summary.astype(object).where(pd.notna(delay_summary), None)
        .to_dict(orient="records")
    )
    return kpis
