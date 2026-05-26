# Reproducibility Protocol

This package follows the manuscript protocol:

1. Load learner interactions and item-KC mappings.
2. Remove rows with missing learner, item, correctness, or KC fields.
3. Normalize KC lists and construct the item-skill matrix.
4. Sort each learner's interactions chronologically.
5. Split into train, validation, and test partitions without test-set leakage.
6. Generate SKCA candidate groups from multi-KC item rows.
7. Compute support, co-occurrence, redundancy, and validation sensitivity.
8. Score candidates and apply overlap resolution.
9. Construct transformed features.
10. Train representative baselines using fixed seeds.
11. Compute AUC, RMSE, NLL, runtime, and statistical summaries.
12. Regenerate manuscript tables from CSV outputs.

## Fixed seeds

The repeated-run protocol uses seeds `1`, `2`, and `3`, specified in `config/seeds.yaml`.

## Thresholds

SKCA threshold settings are specified in `config/skca_thresholds.yaml`.

## Baseline settings

Baseline model settings are specified in `config/baseline_params.yaml`.

## Runtime scope

Runtime profiling includes representation transformation/preprocessing, model training, and prediction generation. Dataset download and one-time file extraction are excluded.
