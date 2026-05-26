# Dataset Access and Expected Format

The full `assist17`, `algebra05`, and `bridge06` benchmark datasets are not redistributed in this repository because they are publicly available through their original providers and may be subject to dataset-specific access terms.

After downloading the datasets, place them as:

```text
data/raw/assist17/interactions.csv
data/raw/assist17/qmatrix.csv
data/raw/algebra05/interactions.csv
data/raw/algebra05/qmatrix.csv
data/raw/bridge06/interactions.csv
data/raw/bridge06/qmatrix.csv
```

Expected `interactions.csv` columns:

- `learner_id`
- `item_id`
- `kc_list` with multiple KCs separated by `|`, for example `KC_12|KC_18`
- `correct` using 0/1 labels
- `timestamp` or monotonically increasing sequence value

Expected `qmatrix.csv` columns:

- `item_id`
- `kc_list` with multiple KCs separated by `|`

A small toy example is included under `data/sample/` only to validate that the scripts run and the repository structure is complete.
