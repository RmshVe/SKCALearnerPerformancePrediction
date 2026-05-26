from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Tuple

import pandas as pd
import yaml


@dataclass
class DatasetConfig:
    name: str
    interactions_path: Path
    qmatrix_path: Path
    learner_col: str = "learner_id"
    item_col: str = "item_id"
    kc_col: str = "kc_list"
    correct_col: str = "correct"
    time_col: str = "timestamp"


def load_yaml(path: str | Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def get_dataset_config(name: str, config_path: str | Path = "config/datasets.yaml") -> DatasetConfig:
    cfg = load_yaml(config_path)
    if name not in cfg["datasets"]:
        raise ValueError(f"Unknown dataset '{name}'. Available: {list(cfg['datasets'])}")
    d = cfg["datasets"][name]
    return DatasetConfig(
        name=name,
        interactions_path=Path(d["interactions_path"]),
        qmatrix_path=Path(d["qmatrix_path"]),
        learner_col=d.get("learner_col", "learner_id"),
        item_col=d.get("item_col", "item_id"),
        kc_col=d.get("kc_col", "kc_list"),
        correct_col=d.get("correct_col", "correct"),
        time_col=d.get("time_col", "timestamp"),
    )


def normalize_kc_list(value: object) -> str:
    if pd.isna(value):
        return ""
    parts = [p.strip() for p in str(value).replace(";", "|").replace(",", "|").split("|")]
    parts = [p for p in parts if p]
    return "|".join(sorted(dict.fromkeys(parts)))


def load_interactions(config: DatasetConfig) -> pd.DataFrame:
    if not config.interactions_path.exists():
        raise FileNotFoundError(f"Missing interactions file: {config.interactions_path}")
    df = pd.read_csv(config.interactions_path)
    required = [config.learner_col, config.item_col, config.kc_col, config.correct_col]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns in interactions: {missing}")
    df = df.dropna(subset=required).copy()
    df[config.kc_col] = df[config.kc_col].map(normalize_kc_list)
    df = df[df[config.kc_col] != ""].copy()
    df[config.correct_col] = df[config.correct_col].astype(int)
    if config.time_col in df.columns:
        df = df.sort_values([config.learner_col, config.time_col]).reset_index(drop=True)
    else:
        df = df.sort_values([config.learner_col]).reset_index(drop=True)
    return df


def chronological_split(
    df: pd.DataFrame,
    learner_col: str = "learner_id",
    train_frac: float = 0.70,
    val_frac: float = 0.10,
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Learner-level chronological train/validation/test split."""
    train_parts, val_parts, test_parts = [], [], []
    for _, g in df.groupby(learner_col, sort=False):
        n = len(g)
        train_end = max(1, int(n * train_frac))
        val_end = max(train_end, int(n * (train_frac + val_frac)))
        if n >= 3:
            val_end = min(max(train_end + 1, val_end), n - 1)
        train_parts.append(g.iloc[:train_end])
        val_parts.append(g.iloc[train_end:val_end])
        test_parts.append(g.iloc[val_end:])
    return (
        pd.concat(train_parts).reset_index(drop=True),
        pd.concat(val_parts).reset_index(drop=True),
        pd.concat(test_parts).reset_index(drop=True),
    )


def preprocess_dataset(name: str, config_path: str | Path = "config/datasets.yaml") -> Dict[str, pd.DataFrame]:
    config = get_dataset_config(name, config_path)
    df = load_interactions(config)
    train, valid, test = chronological_split(df, config.learner_col)
    return {"all": df, "train": train, "valid": valid, "test": test}
