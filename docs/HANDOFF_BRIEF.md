# QMV-Fusion project — handoff brief for the new chat

Paste or upload this whole file at the start of the new chat. It is written so the new assistant needs nothing else to understand the project, but it should still ask the user for the files listed in Section 2.

## 0. Instructions to the new assistant

- Read this file fully before answering. Do not re-derive results; use the numbers in Section 6 and ask for files if more precision is needed.
- Working style the user wants: complete copy-paste Jupyter cells (only Jupyter is available, on a shared DGX node), all errors fixed in one pass, plain-language explanations, very short on time.
- Never invent citations, reported results from other papers, repository URLs, or author details. Mark anything unverifiable as **[AUTHOR]**.
- The honest scientific position is that fusion does **not** beat a well-trained XGBoost on this benchmark. Do not write claims stronger than the verified results (Section 6). Any new method-level claim must beat XGBoost under the same paired protocol.
- The user will rewrite prose in their own voice, run an institutional plagiarism checker, and include a generative-AI declaration.

## 1. Project and user context

- User: MTech Cybersecurity student (SASTRA), CSE background, no hardware experience. Works on a DGX node (kernel `my_iomt_venv`), Jupyter Notebook only.
- Goal: publish in an **SCI- or Scopus-indexed journal**. The paper is a major-revision resubmission (15 reviewer comments plus a numerical-consistency table). The user said everything must be resolved and the paper rewritten and submitted within about 4 days (counted from about 29 Oct 2026).
- Paper: a reproducibility and ablation study of Jeremiah et al. (Information Fusion 125, 2026), a multi-view TabNet stacking detector for IoMT intrusion detection on CICIoMT2024. Current framing: "reproducibility and evaluation study"; proposed framework name **QMV-Fusion** (per-view quantile-normalised TabNets + XGBoost on all 45 features + meta-MLP). Working title in the draft: "Reproducibility and Evaluation of Multi-View Intrusion Detection for the Internet of Medical Things: Quantile-Normalised TabNet Fusion versus Gradient-Boosted Trees on CICIoMT2024".
- Format target (Word): single column; title 16 pt; section headings bold 12 pt; text 11 pt; tables/captions 10 pt; numbered equations; three-line tables; abstract, highlights, introduction with limitations, year-wise related work tables, dataset, proposed solution, experimental analysis.
- Earlier plans that are **dropped**: CTGAN resampling, embedding stream, agentic AI, Bluetooth (raw .pcap only, no CSV features). Federated learning (base paper Table 5, K=3/5/10) was never reproduced.

## 2. Files the user must upload to the new chat

1. `QMV_Fusion-review.docx` — the 15 reviewer comments (this brief only summarises them).
2. The original manuscript `IoMT_QMV_Fusion_Journal_Paper_v4.docx` — **never seen by the previous assistant**; the revised draft was written from scratch.
3. The base paper PDF (Jeremiah et al.).
4. `extra_results.zip` and `SUMMARY_EXTRA.txt` from `revision_runs_extra` (results of the extra-runs notebook; see Section 7).
5. Export of the two Claude documents in Section 3 (Word or PDF), since the new chat may not open the links.

## 3. Deliverables already produced (this chat)

| Item | What it is |
|---|---|
| `QMV_Fusion_Revision_Reruns.ipynb` | Main rerun notebook. Finished. Real packet/flow lists inserted. Outputs in `.../CICIOMT2024/revision_runs/`. |
| `QMV_Fusion_Extra_Runs.ipynb` | Second notebook for the open items (A–E in Section 7). User is running it; outputs go to `.../revision_runs_extra/`. |
| Claude Doc: "QMV-Fusion — Response to Reviewers (Draft 1)" | Point-by-point response letter for all 15 comments + numbers table. https://claude.ai/artifact/CVy3tdi1gTbzinAgZWzksX |
| Claude Doc: "Revised manuscript — Multi-view IoMT intrusion detection (full draft)" | Full revised manuscript (Abstract through Appendix B). Related work is a skeleton with `[CITE]`. https://claude.ai/artifact/Hizmc1ibeXaWntJQ3ySw8p |

