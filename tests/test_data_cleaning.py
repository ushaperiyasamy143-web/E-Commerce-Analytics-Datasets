"""Focused tests for conservative cleaning and quality validation."""

import unittest

import pandas as pd

from backend.data_cleaning import clean_dataset


def source_row(**overrides: str) -> dict[str, str]:
    """Return one row using the source CSV's observed header names."""
    row = {
        "Order ID": "ORD000001",
        "Customer ID": "CUST0001",
        "Platform": "JioMart",
        "Order Date & Time": "19:29.5",
        "Delivery Time (Minutes)": "30",
        "Product Category": "Grocery",
        "Order Value (INR)": "500",
        "Customer Feedback": " Fast delivery, great service! ",
        "Service Rating": "5",
        "Delivery Delay": " No ",
        "Refund Requested": "No",
    }
    row.update(overrides)
    return row


class CleanDatasetTests(unittest.TestCase):
    def test_removes_only_exact_duplicate_and_flags_invalid_fields(self) -> None:
        duplicate = source_row()
        invalid = source_row(
            **{
                "Order ID": "bad-id",
                "Order Date & Time": "50:29.5",
                "Delivery Time (Minutes)": "-4",
                "Order Value (INR)": "not-a-number",
                "Service Rating": "6",
            }
        )
        clean, audit = clean_dataset(pd.DataFrame([duplicate, duplicate, invalid]))

        self.assertEqual(len(clean), 2)
        self.assertEqual(audit["exact_duplicate_rows_removed"], 1)
        self.assertFalse(bool(clean.iloc[1]["is_valid_order_id"]))
        self.assertFalse(bool(clean.iloc[1]["is_valid_order_value"]))
        self.assertFalse(bool(clean.iloc[1]["is_valid_delivery_time"]))
        self.assertFalse(bool(clean.iloc[1]["is_valid_service_rating"]))
        self.assertEqual(audit["negative_delivery_times"], 1)
        self.assertEqual(audit["invalid_numeric_values"]["order_value_inr"], 1)
        self.assertTrue(clean["order_datetime"].isna().all())
        self.assertEqual(clean.iloc[0]["customer_feedback"], "Fast delivery, great service!")

    def test_missing_required_source_columns_raise(self) -> None:
        with self.assertRaisesRegex(ValueError, "Required source columns"):
            clean_dataset(pd.DataFrame({"Order ID": ["ORD000001"]}))


if __name__ == "__main__":
    unittest.main()
