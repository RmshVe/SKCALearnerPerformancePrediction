# Table 4

| model                                                     | auc            | rmse           | nll            | runtime_s      | interpretation                              |
|:----------------------------------------------------------|:---------------|:---------------|:---------------|:---------------|:--------------------------------------------|
| Strongest classical KT baseline / Original representation | 0.763 ± 0.0131 | 0.432 ± 0.0017 | 0.555 ± 0.0028 | 0.596 ± 0.0363 | Efficient interpretable baseline            |
| Lightweight ML baseline                                   | 0.719 ± 0.0156 | 0.445 ± 0.0020 | 0.583 ± 0.0039 | 0.020 ± 0.0006 | Fast baseline with lower prediction quality |
| Attention-style KT baseline                               | 0.725 ± 0.0200 | 0.446 ± 0.0040 | 0.584 ± 0.0073 | 0.391 ± 0.1415 | Sequence-aware baseline with weaker result  |
| Full aggregation                                          | 0.761 ± 0.0136 | 0.434 ± 0.0017 | 0.558 ± 0.0028 | 0.599 ± 0.0320 | Maximum compression control                 |
| Random aggregation                                        | 0.760 ± 0.0117 | 0.433 ± 0.0016 | 0.557 ± 0.0025 | 0.586 ± 0.0170 | Uncontrolled aggregation control            |
| Proposed SKCA                                             | 0.766 ± 0.0135 | 0.432 ± 0.0017 | 0.553 ± 0.0028 | 0.586 ± 0.0081 | Best mean AUC and NLL                       |