## 4. Environment and code facts (for writing more cells)

- Data folder (flat): `/nfsshare/users/MTDA02/Data_Analytics_Project/CICIOMT2024` (51 train + 20 test CSVs named `<Attack>_train.pcap.csv` / `<Attack>_test.pcap.csv`; numbered train files for TCP_IP DoS/DDoS, e.g. `TCP_IP-DDoS-ICMP1`). Raw `.pcap` Bluetooth/power files are ignored.
- Kernel first cell sets OPENBLAS/OMP/MKL/NUMEXPR threads to 8 (earlier crashes from oversubscription). Keep `n_jobs` small.
- Labels: Binary (Benign=0, Attack=1); Category (6: Benign, DDoS, DoS, MQTT, Recon, Spoofing); AttackType (19 = Benign + 18 techniques). `MQTT-DDoS-Publish_Flood` has **no test file**, so AttackType macro-F1 uses the 18 classes present in test.
- Views (24/21, from the base-paper pipeline notebook; the paper says 25/20): Packet = Header_Length, Protocol Type, fin/syn/rst/psh/ack/ece/cwr_flag_number, HTTP, HTTPS, DNS, Telnet, SMTP, SSH, IRC, TCP, UDP, DHCP, ARP, ICMP, IGMP, IPv, LLC. Flow = Duration, Rate, Srate, Drate, ack/syn/fin/rst_count, Tot sum, Min, Max, AVG, Std, Tot size, IAT, Number, Magnitue, Radius, Covariance, Variance, Weight.
- Notebook variables/functions: `TR`, `TE` (cleaned DataFrames incl. hash `h`, `attack`, `file`), `XTR`, `XTE`, `Y`/`YT` (dicts of int labels per target), `CLASSES`, `FEATS`, `PK_IDX`, `FL_IDX`, `RAW` (hash/label frames before cleaning), `split_train_val`, `hybrid_resample`, `fit_xgb`, `proba_xgb`, `fit_tree`, `eval_metrics`, `paired_bootstrap`, `holm`, `per_class_table`, `tn_run`, `run_fusion`, `fusion_tables`. Caches: `loaded_full.pkl`, `fusion_cache/`, `selection_preds/`, `views_signature.txt` (changing the view lists clears dependent results).
- Partitions: cleaned train → 85% fit / 15% validation (tree selection); for stacking 60% base / 15% early-stopping / 25% meta; hybrid resampling cap 200,000, SMOTE target 50,000 (inherited, untuned); quantile transform fitted on the **unresampled** base partition. Seeds 42, 43, 44.
- **TabNet and tree settings were set by the previous assistant, not taken from the user's original tuned config.** TabNet: n_d=n_a=16, 3 steps, gamma 1.3, 2 shared + 2 independent, sparsemax, lambda_sparse 1e-4, Adam lr 0.02, StepLR (×0.5 every 10 epochs), batch 8192, virtual batch 512, ≤40 epochs, patience 8, balanced-accuracy stopping. "Paper optimiser" ablation arm: same Adam, no scheduler, batch 2048. XGBoost: depth 8, eta 0.2, subsample/colsample 0.8, ≤300 rounds, early stopping 20. RF 100 trees. CatBoost 300 iterations, depth 8, lr 0.15. LightGBM 300 trees, 63 leaves, lr 0.1 (plus a class-weight-balanced variant). Meta-MLP (64, 32) with early stopping. Because of this, absolute scores differ slightly from the user's earlier paper (XGBoost accuracy now 99.86/99.79/99.67 for Binary/Category/AttackType versus 99.74/99.68/99.44 quoted before).
- Known pitfalls: relative `DATA_DIR` fails (use the absolute path); a CUDA "unknown error" in TabNet came from the post-fit feature-importance step, now disabled (`compute_importance=False`), and requires a kernel restart; `pytorch_tabnet` has no `__version__` (versions now read via importlib.metadata); XGBoost must be saved/loaded via `Booster` + `DMatrix`.

