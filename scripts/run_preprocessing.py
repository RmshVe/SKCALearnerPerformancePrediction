#!/usr/bin/env python
from __future__ import annotations
import argparse
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.preprocess import preprocess_dataset
from src.qmatrix import build_qmatrix, representation_stats


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", default="toy")
    parser.add_argument("--out", default="outputs/preprocessed")
    args = parser.parse_args()
    out = Path(args.out) / args.dataset
    out.mkdir(parents=True, exist_ok=True)
    parts = preprocess_dataset(args.dataset)
    for name, df in parts.items():
        df.to_csv(out / f"{name}.csv", index=False)
    q = build_qmatrix(parts["all"])
    q.to_csv(out / "qmatrix.csv", index=False)
    print(representation_stats(q, args.dataset))


if __name__ == "__main__":
    main()
