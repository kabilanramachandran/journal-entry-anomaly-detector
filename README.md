# Journal Entry Anomaly Detector

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** Python Automation & AI-Assisted Finance · **Tools:** Python, pandas, statistics

## Problem
Unusual manual journals are where errors and manipulation hide, and nobody can eyeball thousands of lines.

## What this project does
Z-score and duplicate-pattern screening that outputs a focused review list.

## Method
1. Score amounts by z-score against the ledger mean.
2. Detect exact counterparty+amount duplicates.
3. Output an exception list for human review.

## How to run
```bash
pip install -r requirements.txt
python journal_entry_anomaly_detector.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (125 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `journal_entry_anomaly_detector.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
Python automation, Controls, Exception reporting · Python, pandas, statistics

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Transactions scanned: 125
- Flagged for review: 14
- Flag rate %: 11.2
- Flagged value (AED): 242490.27
- Possible duplicates: 10
- Mean transaction (AED): 6306.74

Full results: `outputs/results.md`.