## 5. The 15 reviewer comments and status

(The user must upload the docx for exact wording.)

| # | Topic | Status |
|---|---|---|
| 1 | Novelty/contribution unclear | Reframed as reproducibility and evaluation study; comparison table in letter. Needs final numbers from extra runs. |
| 2 | Model selection used test set | Fixed: validation-only selection, frozen file, test read once. |
| 3 | Quantile normalisation 65.6%→99.1% | Fixed: controlled ablation (see Section 6). **Unverified**: where the 65.6%/99.1% originally came from, and the claim that the base pipeline uses a standard scaler — both need checking in the user's old notebooks. |
| 4 | Leakage/duplicates | Done: overlap audit and global-dedup sensitivity. Pooled-then-split (base paper Algorithm 1) test still **pending**. |
| 5 | Meta-learner trained on seen data | Fixed: separate base/early-stop/meta partitions; legacy vs corrected compared. |
| 6 | Resampling/protocol | Done: class counts per stage, strategy comparison, cap/target sweep, per-class metrics, operating points. Binary-vs-Category false-alarm gap under diagnosis (extra notebook A). |
| 7 | Generalisation | Leave-one-capture-out done; no second dataset (needs a sentence or an added dataset). |
| 8 | Consistent comparison protocol | Done with 3 seeds; LightGBM/CatBoost instability reported; tuning in extra notebook E. |
| 9 | Statistics | Paired bootstrap + McNemar with Holm, per test record. |
| 10 | Practical justification | Done: fusion does not help rare classes consistently; cost numbers. |
| 11 | Computational benchmark | Done (CPU/GPU); **peak memory invalid**, remeasured in extra notebook C. |
| 12 | Feature views | Mapping table and view contribution reported. |
| 13 | Related work / citations | **Not done.** Needs the user's original text; every cited value must be verified. |
| 14 | Reproducibility/code | **Not done.** Needs a real repository URL. |
| 15 | Limitations | Written in the draft, tied to claims; cross-validation scope open. |
| — | Numerical-consistency table | Responses drafted; CV metrics, repository and author fields open. |

## 6. Verified results (reference sheet)

**Data.** Raw train 7,160,831 → cleaned 7,155,712; raw test 1,605,766 → 1,603,701. 45 features. Category train counts after cleaning: DDoS 4,779,187; DoS 1,805,529; MQTT 262,938; Recon 99,279; Benign 192,732; Spoofing 16,047. Test: Spoofing 1,744; Benign 37,607.

**Duplicates (comment 4).** Vectors in both partitions: 357 test rows (0.022%) raw → 195 vectors (0.012% of test, 0.003% of train) after cleaning; zero label conflicts. Cleaning removes 5,119 train and 2,065 test rows; dropping overlap from train removes 5,314. Removing overlap from train changes XGBoost accuracy 0.99672→0.99686 (AttackType), 0.99791→0.99798 (Category). Accuracy on the 195 overlapping rows 99.83% / 100%. Random validation AttackType acc 0.99778, macro-F1 0.952 vs native test 0.99672 / 0.929 (gap is capture shift, not leakage).

