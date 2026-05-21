"""Validate repository CSV files for expected shape and date coverage."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class CsvSpec:
    path: str
    date_column: str
    expected_rows: int
    start_date: str
    end_date: str
    header: int = 0
    value_column: str | None = None
    date_format: str | None = None


SPECS = [
    CsvSpec(
        "data/raw/google_trends/amazon_scam_text.csv",
        "Day",
        31,
        "2025-06-21",
        "2025-07-21",
        value_column="amazon scam text: (United States)",
        date_format="%m/%d/%y",
    ),
    CsvSpec(
        "data/raw/google_trends/fastrak_trends.csv",
        "Week",
        53,
        "2024-08-04",
        "2025-08-03",
        header=1,
        value_column="Fastrak text scam: (California)",
        date_format="%Y-%m-%d",
    ),
    CsvSpec(
        "data/raw/google_trends/coinbase_trends.csv",
        "Day",
        93,
        "2025-05-04",
        "2025-08-04",
        header=1,
        value_column="coinbase text scam: (California)",
        date_format="%Y-%m-%d",
    ),
    CsvSpec(
        "data/raw/google_trends/edd_trends.csv",
        "Week",
        262,
        "2020-08-02",
        "2025-08-03",
        header=1,
        value_column="EDD text scam: (California)",
        date_format="%Y-%m-%d",
    ),
    CsvSpec(
        "data/raw/google_trends/utility_trends.csv",
        "Day",
        93,
        "2025-05-04",
        "2025-08-04",
        header=1,
        value_column="utility scam text: (California)",
        date_format="%Y-%m-%d",
    ),
    CsvSpec(
        "data/raw/google_trends/wellsfargo_trends.csv",
        "Week",
        262,
        "2020-08-02",
        "2025-08-03",
        header=1,
        value_column="wells fargo scam text: (California)",
        date_format="%Y-%m-%d",
    ),
    CsvSpec(
        "data/raw/events/amazon_scam_text_news.csv",
        "Date",
        16,
        "2025-06-30",
        "2025-07-11",
        date_format="%m/%d/%y",
    ),
    CsvSpec(
        "data/raw/events/ca_sms_scam_events_raw.csv",
        "Publication Dates",
        11,
        "2021-12-20",
        "2025-07-21",
        date_format="%m/%d/%y",
    ),
    CsvSpec(
        "data/raw/events/ca_sms_scam_events_with_title_row.csv",
        "Publication Dates",
        11,
        "2021-12-20",
        "2025-07-21",
        header=1,
        date_format="%m/%d/%Y",
    ),
    CsvSpec(
        "data/processed/ca_sms_scam_events_clean.csv",
        "published_date",
        11,
        "2021-12-20",
        "2025-07-21",
        date_format="%Y-%m-%d",
    ),
]


def validate_spec(spec: CsvSpec) -> None:
    path = PROJECT_ROOT / spec.path
    if not path.exists():
        raise AssertionError(f"Missing expected file: {spec.path}")

    frame = pd.read_csv(path, header=spec.header)
    if len(frame) != spec.expected_rows:
        raise AssertionError(
            f"{spec.path}: expected {spec.expected_rows} rows, found {len(frame)}"
        )
    if spec.date_column not in frame.columns:
        raise AssertionError(f"{spec.path}: missing date column {spec.date_column}")

    dates = pd.to_datetime(frame[spec.date_column], format=spec.date_format)
    start = dates.min().strftime("%Y-%m-%d")
    end = dates.max().strftime("%Y-%m-%d")
    if (start, end) != (spec.start_date, spec.end_date):
        raise AssertionError(
            f"{spec.path}: expected {spec.start_date}..{spec.end_date}, found {start}..{end}"
        )

    if spec.value_column:
        if spec.value_column not in frame.columns:
            raise AssertionError(f"{spec.path}: missing value column {spec.value_column}")
        values = pd.to_numeric(frame[spec.value_column], errors="raise")
        if values.min() < 0 or values.max() > 100:
            raise AssertionError(f"{spec.path}: Google Trends values must be in 0..100")


def main() -> None:
    for spec in SPECS:
        validate_spec(spec)
    print(f"Validated {len(SPECS)} CSV files.")


if __name__ == "__main__":
    main()
