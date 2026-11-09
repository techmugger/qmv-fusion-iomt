# QMV-Fusion: reproducibility and evaluation study on CICIoMT2024

Code, results and manuscript files for *QMV-Fusion: Quantile-Normalised Multi-View Learning for Leakage-Aware Intrusion Detection in the Internet of Medical Things*, a
reproduction and extension of the multi-view TabNet detector of Jeremiah et al. (Information Fusion 125, 2026, 103435) on the CICIoMT2024 benchmark.

> **Status: work in progress** (manuscript under revision). Some figures and the original pipeline notebooks are still being added; see [docs/PENDING_ITEMS.md](docs/PENDING_ITEMS.md).

## Main findings (manuscript v5)

- With standard scaling, the flow-view TabNet reaches only about 62% accuracy for six classes, also under the settings printed in the original description; quantile-normal scaling alone lifts it to about 99%. Logarithmic transforms do not reproduce the gain.
- XGBoost, selected on validation data, reaches 99.86%, 99.79% and 99.67% accuracy for 2, 6 and 19 classes (3 seeds, 1,603,701 test records).
- Fusion trained on a disjoint partition adds at most 0.2 accuracy points on the multi-class tasks, nothing on the binary task, lowers balanced accuracy, and costs about 88 times the single-record CPU latency.
- Exact train/test overlap is 0.012% of the test records. A random pooled split raises macro-F1 by up to 4.1 points while accuracy moves by about 0.1 point.
- XGBoost depends strongly on the inter-arrival time feature (IAT); its SHAP explanations pass a deletion test.

## Repository layout

| Folder | Content |
|---|---|
| `notebooks/executed/` | Notebooks that were run on the DGX, with their outputs (duplicate audit, pooled protocol, SHAP, TabNet scaling test) |
| `notebooks/not_yet_run/` | `03_figures_data...`: produces the data for Figures 5, 7, 8, 9, 10 (not run yet) |
| `notebooks/snippets/` | Cells for the near-duplicate overlap and the feature-removal ablation |
| `notebooks/original_pipeline_MISSING/` | Placeholder: the original revision and extra-runs notebooks still have to be copied from the DGX |
| `results/revision_runs/` | Validation-only selection, fusion, paired tests, ablations, leave-capture-out, cost benchmark |
| `results/extra_runs/` | False-alarm diagnostic, cross-validation, peak memory, Binary fusion, tuning |
| `results/pending_runs/` | Duplicate audit, pooled-split protocol, confusion diagnostics, SHAP |
| `results/transcribed_from_notebook_output/` | Small tables transcribed from notebook output (see its README) |
| `paper/` | Manuscript v4 (original) and v5, the reviewer comments, regenerated figures |
| `tools/` | `make_figures.py` (Figures 1, 6, 11, 12 from the stored results) |
| `docs/` | File-to-table map, how to reproduce, pending items, change log, hand-off brief |
| `environment/` | Software and hardware record of the runs |

[docs/FILE_TO_TABLE_MAP.md](docs/FILE_TO_TABLE_MAP.md) lists which result file feeds which table or figure of the manuscript.

## Data

The CICIoMT2024 dataset is **not** included. Download it from the Canadian Institute for Cybersecurity page,
<https://www.unb.ca/cic/datasets/iomt-dataset-2024.html>, check its terms of use, and place the Wi-Fi/MQTT CSV files (`*_train.pcap.csv`, `*_test.pcap.csv`) in a folder of your choice.
The notebooks read the folder from the `QMV_DATA_DIR` environment variable (default: the path used on the DGX). Please cite Dadkhah et al., *CICIoMT2024: A benchmark dataset for multi-protocol security assessment in IoMT*, Internet of Things 28 (2024) 101351.

## Reproducing

See [docs/REPRODUCING.md](docs/REPRODUCING.md). In short:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt            # install the CUDA build of torch from the PyTorch index
export QMV_DATA_DIR=/path/to/CICIoMT2024    # folder with the *_train.pcap.csv / *_test.pcap.csv files
jupyter lab                                 # run the notebooks in notebooks/ in the order given in docs/REPRODUCING.md
python tools/make_figures.py                # regenerates Figures 1, 6, 11, 12 in paper/figures/
```

## Licence and citation

Code: MIT (placeholder, confirm before publishing; see `LICENSE`). `CITATION.cff` contains placeholders for the authors and the repository URL. The manuscript files in `paper/` are drafts and are not licensed for reuse.
