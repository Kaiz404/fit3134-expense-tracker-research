# Review tools for 12-local-player-mae-vs-ryt.md

Scripts used to collect and code Google Play reviews for MAE by Maybank2u (`com.maybank2u.life`) and Ryt Bank (`my.rytbank.app`), country MY, on 8 Dec 2026. Raw review data is not kept in the repo. Rerunning collects a fresh copy.

All paths are passed as arguments and are relative to wherever you run from. The examples below run from this folder and write data to `data/` (create it first, and do not commit it).

## Setup

```
pip install google-play-scraper
mkdir data
```

## MAE (`mae/`)

| Step | Command | What it does |
|---|---|---|
| 1. Collect | `python mae/collect_mae.py data/mae_reviews.json 10000` | Newest 10,000 reviews in `lang=en` and 10,000 in `lang=ms`, de-duplicated by review ID |
| 2. Describe | `python mae/stats.py data/mae_reviews.json` | Counts, date range and mean stars per language |
| 3. Filter | `python mae/filter.py data/mae_reviews.json data/kw_hits.json data/tabung_hits.json` | Keyword hits for the Expenses tracker and for Tabung |
| 4. Reading list | `python mae/dump.py data/kw_hits.json > data/kw_dump.txt` (same for `tabung_hits.json`) | One line per hit, newest first, for hand coding |
| 5. Recall check | `python mae/recall.py data/mae_reviews.json data/kw_hits.json` | Prints reviews that match extra terms (graph, chart, label, laporan, catat...) but not the main filter |
| 6. Analyse | `python mae/analyse.py data mae` | Joins the hand codes in `mae/coding.py` to the data, prints the counts and themes, and writes `data/coded_tracker.csv` and `data/coded_tabung.csv` |

`mae/coding.py` holds the hand codes. Each key is the last 8 characters of a Play review ID, so the codes still match a fresh scrape as long as the review is still public. `analyse.py` stops with "suffix clash" if two reviews share a suffix.

## Ryt Bank (`ryt/`)

| Step | Command | What it does |
|---|---|---|
| 1. Collect | `python ryt/collect.py data/ryt_reviews.json` | Newest reviews in `lang=en` and `lang=ms` (up to 10,000 each), de-duplicated by review ID |
| 2. Filter | `python ryt/filter.py data/ryt_reviews.json data/candidates.json` | AI-keyword and spending-keyword candidates, newest first |
| 3. Analyse | `python ryt/coded.py data` | Applies the hand codes, prints the counts and themes, and writes `data/ai_coded.json` |

`ryt/coded.py` keys most codes by **position in `candidates.json`**, plus three reviews found by a second manual keyword sweep (keyed by author name). A fresh scrape will change those positions because new reviews arrive, so on new data the codes in `coded.py` no longer line up. To rerun the coding, read `candidates.json` in order and re-enter the codes. The counts in the research file are for the 8 Dec 2026 pull.

## Coding rules (summary)

- MAE: keep only reviews about the Expenses / spending-tracking function. Code attitude to the tracker (P positive, N negative, M mixed, R request) and depth (S describes real use, G generic mention), plus theme tags. Tabung Haji mentions are excluded from Tabung.
- Ryt: AI mentions coded by tier (S judges Ryt AI, B "AI bank" label only, O other AI such as eKYC) and sentiment. "Live chat", "ask(ed)", "share receipt" and screenshot-block hits are false positives. Tracking coded as core (spending, Insights, transaction records) or broad (budgeting, Pockets).
- One coder, no second-coder check. See section 3 and section 4 of `../12-local-player-mae-vs-ryt.md` for limitations.
