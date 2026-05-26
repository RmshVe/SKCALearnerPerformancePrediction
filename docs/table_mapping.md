# Manuscript Table Mapping

| Manuscript table | Repository file | Purpose |
|---|---|---|
| Table 2 | `results/table2_representation_complexity.csv` | Dataset statistics, composite KC groups, and active item-skill associations |
| Table 4 | `results/table4_overall_performance.csv` | Overall repeated-run performance comparison |
| Table 5 | `results/table5_runtime_breakdown.csv` | Active associations, feature dimension, preprocessing/training/inference time, memory, total runtime |
| Table 6 | `results/table6_ablation.csv` | Component-level SKCA transformation ablation |
| Table 7 | `results/table7_statistical_summary.csv` | Repeated-run statistical summary |

Run:

```bash
python scripts/regenerate_tables.py
```

to create Markdown versions under `outputs/tables/`.