**Tree models, native test, 3 seeds (accuracy / balanced acc / macro-F1; † selected on validation).**
Binary: XGBoost 0.9986/0.9989/0.9856; LightGBM† 0.9986/0.9959/0.9850; LightGBM-balanced† 0.9986/0.9957/0.9847; RF 0.9982/0.9991/0.9809; CatBoost 0.9981/0.9990/0.9803. (Validation macro-F1: LightGBM 0.98825, LightGBM-balanced 0.98816, XGBoost 0.98785 — the two selected are near-duplicates.)
Category: RF† 0.9980/0.9673/0.9385; XGBoost† 0.9979/0.9582/0.9373; LightGBM 0.9977/0.9540/0.9347; LightGBM-bal 0.9974/0.9598/0.9192; CatBoost 0.9503/0.9277/0.9162.
AttackType: XGBoost† 0.9967/0.9284/0.9285; RF† 0.9968/0.9254/0.9251; CatBoost 0.9586±0.0312/0.9012/0.8794; LightGBM 0.9137/0.8810/0.8529; LightGBM-bal 0.9131/0.8872/0.8468. LightGBM AttackType validation accuracy 0.998 vs test 0.914; CatBoost Category 0.9986 vs 0.950. **Cause of the drop is untested** (do not call it "capture shift" until per-class checks exist).

**Quantile ablation (Category, 3 seeds, accuracy / macro-F1).** Flow: paper-optimiser standard 0.593/0.684; paper-opt quantile-normal 0.993/0.877; tuned raw 0.614/0.680; standard 0.623/0.682; quantile-normal 0.992/0.867; quantile-uniform 0.993/0.854. All 45: standard 0.636/0.705; quantile-normal 0.992/0.863; quantile-uniform 0.992/0.846. Packet: standard 0.588/0.562; quantile-normal 0.680/0.599; quantile-uniform 0.552±0.218/0.526. Quantile gain on flow +0.34 to +0.39 accuracy in every seed; optimiser setting irrelevant. XGBoost invariant to raw/standard/quantile (flow 0.9944–0.9958; all 0.9949–0.9964). Label-shuffle control: chance-level macro-F1 0.09–0.29. Packet view alone: XGBoost ≈72%, flow ≈99.5%.

**Fusion (3 seeds; accuracy / balanced acc / macro-F1; XGBoost trained on the 60% base partition).**
Category: XGBoost 0.99767/0.9458/0.9307; XGBoost (base+meta data) 0.99752/0.9568/0.9378; TabNet flow 0.99508/0.9613/0.8867; TabNet packet 0.71153/0.7546/0.6606; Fusion2 corrected 0.99656/0.9514/0.9240; Hybrid3 corrected 0.99786/0.9440/0.9352; Hybrid3 legacy 0.99786/0.9451/0.9339.
AttackType: XGBoost 0.99565/0.9200/0.9208; XGBoost (base+meta) 0.99644/0.9286/0.9262; TabNet flow 0.99384/0.9115/0.8592; TabNet packet 0.75864/0.6637/0.6020; Fusion2 corrected 0.99614/0.9015/0.9087; Hybrid3 corrected 0.99694/0.9127/0.9252.
Paired differences, Hybrid3 corrected minus XGBoost (pp, seeds 42/43/44): Category accuracy +0.016/+0.011/+0.032, macro-F1 +0.05/+0.51/+0.76, balanced accuracy −0.23/−0.24/−0.07; AttackType accuracy +0.089/+0.195/+0.102, macro-F1 +0.43/+0.35/+0.57, balanced accuracy −0.65/−0.89/−0.64. Versus XGBoost with the same total data: accuracy −0.006 to +0.063 (Category), −0.005 to +0.085 (AttackType); balanced accuracy lower by 1.1–2.2 pp. Corrected vs legacy meta-learner: ≤0.02 accuracy pp and ≤0.7 macro-F1 pp, mixed signs.
Per-class (Category seed 42 recall): Spoofing XGBoost 0.741, Hybrid3 0.725, Fusion2 0.808. AttackType: ARP-Spoofing 0.618 vs 0.616; Recon-VulScan 0.367 vs 0.349; Recon-OS_Scan 0.816 → 0.699; Recon-Port_Scan 0.964 → 0.990.

**Resampling (XGBoost, 2 seeds).** AttackType acc/macro-F1/bal: none 0.99574/0.897/0.886; class weighting 0.99598/0.921/0.922; hybrid 0.99653/0.929/0.928. Category: none 0.99791/0.937/0.954; class weighting 0.99784/0.939/0.971; hybrid 0.99796/0.939/0.960. Cap/target sweep (Category, one seed): macro-F1 0.920 (cap 100k) to 0.957 (target 25k); paper setting 0.941.

