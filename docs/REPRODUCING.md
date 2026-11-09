# Reproducing the results

Hardware used: NVIDIA DGX node (H200 GPUs, shared), Intel Xeon Platinum 8480C, CUDA 12.4. Software versions are in `requirements.txt` and `environment/`.
Seeds 42, 43, 44. Validation share 15%; hybrid resampling: classes above 200,000 records are undersampled, classes below 50,000 are oversampled with SMOTE.

## Order

1. **Original pipeline notebooks** (revision and extra runs): *not in this repository yet*, see `notebooks/original_pipeline_MISSING/`. Their outputs are stored in `results/revision_runs/` and `results/extra_runs/`.
2. `notebooks/executed/01_...`: loads the raw CSVs (cached after the first load), audits duplicates, runs the pooled-split protocol (XGBoost, three arms, three seeds), confusion diagnostics for LightGBM and CatBoost, and SHAP faithfulness. Outputs: `results/pending_runs/`.
3. `notebooks/executed/02_...`: TabNet scaling mechanism test (standard / quantile / log transforms, with our settings and the printed base-paper settings) and the TabNet pooled-protocol comparison. The second-dataset section is off by default.
4. `notebooks/snippets/near_duplicates_and_feature_ablation_cells.py`: two cells appended to notebook 01 (near-duplicate overlap, feature-removal ablation).
5. `notebooks/not_yet_run/03_...`: data for Figures 5, 7, 8, 9, 10 and the missing ROC-AUC/PR-AUC columns. Resumable; about 1 to 2 hours.
6. `python tools/make_figures.py` for Figures 1, 6, 11, 12.

All notebooks cache work in `<DATA_DIR>/revision_runs_pending/` and resume after a kernel restart.

## Known differences to keep in mind

- Absolute scores differ from the first manuscript version because the earlier cleaning removed near-duplicates (about 37% of training and 45% of test records) whereas the verified pipeline removes exact duplicates only (0.07% and 0.13%).
- `results/revision_runs/SUMMARY_revision_runs.txt` is the final summary (`VIEWS_PLACEHOLDER=False`). An older copy that was inside the first results zip (dated 2026-10-30, `VIEWS_PLACEHOLDER=True`) is stale and was left out; do not use it.
