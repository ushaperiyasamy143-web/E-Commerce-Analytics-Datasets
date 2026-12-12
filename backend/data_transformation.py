"""Reusable normalization and parsing helpers."""

import re

import pandas as pd


PLATFORM_NAMES = {
    "jiomart": "JioMart",
    "blinkit": "Blinkit",
    "swiggy instamart": "Swiggy Instamart",
}


def normalize_text(value: object) -> object:
    """Trim text and collapse repeated whitespace while preserving nulls."""
    if pd.isna(value):
        return value
    return re.sub(r"\s+", " ", str(value)).strip()


def normalize_yes_no(series: pd.Series) -> pd.Series:
    """Standardize recognizable yes/no spellings and retain unknown values."""
    replacements = {"yes": "Yes", "y": "Yes", "true": "Yes",
                    "no": "No", "n": "No", "false": "No"}
    normalized = series.map(normalize_text)
    return normalized.map(
        lambda value: replacements.get(str(value).casefold(), value)
        if not pd.isna(value) else value
    )


def parse_full_datetime(value: object) -> pd.Timestamp:
    """Parse only values containing a calendar year; time-only fragments stay null."""
    if pd.isna(value):
        return pd.NaT
    text = str(value).strip()
    if not re.search(r"\b(?:19|20)\d{2}\b", text):
        return pd.NaT
    return pd.to_datetime(text, errors="coerce")


def normalize_platform(series: pd.Series) -> pd.Series:
    """Normalize known platform casing without rewriting unrecognized values."""
    normalized = series.map(normalize_text)
    return normalized.map(
        lambda value: PLATFORM_NAMES.get(str(value).casefold(), value)
        if not pd.isna(value) else value
    )
