#!/usr/bin/env python
from __future__ import annotations
import argparse
from pathlib import Path
import sys
import pandas as pd
sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.preprocess import preprocess_dataset
from src.baselines import fit_predict_logistic, fit_predict_lightweight_ml


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", default="toy")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--out", default="outputs/baselines")
    args = parser.parse_args()
    parts = preprocess_dataset(args.dataset)
    train = pd.concat([parts["train"], parts["valid"]], ignore_index=True)
    test = parts["test"]
    results = [
        fit_predict_logistic(train, test, args.seed),
        fit_predict_lightweight_ml(train, test, args.seed),
    ]
    out = Path(args.out) / args.dataset
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([{"model": r.model_name, **r.metrics} for r in results]).to_csv(out / f"seed_{args.seed}.csv", index=False)
    print(pd.DataFrame([{"model": r.model_name, **r.metrics} for r in results]))


if __name__ == "__main__":
    main()
