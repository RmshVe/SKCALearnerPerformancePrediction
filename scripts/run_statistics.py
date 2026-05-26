#!/usr/bin/env python
from __future__ import annotations
from pathlib import Path
import pandas as pd


def main():
    per_seed = pd.read_csv("results/per_seed_results.csv")
    summary = pd.read_csv("results/table7_statistical_summary.csv")
    out = Path("outputs/statistics")
    out.mkdir(parents=True, exist_ok=True)
    per_seed.to_csv(out / "per_seed_results.csv", index=False)
    summary.to_csv(out / "table7_statistical_summary.csv", index=False)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
