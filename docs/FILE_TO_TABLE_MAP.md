# Which file feeds which table or figure (manuscript v5)

Table numbers are those of `paper/IoMT_QMV_Fusion_Journal_Paper_v5.docx`.

| Manuscript item | Source file(s) |
|---|---|
| Table 4 (class counts) | `results/revision_runs/class_counts_by_stage.csv` |
| Table 7 (TabNet settings) | base paper Section 4.2; notebook 02, `CFG_PAPER` and `CFG_RERUN` |
| Table 8 (tree benchmark) | `revision_runs/selection_test_summary.csv`, `selection_validation_ranking.csv` |
| Table 9 (all models, category) | `revision_runs/selection_test_summary.csv`, `fusion_test_summary.csv` |
| Table 10 (TabNet views, fusion) | `revision_runs/fusion_test_summary.csv`, `extra_runs/fusion_test_summary.csv` (Binary) |
| Table 11 (CV vs hold-out) | `extra_runs/cv_summary.csv`, `revision_runs/selection_test_summary.csv` |
| Table 12 (paired tests) | `revision_runs/fusion_paired_comparisons.csv`, `extra_runs/fusion_paired_comparisons.csv` (Binary) |
| Table 13 (view ablation) | `revision_runs/fusion_test_summary.csv`; XGBoost one-view rows pending (notebook 03) |
| Table 14 (TabNet settings ablation) | `revision_runs/quantile_ablation_summary.csv` |
| Table 15 (fusion ablation) | `revision_runs/fusion_test_summary.csv` |
| Table 16 (label granularity) | earlier pipeline, not reproduced (flagged in the manuscript) |
| Table 17, Figure 11 (protocols) | `pending_runs/pooled_protocol_results.csv`, `pooled_protocol_summary.csv` |
| Table 18, Figure 12 (published studies) | literature; `tools/make_figures.py` for the figure |
| Table 19 (mechanism test) | `transcribed_from_notebook_output/tabnet_scaling_ablation.csv` |
| Table 20 (paired macro-F1 deltas) | `revision_runs/fusion_paired_comparisons.csv` (seed 42), `fusion_test_raw.csv` |
| Table 21 (held-out captures) | `revision_runs/capture_holdout_summary.csv`, `capture_holdout_by_fold.csv` |
| Table 22 (cost) | `revision_runs/bench_latency_throughput.csv`, `bench_model_size.csv`, `bench_training_and_preprocessing_time.csv`, `fusion_runtime.csv` |
| Table 23 (peak memory) | `extra_runs/peak_memory.csv` (ignore the process-lifetime column) |
| Table 24 (SHAP deletion test) | `pending_runs/shap_faithfulness.csv`, `shap_top5_by_class.csv` |
| Table 25 (feature removal) | `transcribed_from_notebook_output/feature_ablation.csv` |
| Table 26 (false-alarm operating points) | `extra_runs/benign_false_alarm_diagnostic.csv`, `benign_misclassification_destinations.csv` |
| Section 3.4 (duplicates) | `pending_runs/duplicate_audit.csv`, `revision_runs/dup_*.csv` |
| Section 5.4 (tuning, failing classes) | `extra_runs/tuning_*.csv`, `pending_runs/confusion_failures_*.csv` |
| Section 5.10 (near-duplicates) | `transcribed_from_notebook_output/near_duplicate_overlap.csv` |
| Figures 1, 6, 11, 12 | `tools/make_figures.py` |
| Figures 5, 7, 8, 9, 10 | `notebooks/not_yet_run/03_figures_data...` (to be run) |
