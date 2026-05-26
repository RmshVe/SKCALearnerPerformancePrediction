#!/usr/bin/env python
from __future__ import annotations
import argparse
from pathlib import Path
import sys
import yaml
sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.preprocess import preprocess_dataset
from src.qmatrix import build_qmatrix, count_active_associations
from src.skca import build_candidates, accept_candidates, apply_selective_aggregation


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", default="toy")
    parser.add_argument("--out", default="outputs/skca")
    args = parser.parse_args()
    with open("config/skca_thresholds.yaml", "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    parts = preprocess_dataset(args.dataset)
    q = build_qmatrix(parts["all"])
    candidates = build_candidates(q, parts["train"], parts["valid"], cfg)
    accepted = accept_candidates(candidates, cfg)
    transformed = apply_selective_aggregation(q, accepted)
    out = Path(args.out) / args.dataset
    out.mkdir(parents=True, exist_ok=True)
    transformed.to_csv(out / "qmatrix_skca.csv", index=False)
    rows = [c.__dict__ | {"kcs": "|".join(c.kcs)} for c in candidates]
    import pandas as pd
    pd.DataFrame(rows).to_csv(out / "skca_candidates.csv", index=False)
    print({
        "candidate_count": len(candidates),
        "accepted_count": len(accepted),
        "active_before": count_active_associations(q),
        "active_after_skca": count_active_associations(transformed),
    })


if __name__ == "__main__":
    main()
