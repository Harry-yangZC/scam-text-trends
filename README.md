# SMS Scam Trends

This repository contains an exploratory analysis of scam-related SMS search interest and event timing. The project compares Google Trends signals for scam text phrases with manually collected news/event markers, with a focus on Amazon scam text searches in the United States and several California scam categories.

## Research Question

Do public search-interest spikes for scam-related SMS phrases align with scam news events, public warnings, or other observable event markers?

## Repository Contents

- `notebooks/scam_text.ipynb`: exploratory notebook for loading the data, plotting Google Trends time series, annotating events, and exporting the Amazon Plotly visualization.
- `data/raw/google_trends/`: Google Trends CSV exports used by the notebook.
- `data/raw/events/`: manually collected event/news metadata.
- `data/processed/ca_sms_scam_events_clean.csv`: cleaned California event table with forward-filled event titles and ISO dates.
- `figures/`: preserved PNG outputs and screenshots from prior analysis.
- `outputs/amazon_scam_trends.html`: interactive Plotly output for Amazon scam text search interest.
- `scripts/prepare_events.py`: regenerates the cleaned California event metadata.
- `scripts/validate_data.py`: checks expected CSV row counts, date ranges, and Google Trends value ranges.

## Data Sources And Notes

The Google Trends CSVs are normalized search interest indices on a 0-100 scale for the query, geography, and time window exported from Google Trends. These values are relative within each export and should not be interpreted as absolute search volume.

The event/news metadata were manually assembled for this exploratory project. The Amazon file contains article titles and publication dates. The California file contains event labels, article labels, and publication dates. Source-derived data, article titles, Google Trends exports, and screenshots remain subject to the terms of their original sources. The MIT license in this repository applies to the project code and documentation.

## Setup

```bash
python -m pip install -r requirements.txt
```

Open the notebook:

```bash
jupyter lab notebooks/scam_text.ipynb
```

Regenerate the cleaned California event table:

```bash
python scripts/prepare_events.py
```

Validate committed CSV files:

```bash
python scripts/validate_data.py
```

## Reproduction

From the repository root:

```bash
jupyter nbconvert --to notebook --execute notebooks/scam_text.ipynb --output scam_text.executed.ipynb
```

The notebook writes the interactive Amazon visualization to `outputs/amazon_scam_trends.html`. The committed PNG figures in `figures/` are preserved analysis artifacts; the Media Cloud comparison figures are included as generated images, while their underlying Media Cloud exports are not included in this repository.

## Key Outputs

- `outputs/amazon_scam_trends.html`: interactive Amazon scam text trend plot with news-title hover labels.
- `figures/ftc_alert_google_trends_overview.png`: multi-panel Google Trends comparison around selected FTC alert markers.
- `figures/fastrak_google_trends_media_cloud.png`: Fastrak scam text Google Trends and Media Cloud comparison.
- `figures/edd_google_trends_media_cloud.png`: EDD scam text Google Trends and Media Cloud comparison.
- `figures/google_trends_fastrak_us_subregion_2025-08-05.png`: Google Trends subregion screenshot for Fastrak scam text.
- `figures/google_trends_edd_us_subregion_2025-08-05.png`: Google Trends subregion screenshot for EDD scam text.

## Citation

Citation metadata are provided in `CITATION.cff`. If using this repository in academic work, also cite the original data services and news sources used to construct the derived event metadata.
