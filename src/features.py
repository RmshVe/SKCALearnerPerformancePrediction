from __future__ import annotations

import pandas as pd
from sklearn.preprocessing import LabelEncoder


def add_history_features(df: pd.DataFrame, learner_col: str = "learner_id", correct_col: str = "correct") -> pd.DataFrame:
    out = df.copy().reset_index(drop=True)
    success, failure, attempt = [], [], []
    stats = {}
    for _, row in out.iterrows():
        learner = row[learner_col]
        s, f = stats.get(learner, (0, 0))
        success.append(s)
        failure.append(f)
        attempt.append(s + f)
        if int(row[correct_col]) == 1:
            s += 1
        else:
            f += 1
        stats[learner] = (s, f)
    out["success_count"] = success
    out["failure_count"] = failure
    out["attempt_count"] = attempt
    out["temporal_counter"] = attempt
    return out


def encode_basic_features(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    out = add_history_features(df)
    for col in ["learner_id", "item_id", "kc_list"]:
        enc = LabelEncoder()
        out[f"{col}_encoded"] = enc.fit_transform(out[col].astype(str))
    X = out[[
        "learner_id_encoded",
        "item_id_encoded",
        "kc_list_encoded",
        "success_count",
        "failure_count",
        "attempt_count",
        "temporal_counter",
    ]]
    y = out["correct"].astype(int)
    return X, y
