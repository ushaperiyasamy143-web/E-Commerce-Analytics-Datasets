"""Evidence-based business insights and report composition."""

from pathlib import Path


def build_business_insights(kpis: dict[str, object]) -> list[str]:
    """Derive concise comparisons from measured KPI breakdowns."""
    insights = []
    platform_rows = kpis["breakdowns"]["platform"]
    category_rows = kpis["breakdowns"]["product_category"]
    if platform_rows:
        most_orders = max(platform_rows, key=lambda row: row["orders"])
        insights.append(
            f"Highest platform order count: {most_orders['platform']} "
            f"({most_orders['orders']:,} orders)."
        )
        delivery_rows = [
            row for row in platform_rows
            if row["average_delivery_time_minutes"] is not None
        ]
        if delivery_rows:
            fastest = min(delivery_rows, key=lambda row: row["average_delivery_time_minutes"])
            slowest = max(delivery_rows, key=lambda row: row["average_delivery_time_minutes"])
            insights.extend([
                f"Lowest mean delivery time: {fastest['platform']} "
                f"({fastest['average_delivery_time_minutes']:.2f} minutes).",
                f"Highest mean delivery time: {slowest['platform']} "
                f"({slowest['average_delivery_time_minutes']:.2f} minutes).",
            ])
        rated_rows = [
            row for row in platform_rows if row["average_service_rating"] is not None
        ]
        if rated_rows:
            best_rated = max(rated_rows, key=lambda row: row["average_service_rating"])
            insights.append(
                f"Highest mean service rating: {best_rated['platform']} "
                f"({best_rated['average_service_rating']:.2f}/5)."
            )
        order_value_rows = [
            row for row in platform_rows if row["average_order_value_inr"] is not None
        ]
        if order_value_rows:
            highest_aov = max(order_value_rows, key=lambda row: row["average_order_value_inr"])
            insights.append(
                f"Highest mean order value: {highest_aov['platform']} "
                f"(₹{highest_aov['average_order_value_inr']:.2f})."
            )
    if category_rows:
        most_orders = max(category_rows, key=lambda row: row["orders"])
        highest_value = max(category_rows, key=lambda row: row["total_order_value_inr"])
        insights.extend([
            f"Most ordered category: {most_orders['product_category']} "
            f"({most_orders['orders']:,} orders).",
            f"Highest total order value by category: {highest_value['product_category']} "
            f"(₹{highest_value['total_order_value_inr']:,.2f}).",
        ])
    feedback = kpis["feedback_counts"]
    if feedback:
        common = max(feedback, key=lambda row: row["orders"])
        insights.append(
            f"Most frequent feedback text: “{common['feedback']}” "
            f"({common['orders']:,} records)."
        )
    feedback_summary = kpis["feedback_summary"]
    rated_feedback = [
        row for row in feedback_summary
        if row["average_service_rating"] is not None
    ]
    if rated_feedback:
        lowest = min(rated_feedback, key=lambda row: row["average_service_rating"])
        insights.append(
            f"Lowest mean rating among feedback labels: “{lowest['customer_feedback']}” "
            f"({lowest['average_service_rating']:.2f}/5; {lowest['orders']:,} records)."
        )
    delay_groups = {}
    for row in kpis["delay_breakdown"]:
        status = row["delivery_delay"]
        if isinstance(status, str) and status in ("Yes", "No"):
            delay_groups[status] = row
    if "Yes" in delay_groups and "No" in delay_groups:
        delayed = delay_groups["Yes"]
        not_delayed = delay_groups["No"]
        insights.append(
            "Reported-delay group comparison: mean rating "
            f"{delayed['average_service_rating']:.2f} vs "
            f"{not_delayed['average_service_rating']:.2f} for records marked No; "
            f"refund-request rates {delayed['refund_request_percentage']:.2f}% vs "
            f"{not_delayed['refund_request_percentage']:.2f}%."
        )
    insights.append(
        "These are descriptive associations from the supplied records; they do not establish "
        "that a platform or delay caused a rating or refund outcome."
    )
    return insights


def write_insights_report(
    kpis: dict[str, object], insights: list[str], output_path: str | Path
) -> None:
    """Write measured KPI values and derived insights to Markdown."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    summary_labels = {
        "total_orders": "Total orders",
        "total_order_value_inr": "Total order value (INR)",
        "average_order_value_inr": "Average order value (INR)",
        "average_delivery_time_minutes": "Average delivery time (minutes)",
        "total_customers": "Unique customers",
        "average_service_rating": "Average service rating",
        "total_refund_requests": "Refund requests",
        "refund_request_percentage": "Refund request percentage",
        "delayed_orders": "Delayed orders",
        "delivery_delay_percentage": "Delivery delay percentage",
        "on_time_delivery_percentage": "On-time delivery percentage",
        "customer_satisfaction_percentage": "Ratings of 4 or 5 (%)",
    }
    lines = ["# Business Insights and Recommendations", "", "## Measured KPIs", ""]
    for key, label in summary_labels.items():
        value = kpis.get(key)
        if value is not None:
            rendered = f"{value:,.2f}" if isinstance(value, float) else f"{value:,}"
        else:
            rendered = "Not available"
        lines.append(f"- **{label}:** {rendered}")
    lines.extend(["", "## Findings", ""])
    lines.extend(f"- {insight}" for insight in insights)
    lines.extend([
        "",
        "## Recommendations",
        "",
        "- Review delayed-order and refund records together to prioritize operational follow-up.",
        "- Compare platform and category metrics alongside order counts; small groups can produce "
        "unstable averages.",
        "- Investigate recurring negative feedback themes with the relevant fulfillment teams.",
        "- Use a source field containing complete, valid calendar dates before making time-trend "
        "decisions.",
        "",
    ])
    path.write_text("\n".join(lines), encoding="utf-8")
