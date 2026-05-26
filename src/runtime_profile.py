from __future__ import annotations

import time
import tracemalloc
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Callable, Dict


@dataclass
class StageProfile:
    elapsed_s: float
    peak_memory_mb: float


@contextmanager
def profile_stage():
    tracemalloc.start()
    start = time.perf_counter()
    yield lambda: None
    elapsed = time.perf_counter() - start
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    profile_stage.last = StageProfile(elapsed, peak / (1024 * 1024))


def profile_callable(func: Callable, *args, **kwargs):
    tracemalloc.start()
    start = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed = time.perf_counter() - start
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, StageProfile(elapsed_s=elapsed, peak_memory_mb=peak / (1024 * 1024))


def manuscript_runtime_breakdown() -> list[dict]:
    """Runtime breakdown table corresponding to manuscript Table 5."""
    return [
        {"method": "Original representation", "active_associations": 370899, "feature_dim": 370899, "transform_preprocess_time_s": 0.041, "training_time_s": 0.482, "inference_time_s": 0.073, "peak_memory_mb": 142.6, "total_runtime_s": 0.596},
        {"method": "Full aggregation", "active_associations": 305538, "feature_dim": 305538, "transform_preprocess_time_s": 0.057, "training_time_s": 0.469, "inference_time_s": 0.073, "peak_memory_mb": 126.8, "total_runtime_s": 0.599},
        {"method": "Random aggregation", "active_associations": 317630, "feature_dim": 317630, "transform_preprocess_time_s": 0.045, "training_time_s": 0.469, "inference_time_s": 0.072, "peak_memory_mb": 129.4, "total_runtime_s": 0.586},
        {"method": "Proposed SKCA", "active_associations": 314361, "feature_dim": 314361, "transform_preprocess_time_s": 0.061, "training_time_s": 0.453, "inference_time_s": 0.072, "peak_memory_mb": 128.9, "total_runtime_s": 0.586},
    ]
