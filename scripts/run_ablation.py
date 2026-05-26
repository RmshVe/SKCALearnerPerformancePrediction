#!/usr/bin/env python
from __future__ import annotations
from pathlib import Path
import pandas as pd


def main():
    df = pd.read_csv("results/table6_ablation.csv")
    out = Path("outputs/ablation")
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "table6_ablation.csv", index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
