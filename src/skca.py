from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from typing import Dict, Iterable, List, Sequence, Tuple

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score
from sklearn.linear_model import LogisticRegression

from .qmatrix import split_kcs


@dataclass(frozen=True)
class CandidateGroup:
    kcs: Tuple[str, ...]
    support: int
    cooccurrence: float
    redundancy: float
    sensitivity: float
    score: float


def generate_candidate_groups(qmatrix: pd.DataFrame, kc_col: str = "kc_list", min_size: int = 2) -> Dict[Tuple[str, ...], int]:
    """Generate candidate KC groups from item rows containing more than one KC."""
    counts: Dict[Tuple[str, ...], int] = {}
    for value in qmatrix[kc_col]:
        kcs = split_kcs(value)
        if len(kcs) >= min_size:
            key = tuple(sorted(kcs))
            counts[key] = counts.get(key, 0) + 1
    return counts


def compute_cooccurrence(support: int, total_multi_kc_items: int) -> float:
    return float(support / total_multi_kc_items) if total_multi_kc_items else 0.0


def compute_redundancy(interactions: pd.DataFrame, candidate: Sequence[str], kc_col: str = "kc_list", correct_col: str = "correct") -> float:
    """Estimate redundancy using similarity of learner-response correctness patterns.

    This implementation computes per-KC mean correctness over interactions containing the KC and returns
    one minus the average absolute difference among candidate KC means.
    """
    means = []
    for kc in candidate:
        mask = interactions[kc_col].astype(str).str.contains(kc, regex=False)
        if mask.any():
            means.append(float(interactions.loc[mask, correct_col].mean()))
    if len(means) < 2:
        return 0.0
    diffs = [abs(a - b) for a, b in combinations(means, 2)]
    return float(max(0.0, 1.0 - np.mean(diffs)))


def _simple_auc(interactions: pd.DataFrame, kc_col: str = "kc_list", correct_col: str = "correct") -> float:
    if len(interactions[correct_col].unique()) < 2:
        return 0.5
    # Simple proxy score: historical KC mean correctness per row.
    kc_means = {}
    for kc in sorted({kc for value in interactions[kc_col] for kc in split_kcs(value)}):
        mask = interactions[kc_col].astype(str).str.contains(kc, regex=False)
        kc_means[kc] = float(interactions.loc[mask, correct_col].mean()) if mask.any() else 0.5
    scores = []
    for value in interactions[kc_col]:
        vals = [kc_means.get(kc, 0.5) for kc in split_kcs(value)]
        scores.append(float(np.mean(vals)) if vals else 0.5)
    return float(roc_auc_score(interactions[correct_col], scores))


def replace_candidate_in_interactions(interactions: pd.DataFrame, candidate: Sequence[str], kc_col: str = "kc_list") -> pd.DataFrame:
    candidate = tuple(sorted(candidate))
    label = "KCAGG_" + "_".join(candidate)
    out = interactions.copy()
    new_values = []
    for value in out[kc_col]:
        kcs = split_kcs(value)
        if tuple(sorted(kcs)) == candidate:
            new_values.append(label)
        else:
            new_values.append(value)
    out[kc_col] = new_values
    return out


def compute_validation_sensitivity(valid: pd.DataFrame, candidate: Sequence[str], kc_col: str = "kc_list", correct_col: str = "correct") -> float:
    """Validation sensitivity as AUC drop after temporary candidate aggregation."""
    original_auc = _simple_auc(valid, kc_col, correct_col)
    transformed = replace_candidate_in_interactions(valid, candidate, kc_col)
    transformed_auc = _simple_auc(transformed, kc_col, correct_col)
    return float(max(0.0, original_auc - transformed_auc))


def score_candidate(freq: float, redundancy: float, sensitivity: float, weights: dict) -> float:
    return (
        float(weights.get("alpha_frequency", 0.4)) * freq
        + float(weights.get("beta_redundancy", 0.4)) * redundancy
        - float(weights.get("gamma_sensitivity", 0.2)) * sensitivity
    )


def build_candidates(qmatrix: pd.DataFrame, train: pd.DataFrame, valid: pd.DataFrame, cfg: dict) -> List[CandidateGroup]:
    counts = generate_candidate_groups(qmatrix)
    total_multi = sum(1 for value in qmatrix["kc_list"] if len(split_kcs(value)) > 1)
    weights = cfg["skca"].get("aggregation_score_weights", {})
    candidates = []
    for group, support in counts.items():
        co = compute_cooccurrence(support, total_multi)
        red = compute_redundancy(train, group)
        sens = compute_validation_sensitivity(valid, group)
        sc = score_candidate(co, red, sens, weights)
        candidates.append(CandidateGroup(group, support, co, red, sens, sc))
    return candidates


def accept_candidates(candidates: List[CandidateGroup], cfg: dict) -> List[CandidateGroup]:
    s = cfg["skca"]
    accepted = []
    used_kcs = set()
    for c in sorted(candidates, key=lambda x: x.score, reverse=True):
        if c.support < s.get("min_support", 2):
            continue
        if c.cooccurrence < s.get("min_cooccurrence", 0.05):
            continue
        if c.redundancy < s.get("min_redundancy", 0.70):
            continue
        if c.sensitivity > s.get("max_validation_auc_drop", 0.002):
            continue
        if any(k in used_kcs for k in c.kcs):
            continue
        accepted.append(c)
        used_kcs.update(c.kcs)
    return accepted


def apply_selective_aggregation(qmatrix: pd.DataFrame, accepted: Sequence[CandidateGroup], kc_col: str = "kc_list") -> pd.DataFrame:
    accepted_map = {tuple(sorted(c.kcs)): "KCAGG_" + "_".join(c.kcs) for c in accepted}
    out = qmatrix.copy()
    new_values = []
    for value in out[kc_col]:
        key = tuple(sorted(split_kcs(value)))
        new_values.append(accepted_map.get(key, value))
    out[kc_col] = new_values
    return out
