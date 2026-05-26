# Reviewer-Response Mapping to Repository Files

## Reviewer 1 Comment 3: KC count inconsistency

Requested clarification of original KCs, composite groups, active associations, and representation reduction.

Addressed by:

- `results/table2_representation_complexity.csv`
- `src/qmatrix.py`
- `docs/table_mapping.md`

## Reviewer 1 Comment 4 / Reviewer 2 Comment 6: Ablation table inconsistency

Requested clarification that ablation timing is transformation-stage timing and not directly comparable with end-to-end tables.

Addressed by:

- `results/table6_ablation.csv`
- `scripts/run_ablation.py`
- `docs/table_mapping.md`

## Reviewer 1 Comment 5 / Reviewer 2 Comment 3: Runtime, dimensions, active associations, memory, and separate timing

Requested feature dimensions, active associations, memory usage, and preprocessing/training/inference time.

Addressed by:

- `results/table5_runtime_breakdown.csv`
- `src/runtime_profile.py`
- `scripts/run_runtime_profile.py`
- `config/runtime_profile_config.yaml`

## Reviewer 1 Comment 8: GitHub reproducibility package

Requested preprocessing scripts, Q-matrix transformation code, SKCA settings, splits, seeds, baselines, hyperparameters, and table regeneration.

Addressed by:

- `src/preprocess.py`
- `src/qmatrix.py`
- `src/skca.py`
- `src/features.py`
- `src/baselines.py`
- `config/datasets.yaml`
- `config/seeds.yaml`
- `config/skca_thresholds.yaml`
- `config/baseline_params.yaml`
- `scripts/regenerate_tables.py`

## Reviewer 2 Comment 1: SOTA claim scope

The manuscript narrows the claim to representation-level preprocessing for classical and feature-based learner prediction models, while recent graph/contrastive/LLM-assisted KT methods are discussed as related work and future integration directions.

Relevant repository files:

- `README.md`
- `docs/reproducibility_protocol.md`
- `config/baseline_params.yaml`

## Reviewer 2 Comment 2: Baseline reproducibility

Requested model identities, parameter settings, random seeds, dataset splits, preprocessing code, and per-model results.

Addressed by:

- `config/baseline_params.yaml`
- `config/seeds.yaml`
- `config/datasets.yaml`
- `src/baselines.py`
- `results/per_seed_results.csv`
- `results/table4_overall_performance.csv`

## Reviewer 2 Comment 4: Operational definition of SKCA

Requested candidate generation, thresholding, redundancy, validation sensitivity, and tie-breaking.

Addressed by:

- `src/skca.py`
- `config/skca_thresholds.yaml`
- `docs/reproducibility_protocol.md`

## Reviewer 2 Comment 5: Statistical evidence

Requested caution around three-seed statistical interpretation.

Addressed by:

- `src/statistics.py`
- `scripts/run_statistics.py`
- `results/per_seed_results.csv`
- `results/table7_statistical_summary.csv`

## Reviewer 2 Comment 7: Interpretability evidence

The manuscript includes traceable composite-KC examples. Repository support is provided through SKCA label-generation logic and sample Q-matrix transformations.

Addressed by:

- `src/skca.py`
- `data/sample/toy_qmatrix.csv`
- `scripts/run_skca_transform.py`
