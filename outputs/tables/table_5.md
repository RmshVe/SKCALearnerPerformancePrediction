# Table 5

| method                  |   active_associations |   feature_dim |   transform_preprocess_time_s |   training_time_s |   inference_time_s |   peak_memory_mb |   total_runtime_s |
|:------------------------|----------------------:|--------------:|------------------------------:|------------------:|-------------------:|-----------------:|------------------:|
| Original representation |                370899 |        370899 |                         0.041 |             0.482 |              0.073 |            142.6 |             0.596 |
| Full aggregation        |                305538 |        305538 |                         0.057 |             0.469 |              0.073 |            126.8 |             0.599 |
| Random aggregation      |                317630 |        317630 |                         0.045 |             0.469 |              0.072 |            129.4 |             0.586 |
| Proposed SKCA           |                314361 |        314361 |                         0.061 |             0.453 |              0.072 |            128.9 |             0.586 |
