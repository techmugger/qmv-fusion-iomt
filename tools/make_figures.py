"""Regenerates Figures 1, 6, 11 and 12 of the manuscript from the stored results (run from the repository root: python tools/make_figures.py)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd, numpy as np
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 9})
GRAY, MAROON, TEAL, LGRAY = "#5b6770", "#7b1e2f", "#2c6e73", "#9aa5ad"
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
OUT = str(ROOT / "paper" / "figures")
import os; os.makedirs(OUT, exist_ok=True)

# ---------------- Figure 11: protocols ----------------
r = pd.read_csv(str(ROOT / "results/pending_runs/pooled_protocol_results.csv"))
g = r.groupby(["target", "arm"])[["acc", "macro_f1"]].mean()
fig, axes = plt.subplots(1, 2, figsize=(8.125, 3.23), dpi=200, sharey=True)
arms = ["native", "pooled_dedup", "pooled_keep"]
labs = ["Native files", "Pooled,\nde-duplicated", "Pooled,\nduplicates kept"]
for ax, (tg, title) in zip(axes, [("Category", "Category (6 classes)"), ("AttackType", "Attack type (19 classes)")]):
    acc = [100 * g.loc[(tg, a), "acc"] for a in arms]; f1 = [100 * g.loc[(tg, a), "macro_f1"] for a in arms]
    x = np.arange(3); w = 0.36
    b1 = ax.bar(x - w / 2, acc, w, color=GRAY, label="Accuracy"); b2 = ax.bar(x + w / 2, f1, w, color=MAROON, label="Macro-F1 (x100)")
    for b, v in list(zip(b1, acc)) + list(zip(b2, f1)):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.15, f"{v:.2f}", ha="center", va="bottom", fontsize=6.5)
    ax.set_xticks(x); ax.set_xticklabels(labs, fontsize=7.5); ax.set_ylim(80, 101.5); ax.set_title(title, fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Score (axis starts at 80)")
axes[0].legend(loc="lower right", fontsize=7, frameon=False)
fig.tight_layout(); fig.savefig(f"{OUT}/fig11.png"); plt.close(fig)

# ---------------- Figure 6: all models, category ----------------
sel = pd.read_csv(str(ROOT / "results/revision_runs/selection_test_summary.csv")); sel = sel[sel.target == "Category"].set_index("model")
fus = pd.read_csv(str(ROOT / "results/revision_runs/fusion_test_summary.csv")); fus = fus[fus.target == "Category"].set_index("model")
rows = [("XGBoost", sel.loc["XGBoost"]), ("Random Forest", sel.loc["RandomForest"]), ("LightGBM", sel.loc["LightGBM"]),
        ("CatBoost", sel.loc["CatBoost"]), ("Hybrid (XGB + TabNets), corrected", fus.loc["Hybrid3_corrected"]),
        ("TabNet+MLP, corrected", fus.loc["Fusion2_corrected"]), ("TabNet flow", fus.loc["TabNet_flow"]),
        ("TabNet packet", fus.loc["TabNet_packet"])]
vals = [(n, 100 * s.acc_mean, 100 * s.macro_f1_mean) for n, s in rows] + [("TabNet flow, printed settings (1 seed)", 62.24, 71.43)]
fig, ax = plt.subplots(figsize=(8.325, 3.73), dpi=200)
y = np.arange(len(vals))[::-1]; h = 0.38
for yi, (n, a, f) in zip(y, vals):
    ax.barh(yi + h / 2, a, h, color=GRAY); ax.barh(yi - h / 2, f, h, color=MAROON)
    ax.text(a + 0.3, yi + h / 2, f"{a:.2f}", va="center", fontsize=6.5); ax.text(f + 0.3, yi - h / 2, f"{f:.2f}", va="center", fontsize=6.5)
ax.set_yticks(y); ax.set_yticklabels([v[0] for v in vals], fontsize=7.5); ax.set_xlim(55, 103)
ax.set_xlabel("Score (axis starts at 55)"); ax.spines[["top", "right"]].set_visible(False)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=GRAY, label="Accuracy"), Patch(color=MAROON, label="Macro-F1 (x100)")], loc="lower right", fontsize=7, frameon=False)
fig.tight_layout(); fig.savefig(f"{OUT}/fig6.png"); plt.close(fig)

# ---------------- Figure 12: published studies ----------------
items = [("Dadkhah et al. 2024, RF (19)", 73.00, LGRAY), ("Hossain et al. 2024, MultiD-CNN (6)", 98.11, LGRAY),
         ("Akar et al. 2025, LSTM (19)", 98.00, LGRAY), ("Naeem et al. 2024, deep ensemble (6)", 99.00, LGRAY),
         ("Mohammadi et al. 2024, CNN (2/6/19)", 99.00, LGRAY), ("Yacoubi et al. 2025, tree ensemble (6)", 99.39, LGRAY),
         ("Ali et al. 2025, ViT (2)", 99.50, LGRAY), ("Hernandez-Jaimes et al. 2024, RF (2)", 99.44, LGRAY),
         ("Jeremiah et al. 2026, TabNet+MLP (reported)", 99.40, GRAY),
         ("This work: TabNet+MLP, tuned (19)", 99.61, MAROON), ("This work: TabNet+MLP, tuned (6)", 99.66, MAROON),
         ("This work: XGBoost (19)", 99.67, TEAL), ("This work: XGBoost (6)", 99.79, TEAL)]
items = sorted(items[:8], key=lambda t: t[1]) + items[8:]
fig, ax = plt.subplots(figsize=(8.355, 3.83), dpi=200)
y = np.arange(len(items))[::-1]
for yi, (n, v, c) in zip(y, items):
    ax.barh(yi, v, 0.85, color=c); ax.text(v + 0.2, yi, f"{v:.2f}", va="center", fontsize=7)
ax.set_yticks(y); ax.set_yticklabels([i[0] for i in items], fontsize=7.5); ax.set_xlim(60, 101.5)
ax.set_xlabel("Reported accuracy (%)  (axis starts at 60; number of classes in brackets)"); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/fig12.png"); plt.close(fig)
from PIL import Image
for n in (6, 11, 12):
    print(n, Image.open(f"{OUT}/fig{n}.png").size)

# ---------------- Figure 1: class distributions (verified counts) ----------------
cats = ["Benign", "DDoS", "DoS", "MQTT", "Recon", "Spoofing"]
before = [192732, 4779187, 1805529, 262938, 99279, 16047]; test = [37607, 1066762, 416676, 55299, 25613, 1744]; after = [163822, 200000, 200000, 200000, 84387, 50000]
fig, axes = plt.subplots(1, 3, figsize=(8.3, 2.8), dpi=200, sharey=True)
for ax, vals, col, title in zip(axes, (before, test, after), (GRAY, TEAL, MAROON), ("Training part, before resampling", "Test set (not resampled)", "Training part, after hybrid resampling")):
    ax.bar(range(6), vals, color=col); ax.set_yscale("log"); ax.set_ylim(1e3, 1e7); ax.set_xticks(range(6)); ax.set_xticklabels(cats, rotation=55, ha="right", fontsize=7)
    ax.set_title(title, fontsize=8); ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Records (log scale)")
fig.tight_layout(); fig.savefig(f"{OUT}/fig1.png"); plt.close(fig)
print(1, Image.open(f"{OUT}/fig1.png").size)
