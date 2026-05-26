# Dataset Access

The manuscript evaluates SKCA on the benchmark learner-interaction datasets `assist17`, `algebra05`, and `bridge06`.

The full datasets are not redistributed in this repository. Users should obtain the datasets from their original providers and follow the access/license conditions specified by those providers.

After downloading and converting the files into the expected format, place them as:

```text
data/raw/assist17/interactions.csv
data/raw/assist17/qmatrix.csv
data/raw/algebra05/interactions.csv
data/raw/algebra05/qmatrix.csv
data/raw/bridge06/interactions.csv
data/raw/bridge06/qmatrix.csv
```

Expected interaction columns:

| Column | Meaning |
|---|---|
| `learner_id` | learner/student identifier |
| `item_id` | item/problem identifier |
| `kc_list` | one or more KC labels separated by `|` |
| `correct` | binary correctness label, 0 or 1 |
| `timestamp` | timestamp or chronological sequence index |

Expected Q-matrix columns:

| Column | Meaning |
|---|---|
| `item_id` | item/problem identifier |
| `kc_list` | one or more KC labels separated by `|` |

The toy sample files under `data/sample/` are provided only to verify script execution and file format.
