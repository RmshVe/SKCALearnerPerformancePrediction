#!/usr/bin/env python
from __future__ import annotations
import argparse
from pathlib import Path
import sys
import pandas as pd
sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.runtime_profile import manuscript_runtime_breakdown


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", default="manuscript")
    parser.add_argument("--out", default="outputs/runtime_profile")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(manuscript_runtime_breakdown())
    df.to_csv(out / "runtime_breakdown.csv", index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
