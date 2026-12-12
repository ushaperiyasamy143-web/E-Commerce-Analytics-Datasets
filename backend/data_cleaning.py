"""Data quality checks and conservative cleaning."""

import pandas as pd

from .data_transformation import (
    normalize_platform,
    normalize_text,
    normalize_yes_no,
    parse_full_datetime,
)


COLUMN_MAP = {
    "Order ID": "order_id",
    "Customer ID": "customer_id",
    "Platform": "platform",
    "Order Date & Time": "order_datetime_raw",
    "Delivery Time (Minutes)": "delivery_time_minutes",
    "Product Category": "product_category",
    "Order Value (INR)": "order_value_inr",
    "Customer Feedback": "customer_feedback",
    "Service Rating": "service_rating",
    "Delivery Delay": "delivery_delay",
    "Refund Requested": "refund_requested",
}
NUMERIC_COLUMNS = ["delivery_time_minutes", "order_value_inr", "service_rating"]
TEXT_COLUMNS = ["order_id", "customer_id", "product_category", "customer_feedback"]


def clean_dataset(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, object]]:
    """Standardize known source fields and return an audit without dropping bad rows."""
    missing_columns = [column for column in COLUMN_MAP if column not in raw.columns]
    if missing_columns:
        raise ValueError(f"Required source columns are missing: {missing_columns}")

    source_duplicates = int(raw.duplicated().sum())
    clean = raw.drop_duplicates().copy().rename(columns=COLUMN_MAP)
    missing_before = raw.isna().sum().to_dict()

    for column in TEXT_COLUMNS:
        clean[column] = clean[column].map(normalize_text)
    clean["platform"] = normalize_platform(clean["platform"])
    clean["delivery_delay"] = normalize_yes_no(clean["delivery_delay"])
    clean["refund_requested"] = normalize_yes_no(clean["refund_requested"])

    invalid_numeric = {}
    for column in NUMERIC_COLUMNS:
        original = clean[column].copy()
        clean[column] = pd.to_numeric(original, errors="coerce")
        invalid_numeric[column] = int(
            (original.notna() & clean[column].isna()).sum()
        )

    clean["order_datetime"] = clean["order_datetime_raw"].map(parse_full_datetime)
    clean["is_valid_order_id"] = clean["order_id"].astype("string").str.fullmatch(
        r"ORD\d+", na=False
    )
    clean["is_valid_order_value"] = clean["order_value_inr"].gt(0).fillna(False)
    clean["is_valid_delivery_time"] = clean["delivery_time_minutes"].ge(0).fillna(False)
    clean["is_valid_service_rating"] = clean["service_rating"].between(1, 5).fillna(False)

    audit = {
        "input_rows": int(len(raw)),
        "output_rows": int(len(clean)),
        "exact_duplicate_rows_removed": source_duplicates,
        "missing_values_before": {key: int(value) for key, value in missing_before.items()},
        "invalid_numeric_values": invalid_numeric,
        "invalid_order_ids": int((~clean["is_valid_order_id"]).sum()),
        "invalid_order_values": int((~clean["is_valid_order_value"]).sum()),
        "negative_delivery_times": int(
            clean["delivery_time_minutes"].lt(0).fillna(False).sum()
        ),
        "invalid_service_ratings": int((~clean["is_valid_service_rating"]).sum()),
        "unparsed_datetime_values": int(clean["order_datetime"].isna().sum()),
        "duplicate_order_ids": int(clean["order_id"].duplicated(keep=False).sum()),
    }
    return clean, audit