**Operating points.** Binary XGBoost: 1/37,607 benign flagged at 0.5 (FPR 0.003%), TPR 99.86%; TPR 99.92% at FPR ≤1%, 99.90% at ≤0.1%. Category (Section 3 run, 85% split): benign recall 0.9809 (1.9% of benign → attack class). Note: Table 8 of the draft shows benign recall 0.977 from the fusion-pipeline XGBoost (60% partition) — **different model; label clearly**. Gap between Binary and Category false alarms unexplained until extra notebook A.

**Leave-one-capture-out (XGBoost seed 42; held-out mean / worst fold / native test).** DDoS-ICMP 0.9991/0.9969/0.9973; DDoS-SYN 0.9992/0.9982/0.9993; DDoS-TCP 0.9678/0.8729/0.9992; DDoS-UDP 0.9993/0.9965/0.9994; DoS-ICMP 0.9987/0.9984/0.9965; DoS-SYN 0.9950/0.9821/0.9995; DoS-TCP 0.9991/0.9987/0.9998; DoS-UDP 0.9985/0.9953/0.9995; Category DDoS 0.9688/0.7545/0.9994; Category DoS 0.9991/0.9980/0.9985. 0% held-out vector overlap with remaining train.

**Cost (Category, seed 42, shared node, load ≈5–7).** Single-record latency: XGBoost 0.129 ms (1 thread) / 0.136 ms (8 threads); fusion CPU 11.97 ms (1 thread) / 12.03 ms (8 threads); fusion GPU 59.99 ms. **Ratios: 88× (8 threads), 93× (1 thread), 442× (GPU) — the earlier "about 85×" was a rounding of 12.0/0.14; use "about 88–93×".** Throughput at batch 16,384: XGBoost 273k rows/s (8 thr) / 71k (1 thr); fusion CPU 37k (8) / 33k (1); fusion GPU 19k. Fusion stage breakdown at batch 1 (CPU): preprocessing 6.95–7.08 ms (pipeline stage timing, includes column slicing and float32 casting), TabNet packet 2.2 ms, flow 2.0 ms, XGBoost 0.58 ms, meta-MLP 0.2 ms. The standalone quantile-transform benchmark rows give 3.09 + 2.81 = 5.9 ms; both are real, from different measurements — cite the stage timing and say so. GPU TabNet calls ≈26.7 ms each at batch 1. Training time: fusion ≈9–10 min (Category), 23–36 min (AttackType); each TabNet 3.1–6.6 min (Category). Model sizes: XGBoost 8–10 MB, RF 205 MB, CatBoost 4.4 MB, LightGBM 3.2 MB, TabNet 0.1 MB each. GPU peak allocation for fusion 67–99 MB. **CPU memory numbers from the first benchmark are invalid (≈0 or negative) — do not use.**

## 7. Pending work (in priority order)

