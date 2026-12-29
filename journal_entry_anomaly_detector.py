#!/usr/bin/env python3
"""Journal Entry Anomaly Detector

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python journal_entry_anomaly_detector.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Journal Entry Anomaly Detector", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_journal_entry_anomaly_detector():
    df = load_data()

    df["z_score"] = (df["amount_aed"] - df["amount_aed"].mean()) / df["amount_aed"].std(ddof=0)
    dup_keys = df.duplicated(subset=["counterparty", "amount_aed"], keep=False)
    df["possible_duplicate"] = dup_keys
    df["flag"] = ((df["z_score"].abs() > 2.5) | df["possible_duplicate"])
    flagged = df[df["flag"]].copy()
    metrics = {"Transactions scanned": int(len(df)), "Flagged for review": int(len(flagged)),
               "Flag rate %": round(float(len(flagged) / len(df) * 100), 2),
               "Flagged value (AED)": round(float(flagged["amount_aed"].sum()), 2),
               "Possible duplicates": int(df["possible_duplicate"].sum()),
               "Mean transaction (AED)": round(float(df["amount_aed"].mean()), 2),
               "Median transaction (AED)": round(float(df["amount_aed"].median()), 2),
               "Largest transaction (AED)": round(float(df["amount_aed"].max()), 2),
               "Largest z-score": round(float(df["z_score"].abs().max()), 2)}
    summary = flagged.sort_values("amount_aed", ascending=False).round(2) if len(flagged) else df.head(0)
    notes = ["Rules: |z-score| > 2.5 on amount, or same counterparty + same amount appearing more than once (duplicate-payment pattern).",
             "Flags are review prompts, not findings — legitimate large or recurring payments will appear and should be cleared with evidence.",
             "Tune thresholds to the ledger: high-volume AP usually needs per-vendor baselines instead of one global mean."]

    summary = summary.rename(columns={'z_score': 'amount_z_score', 'flag': 'review_flag'})
    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_journal_entry_anomaly_detector()
    write_outputs(_metrics, _summary, _notes)
