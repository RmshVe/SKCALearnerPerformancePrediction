#!/usr/bin/env python
from __future__ import annotations
from pathlib import Path
import pandas as pd

TABLES = {
    "Table 2": "results/table2_representation_complexity.csv",
    "Table 4": "results/table4_overall_performance.csv",
    "Table 5": "results/table5_runtime_breakdown.csv",
    "Table 6": "results/table6_ablation.csv",
    "Table 7": "results/table7_statistical_summary.csv",
}


def main():
    out = Path("outputs/tables")
    out.mkdir(parents=True, exist_ok=True)
    for name, path in TABLES.items():
        df = pd.read_csv(path)
        md = df.to_markdown(index=False)
        safe = name.lower().replace(" ", "_")
        (out / f"{safe}.md").write_text(f"# {name}\n\n{md}\n", encoding="utf-8")
        print(f"Generated {out / (safe + '.md')}")


if __name__ == "__main__":
    main()
