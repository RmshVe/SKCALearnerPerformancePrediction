from __future__ import annotations

from collections import Counter
from typing import Iterable, List

import pandas as pd


def split_kcs(kc_list: str) -> List[str]:
    return [p.strip() for p in str(kc_list).split("|") if p.strip()]


def build_qmatrix(interactions: pd.DataFrame, item_col: str = "item_id", kc_col: str = "kc_list") -> pd.DataFrame:
    rows = []
    for item, group in interactions.groupby(item_col):
        all_kcs = []
        for value in group[kc_col].dropna().unique():
            all_kcs.extend(split_kcs(value))
        kcs = sorted(dict.fromkeys(all_kcs))
        rows.append({"item_id": item, "kc_list": "|".join(kcs)})
    return pd.DataFrame(rows).sort_values("item_id").reset_index(drop=True)


def count_active_associations(qmatrix: pd.DataFrame, kc_col: str = "kc_list") -> int:
    return int(sum(len(split_kcs(v)) for v in qmatrix[kc_col]))


def count_unique_kcs(qmatrix: pd.DataFrame, kc_col: str = "kc_list") -> int:
    kcs = set()
    for value in qmatrix[kc_col]:
        kcs.update(split_kcs(value))
    return len(kcs)


def full_aggregation(qmatrix: pd.DataFrame, kc_col: str = "kc_list") -> pd.DataFrame:
    out = qmatrix.copy()
    new_values = []
    for value in out[kc_col]:
        kcs = split_kcs(value)
        if len(kcs) > 1:
            new_values.append("KCAGG_" + "_".join(kcs))
        else:
            new_values.append(value)
    out[kc_col] = new_values
    return out


def composite_group_count(qmatrix: pd.DataFrame, kc_col: str = "kc_list") -> int:
    return sum(1 for value in qmatrix[kc_col] if len(split_kcs(value)) > 1)


def representation_stats(qmatrix: pd.DataFrame, dataset: str = "dataset") -> dict:
    full = full_aggregation(qmatrix)
    before = count_active_associations(qmatrix)
    after = count_active_associations(full)
    return {
        "dataset": dataset,
        "items": len(qmatrix),
        "original_kcs": count_unique_kcs(qmatrix),
        "composite_kc_groups": composite_group_count(qmatrix),
        "active_associations_before": before,
        "active_associations_after_full_agg": after,
        "full_agg_reduction_pct": round(((before - after) / before) * 100, 2) if before else 0.0,
    }
