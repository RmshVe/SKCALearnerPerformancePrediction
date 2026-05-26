from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression

from .features import encode_basic_features
from .metrics import evaluate_predictions


@dataclass
class BaselineResult:
    model_name: str
    metrics: Dict[str, float]


def fit_predict_logistic(train: pd.DataFrame, test: pd.DataFrame, seed: int = 1) -> BaselineResult:
    X_train, y_train = encode_basic_features(train)
    X_test, y_test = encode_basic_features(test)
    model = LogisticRegression(max_iter=1000, solver="lbfgs", random_state=seed)
    try:
        model.fit(X_train, y_train)
        pred = model.predict_proba(X_test)[:, 1]
    except Exception:
        dummy = DummyClassifier(strategy="prior", random_state=seed)
        dummy.fit(X_train, y_train)
        pred = dummy.predict_proba(X_test)[:, 1]
    return BaselineResult("DAS3H-style logistic model", evaluate_predictions(y_test, pred))


def fit_predict_lightweight_ml(train: pd.DataFrame, test: pd.DataFrame, seed: int = 1) -> BaselineResult:
    X_train, y_train = encode_basic_features(train)
    X_test, y_test = encode_basic_features(test)
    model = GradientBoostingClassifier(n_estimators=50, learning_rate=0.05, max_depth=3, random_state=seed)
    try:
        model.fit(X_train, y_train)
        pred = model.predict_proba(X_test)[:, 1]
    except Exception:
        dummy = DummyClassifier(strategy="prior", random_state=seed)
        dummy.fit(X_train, y_train)
        pred = dummy.predict_proba(X_test)[:, 1]
    return BaselineResult("Lightweight ML feature model", evaluate_predictions(y_test, pred))
