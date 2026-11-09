# ---- Cell A: near-duplicate overlap (2-dp rounding) between official train and test
ovc = np.isin(H2[TE_IDX], H2[TR_IDX])
print(f"test rows with a 2-dp near-duplicate in train: {100*ovc.mean():.2f}%  ({int(ovc.sum()):,} of {len(TE_IDX):,})")
rowsA = []
for tg in ("Category", "AttackType"):
    r, bst, _ = run_one(tg, TR_IDX, TE_IDX, 42)
    nc = len(CLASSES[tg]); p = predict_xgb(bst, X_ALL[TE_IDX], nc); y = LAB[tg][TE_IDX]
    for name, m in (("near-dup in train", ovc), ("no near-dup in train", ~ovc)):
        if m.sum() == 0: continue
        mt = metrics(y[m], p[m]); mt.update(target=tg, subset=name, n=int(m.sum())); rowsA.append(mt)
        print(tg, f"{name:22s} n={int(m.sum()):>9,}", {k: round(v, 4) for k, v in mt.items() if k in ('acc', 'bal_acc', 'macro_f1')})
pd.DataFrame(rowsA).to_csv(os.path.join(OUT, "near_duplicate_overlap.csv"), index=False)

# ---- Cell B: is IAT (or timing) a shortcut? drop feature groups, retrain native XGBoost, seed 42
def run_cols(target, cols, prep, seed=42):
    fit_idx, val_idx, Xf, yf = prep; nc = len(CLASSES[target])
    bst = fit_xgb(Xf[:, cols], yf, X_ALL[val_idx][:, cols], LAB[target][val_idx], nc, seed)
    p = predict_xgb(bst, X_ALL[TE_IDX][:, cols], nc)
    return metrics(LAB[target][TE_IDX], p)
fi = {f: i for i, f in enumerate(FEATS)}
groups = {"all 45": [], "drop IAT": ["IAT"], "drop IAT, Number, Rate": ["IAT", "Number", "Rate"],
          "drop IAT, Number, Rate, Srate, Drate, Duration": ["IAT", "Number", "Rate", "Srate", "Drate", "Duration"]}
rowsB = []
for tg in ("Category", "AttackType"):
    prep = prepare(tg, TR_IDX, 42)
    for name, drop in groups.items():
        cols = [i for f, i in fi.items() if f not in drop]
        r = run_cols(tg, cols, prep); r.update(target=tg, features=name, n_features=len(cols)); rowsB.append(r)
        print(f"{tg:10s} {name:48s} acc {r['acc']:.5f}  bal {r['bal_acc']:.4f}  mF1 {r['macro_f1']:.4f}")
pd.DataFrame(rowsB).to_csv(os.path.join(OUT, "feature_ablation.csv"), index=False)
