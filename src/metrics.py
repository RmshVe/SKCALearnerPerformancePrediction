from __future__ import annotations

import numpy as np
from sklearn.metrics import log_loss, mean_squared_error, roc_auc_score
import math


def evaluate_predictions(y_true, y_score) -> dict:
    y_true = np.asarray(y_true).astype(int)
    y_score = np.clip(np.asarray(y_score).astype(float), 1e-6, 1 - 1e-6)
    auc = roc_auc_score(y_true, y_score) if len(np.unique(y_true)) > 1 else 0.5
    rmse = math.sqrt(mean_squared_error(y_true, y_score))
    nll = log_loss(y_true, y_score, labels=[0, 1])
    return {"AUC": float(auc), "RMSE": float(rmse), "NLL": float(nll)}
