# Journal Entry Anomaly Detector

**Z-score and duplicate-pattern screening that outputs a focused review list.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: Python Automation & AI-Assisted Finance · Tools: Python, pandas, statistics

> Operations view: what needs attention, at a glance.

![Journal Entry Anomaly Detector — dashboard summary from sample data](outputs/dashboard.png)
*Operations view from synthetic sample data. Not real company results.*

![Journal Entry Anomaly Detector — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Sample-run outcomes

| Metric | Sample value |
|---|---:|
| Transactions scanned | 125 |
| Flagged for review | 14 |
| Flag rate % | 11.20% |
| Flagged value (AED) | 242,490 |
| Possible duplicates | 10 |
| Mean transaction (AED) | 6,306.74 |

> **Insight:** Rules: |z-score| > 2.5 on amount, or same counterparty + same amount appearing more than once (duplicate-payment pattern).

## Context
Unusual manual journals are where errors and manipulation hide, and nobody can eyeball thousands of lines.

## How the analysis runs
1. Score amounts by z-score against the ledger mean.
2. Detect exact counterparty+amount duplicates.
3. Output an exception list for human review.

## What you can hire me to build
This project demonstrates Python automation for reconciliations and controls — and invoice extraction with VAT validation and human review routing. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

If your close, forecast or reporting needs this treatment, talk to me via **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python journal_entry_anomaly_detector.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (125 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `journal_entry_anomaly_detector.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Python automation, Controls, Exception reporting · Python, pandas, statistics

## Limitations
Built to show method, not to run a live ledger: connect real ERP extracts, add approvals and access control before operational use.

---
Related projects: [invoice-extraction-ai-pipeline-sample](https://github.com/kabilanramachandran/invoice-extraction-ai-pipeline-sample) · [expense-claim-policy-checker](https://github.com/kabilanramachandran/expense-claim-policy-checker)
