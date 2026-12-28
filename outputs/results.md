# Results — Journal Entry Anomaly Detector

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Transactions scanned:** 125
- **Flagged for review:** 14
- **Flag rate %:** 11.2
- **Flagged value (AED):** 242490.27
- **Possible duplicates:** 10
- **Mean transaction (AED):** 6306.74
- **Median transaction (AED):** 3284.1
- **Largest transaction (AED):** 82666.12
- **Largest z-score:** 7.7

## Interpretation

- Rules: |z-score| > 2.5 on amount, or same counterparty + same amount appearing more than once (duplicate-payment pattern).
- Flags are review prompts, not findings — legitimate large or recurring payments will appear and should be cleared with evidence.
- Tune thresholds to the ledger: high-volume AP usually needs per-vendor baselines instead of one global mean.

Full detail: `outputs/summary.csv`.