1. **Extra-runs notebook results** (user is running `QMV_Fusion_Extra_Runs.ipynb`): A benign false-alarm diagnostic (models M1–M5, explains Binary 0.003% vs Category 1.9%); B 5-fold CV for XGBoost and RF on all three tasks with accuracy, balanced accuracy, macro-F1, MCC; C proper peak-memory measurement per fresh process; D QMV-Fusion on the Binary task (3 seeds); E LightGBM and CatBoost tuning with validation-only selection frozen before test, plus per-class recall to find which classes collapse. Fold results into the manuscript (Tables 2, 6, 9/10, CV), response letter, and the numerical-consistency table.
2. **Pooled-then-split leakage test** reproducing base-paper Algorithm 1 (pool all CSVs, random stratified split) for XGBoost (and TabNet if time), compared with the native split. This is the strongest missing experiment and directly supports the paper's central claim.
3. **Verify two unchecked statements** in the user's old notebooks: (a) the origin of the 65.6% vs 99.1% figures (same test records or not) — the letter currently says "different runs", unverified; (b) that the base pipeline applies a standard scaler before TabNet (`CICIoMT2024_Base_Paper_Pipeline_Executed.ipynb`).
4. **Novelty options (honest ranking):** (A) leakage quantification + capture-aware protocol (duplicate audit, leave-capture-out, paired stats) as a reusable IoMT evaluation protocol — mostly done; (B) SHAP on XGBoost with LLM incident reports and an automatic faithfulness check (names the predicted class and ≥3 of the top-5 SHAP features); prompts exported as JSON and generated on the user's laptop because the DGX has no internet — moderate effort; (C) federated XGBoost with non-IID Dirichlet (α=0.5) shards, K=3/5/10, probability averaging — largest effort, least necessary (otherwise state Table 5 was not reproduced). Recommend A + B. Do not claim method novelty unless it beats XGBoost under the paired protocol. Journal choice: pick venues whose scope accepts benchmark/reproducibility/negative-result papers; check each scope statement.
5. **Comments 13–15:** related-work text with verified citations (year-wise ML/DL tables), repository with a real URL, limitations tied to claims, declarations (data/code availability, contributions, funding, competing interests, GenAI use), author details.
6. **Figures and tables:** Figure 1 (data-flow of the three disjoint partitions), environment/versions table from `environment.json`, view-contribution comparisons (TabNet flow vs Hybrid3 and Fusion2 vs TabNet flow with paired bootstrap, computable from the cached variant predictions in `fusion_cache/preds/*_variants.npz`).
7. **Final consistency pass:** one results file as the source of every number in abstract, highlights, tables, conclusion.

## 8. Corrections still to apply to the existing drafts

Manuscript draft and response letter:
- Replace "about 85 times" with "about 88–93 times (single-record CPU latency, 8 and 1 threads)" in the abstract, highlights, Section 8, conclusion, and letter Comments 1 and 10.
- Section 6.7 and letter Comment 10: preprocessing "about 7 ms" comes from the pipeline stage timing (6.95–7.08 ms); the standalone quantile-transform benchmark gives 5.9 ms. State the source.
- Section 6.1/4.4: say explicitly that the two Binary models selected on validation (LightGBM and LightGBM-balanced) are near-duplicates (validation macro-F1 0.98825 vs 0.98816), so the "two best" are not two distinct models; XGBoost is a close third (0.98785).
- Section 6.1 and Section 7: change "unstable under capture shift" to "large validation-to-test gap, cause not established", until per-class diagnostics (extra notebook E) are in.
- Section 6.6: label the 98.09% benign recall (Section 3 XGBoost, 85% split) and the 0.977 in Table 8 (fusion-pipeline XGBoost, 60% partition) as different models.
- Letter, training time for fusion: "9–10 min (Category), 23–36 min (AttackType)", not "8–13 min".
- Letter, Comment 7 table: "all other DoS/DDoS techniques" row should read mean recall ≥ 0.9985 and worst fold ≥ 0.9953 (use the manuscript's Table 11).
- Letter, Comment 3: the sentence saying the 65.6% and 99.1% "came from different runs" is unverified — rewrite after checking the old notebooks.
- Both documents: tuned TabNet / XGBoost settings are the previous assistant's, not the user's original; state which configuration each table uses.
- Peak memory: remove all CPU RSS-delta numbers; use extra notebook C.

## 9. Open decisions for the user

1. Restate every baseline from the single new pipeline (recommended) or keep the paper's original configurations.
2. Which novelty to add: A only, A + B (recommended), or A + B + C.
3. Whether to tune LightGBM/CatBoost (extra notebook E does this) or keep them labelled as untuned.
4. Target journal and its scope; whether the XGBoost-as-default recommendation stays in the abstract (the data support it).
