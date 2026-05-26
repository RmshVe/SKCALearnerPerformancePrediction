# SKCA Learner Performance Prediction Reproducibility Package

This repository contains the reproducibility package for the manuscript **"Selective Knowledge Component Aggregation for Efficient and Interpretable Learner Performance Prediction"**.

It includes preprocessing utilities, Q-matrix construction and transformation code, Selective Knowledge Component Aggregation (SKCA) candidate-generation logic, threshold/configuration files, random seeds, baseline settings, runtime-profiling scripts, statistical-summary scripts, and CSV outputs used to regenerate the manuscript tables.

## Important dataset note

The full benchmark datasets (`assist17`, `algebra05`, and `bridge06`) are **not redistributed** in this repository because they must be obtained from their original providers and may be subject to dataset-specific access terms. The repository provides:

- expected raw-data column formats,
- toy sample data for a runnable smoke test,
- preprocessing and Q-matrix scripts,
- SKCA transformation logic,
- configuration files and seeds,
- manuscript table outputs in CSV form,
- table-regeneration scripts.

After downloading the benchmark datasets, place them under:

```text
data/raw/assist17/
data/raw/algebra05/
data/raw/bridge06/
```

See `docs/dataset_access.md` and `data/README.md` for expected filenames and columns.

## Repository structure

```text
config/       Dataset paths, SKCA thresholds, seeds, and baseline parameters
src/          Reusable Python modules for preprocessing, Q-matrix construction, SKCA, baselines, metrics, statistics, and profiling
scripts/      Command-line entry points for preprocessing, SKCA transform, baselines, runtime profiling, statistics, and table regeneration
results/      CSV outputs corresponding to manuscript Tables 2, 4, 5, 6, and 7
docs/         Reproducibility protocol, dataset notes, table mapping, and reviewer-response mapping
data/sample/  Small toy data for smoke tests only
outputs/      Generated outputs when scripts are run locally
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Run a toy smoke test:

```bash
python scripts/run_preprocessing.py --dataset toy
python scripts/run_skca_transform.py --dataset toy
python scripts/run_baselines.py --dataset toy
python scripts/run_runtime_profile.py --dataset toy
python scripts/run_statistics.py
python scripts/regenerate_tables.py
```

The smoke test verifies that the pipeline can parse interactions, build a Q-matrix, generate candidate KC groups, apply SKCA-style selective aggregation, train lightweight baseline models, compute metrics, profile runtime stages, and regenerate table files.

## Manuscript table mapping

| Manuscript table | Repository file |
|---|---|
| Table 2 | `results/table2_representation_complexity.csv` |
| Table 4 | `results/table4_overall_performance.csv` |
| Table 5 | `results/table5_runtime_breakdown.csv` |
| Table 6 | `results/table6_ablation.csv` |
| Table 7 | `results/table7_statistical_summary.csv` |

Run:

```bash
python scripts/regenerate_tables.py
```

to regenerate Markdown table versions under `outputs/tables/` from the CSV files.

## Reproducibility scope

The included `results/` CSV files correspond to the manuscript-reported table outputs. The scripts provide the preprocessing, SKCA transformation, profiling, and table-regeneration workflow used for reproducibility. Full benchmark-dataset reruns require obtaining the original datasets and placing them under `data/raw/` according to `config/datasets.yaml`.

## Review response mapping

See `docs/reviewer_response_mapping.md` for a direct mapping from reviewer reproducibility requests to repository files.
