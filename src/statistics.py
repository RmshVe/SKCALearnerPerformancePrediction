from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats


def mean_sd(values):
    arr = np.asarray(values, dtype=float)
    return float(np.mean(arr)), float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0


def confidence_interval(values, confidence: float = 0.95):
    arr = np.asarray(values, dtype=float)
    if len(arr) < 2:
        return float(arr.mean()), float(arr.mean())
    mean = arr.mean()
    sem = stats.sem(arr)
    margin = sem * stats.t.ppf((1 + confidence) / 2, len(arr) - 1)
    return float(mean - margin), float(mean + margin)


def paired_t_test(baseline_values, skca_values):
    baseline = np.asarray(baseline_values, dtype=float)
    skca = np.asarray(skca_values, dtype=float)
    if len(baseline) != len(skca) or len(baseline) < 2:
        return float("nan")
    return float(stats.ttest_rel(baseline, skca).pvalue)


def cohens_d_paired(baseline_values, skca_values):
    diff = np.asarray(skca_values, dtype=float) - np.asarray(baseline_values, dtype=float)
    sd = diff.std(ddof=1)
    if sd == 0:
        return 0.0
    return float(diff.mean() / sd)


def benjamini_hochberg(p_values):
    p = np.asarray(p_values, dtype=float)
    n = len(p)
    order = np.argsort(p)
    adjusted = np.empty(n, dtype=float)
    prev = 1.0
    for rank, idx in enumerate(order[::-1], start=1):
        true_rank = n - rank + 1
        val = min(prev, p[idx] * n / true_rank)
        adjusted[idx] = val
        prev = val
    return adjusted.tolist()
