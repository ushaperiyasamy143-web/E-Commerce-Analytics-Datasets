"""EDA visualizations generated from the cleaned dataset."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def generate_eda_charts(data: pd.DataFrame, output_directory: str | Path) -> list[Path]:
    """Create five dataset-driven chart files and return their paths."""
    output = Path(output_directory)
    output.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", palette="deep")
    charts = []

    figure, axes = plt.subplots(1, 4, figsize=(19, 5))
    sns.countplot(data=data, x="platform", ax=axes[0])
    axes[0].set_title("Orders by Platform")
    axes[0].set_ylabel("Orders")
    sns.barplot(data=data, x="platform", y="delivery_time_minutes", estimator="mean",
                errorbar=None, ax=axes[1])
    axes[1].set_title("Mean Delivery Time")
    axes[1].set_ylabel("Minutes")
    sns.barplot(data=data, x="platform", y="order_value_inr", estimator="mean",
                errorbar=None, ax=axes[2])
    axes[2].set_title("Mean Order Value")
    axes[2].set_ylabel("INR")
    sns.barplot(data=data, x="platform", y="service_rating", estimator="mean",
                errorbar=None, ax=axes[3])
    axes[3].set_title("Mean Service Rating")
    axes[3].set_ylabel("Rating (1–5)")
    for axis in axes:
        axis.tick_params(axis="x", rotation=20)
    charts.append(_save(figure, output / "platform_analysis.png"))

    figure, axes = plt.subplots(1, 3, figsize=(17, 5))
    sns.histplot(data=data, x="delivery_time_minutes", bins=25, ax=axes[0])
    axes[0].set_title("Delivery Time Distribution")
    sns.countplot(data=data, x="delivery_delay", order=["No", "Yes"], ax=axes[1])
    axes[1].set_title("Delivery Delay Counts")
    sns.boxplot(data=data, x="delivery_delay", y="service_rating", order=["No", "Yes"],
                ax=axes[2])
    axes[2].set_title("Service Rating by Delay Status")
    charts.append(_save(figure, output / "delivery_analysis.png"))

    figure, axes = plt.subplots(1, 3, figsize=(17, 5))
    order = data.groupby("product_category")["order_id"].count().sort_values(
        ascending=False
    ).index
    sns.countplot(data=data, y="product_category", order=order, ax=axes[0])
    axes[0].set_title("Orders by Product Category")
    sns.barplot(data=data, y="product_category", x="order_value_inr", estimator="sum",
                errorbar=None, order=order, ax=axes[1])
    axes[1].set_title("Total Order Value by Category")
    sns.histplot(data=data, x="order_value_inr", bins=30, ax=axes[2])
    axes[2].set_title("Order Value Distribution")
    charts.append(_save(figure, output / "product_analysis.png"))

    figure, axes = plt.subplots(1, 3, figsize=(19, 5))
    sns.countplot(data=data, x="service_rating", order=sorted(data["service_rating"].dropna().unique()),
                  ax=axes[0])
    axes[0].set_title("Service Rating Distribution")
    feedback_order = data["customer_feedback"].value_counts().index
    sns.countplot(data=data, y="customer_feedback", order=feedback_order, ax=axes[1])
    axes[1].set_title("Customer Feedback Frequency")
    sns.boxplot(data=data, x="service_rating", y="delivery_time_minutes", ax=axes[2])
    axes[2].set_title("Delivery Time by Service Rating")
    charts.append(_save(figure, output / "customer_satisfaction.png"))

    figure, axes = plt.subplots(2, 2, figsize=(15, 10))
    sns.countplot(data=data, x="refund_requested", order=["No", "Yes"], ax=axes[0, 0])
    axes[0, 0].set_title("Refund Request Distribution")
    sns.countplot(data=data, x="platform", hue="refund_requested",
                  order=sorted(data["platform"].dropna().unique()), ax=axes[0, 1])
    axes[0, 1].set_title("Refund Requests by Platform")
    sns.countplot(data=data, y="product_category", hue="refund_requested",
                  order=sorted(data["product_category"].dropna().unique()), ax=axes[1, 0])
    axes[1, 0].set_title("Refund Requests by Product Category")
    feedback_order = data.groupby("customer_feedback")["refund_requested"].apply(
        lambda values: values.eq("Yes").sum()
    ).sort_values(ascending=False).index
    sns.countplot(data=data, y="customer_feedback", hue="refund_requested",
                  order=feedback_order, ax=axes[1, 1])
    axes[1, 1].set_title("Feedback and Refund Status")
    charts.append(_save(figure, output / "refund_analysis.png"))
    return charts


def _save(figure: plt.Figure, path: Path) -> Path:
    """Save a figure at report-ready resolution and release its memory."""
    figure.tight_layout()
    figure.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(figure)
    return path
