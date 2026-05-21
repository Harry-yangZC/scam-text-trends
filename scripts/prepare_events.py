"""Prepare cleaned event metadata used by the SMS scam trends analysis."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_EVENTS = PROJECT_ROOT / "data" / "raw" / "events" / "ca_sms_scam_events_raw.csv"
OUTPUT = PROJECT_ROOT / "data" / "processed" / "ca_sms_scam_events_clean.csv"


def main() -> None:
    events = pd.read_csv(RAW_EVENTS)
    events["Text Scam Event Title"] = events["Text Scam Event Title"].ffill()
    events = events.rename(
        columns={
            "Text Scam Event Title": "event_title",
            "News Articles": "article_label",
            "Publication Dates": "published_date",
        }
    )
    events["event_title"] = events["event_title"].str.strip()
    events["article_label"] = events["article_label"].str.strip()
    events["published_date"] = pd.to_datetime(
        events["published_date"], format="%m/%d/%y"
    ).dt.strftime("%Y-%m-%d")
    events.to_csv(OUTPUT, index=False)


if __name__ == "__main__":
    main()
