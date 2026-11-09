# Pending items

- [ ] Copy the original revision-pipeline and extra-runs notebooks from the DGX into `notebooks/original_pipeline_MISSING/` (then rename the folder).
- [ ] Run `notebooks/not_yet_run/03_figures_data...`, then replace Figures 5, 7, 8, 9, 10 in the manuscript and fill the ROC-AUC/PR-AUC columns.
- [ ] Copy the original `near_duplicate_overlap.csv`, `feature_ablation.csv`, `tabnet_scaling_ablation.csv`, `tabnet_protocol.csv` from `revision_runs_pending/` over the transcribed versions.
- [ ] Check whether row A5 of the first manuscript's ablation (balanced-accuracy stopping only) is a genuine separate run (its numbers equal row A1).
- [ ] Confirm the exact rule the first version used to remove near-duplicates.
- [ ] Confirm that the cross-validation folds were drawn from the cleaned training partition only and how resampling was applied inside each fold.
- [ ] Related work (reviewer Comment 13): verify every cited result against the original paper.
- [ ] Optional: repeat the key comparisons on a second IoMT dataset (section 7 of notebook 02).
- [ ] Author names, affiliations, funding, ethics and competing-interest statements; repository URL and licence.
- [ ] Response letter to the reviewers is kept outside the repository (Claude Doc); export it to `paper/` when final.
- [ ] Before making the repository public: remove DGX account names from notebook paths if wanted, and decide whether the `paper/` folder stays.
