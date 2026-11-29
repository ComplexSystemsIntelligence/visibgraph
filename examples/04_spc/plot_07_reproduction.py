"""
Reproducing and extending the classification study
==================================================

Ferenczi, Kummer and Abonyi (2026) train a decision tree on the structural
measures of SPC-labelled HVGs and the zone counts, and report an overall
accuracy of about 85 % on their benchmark, with rule 1 the easiest class and
rules 2–3 and 3–4 the main confusions. The split ratio, the tree depth and
the exact window protocol are not reported. This example evaluates two
protocols on the regenerated benchmark, five classes (rules 0–4, both
directions pooled), 70/30 stratified splits repeated with five seeds:

* **whole series** — features of the HVG of all 100 points;
* **event windows** — one window of 10 points per series containing the
  injected pattern (a random window for control series), as in the case study
  of the paper.

Six feature sets are compared: the eight structural measures of the paper
alone, zone counts alone, both together (the paper's set), and the label-aware
representations of :func:`visibgraph.labelled.label_features` — the zone-aggregated
visibility counts and the state-transition counts.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

import visibgraph as vg
from visibgraph.viz._style import BRAND_HEAT, CATEGORICAL, despine

# %%
# Features of both protocols
# --------------------------
# [snippet:features]
bench = vg.datasets.load_six_sigma_benchmark()
Z = bench.zones()
Xw, Zw, _ = bench.windows(width=10, random_state=0)
names = list(vg.SPC_ZONES.names)


def features(X, Z):
    rows = []
    for x, z in zip(X, Z):
        G = vg.hvg(x, labels=z, label_names=names)
        rows.append({**vg.graph_features(G, "paper"), **vg.labelled.label_features(G)})
    return pd.DataFrame(rows).fillna(0.0)


data = {"whole series": features(bench.X, Z), "event windows": features(Xw, Zw)}
y = bench.rule.astype(str)
# [/snippet:features]
sets = {
    "structure (paper)": list(vg.measures.PAPER_FEATURES),
    "zone counts": [f"count_{n}" for n in names],
    "structure + counts (paper)": list(vg.measures.PAPER_FEATURES) + [f"count_{n}" for n in names],
    "counts + zone visibility": [f"count_{n}" for n in names] + [c for c in data["whole series"] if c.startswith("vis_")],
    "counts + transitions": [f"count_{n}" for n in names] + [c for c in data["whole series"] if c.startswith("trans_")],
    "all": None,
}

# %%
# Repeated evaluation
# -------------------
# [snippet:evaluate]
rows = []
for proto, F in data.items():
    for sname, cols in sets.items():
        Xf = F if cols is None else F[cols]
        for model in ("decision tree", "random forest"):
            for seed in range(5):
                tr, te, ytr, yte = train_test_split(Xf, y, test_size=0.3, stratify=y, random_state=seed)
                clf = DecisionTreeClassifier(random_state=seed) if model == "decision tree" else \
                    RandomForestClassifier(n_estimators=200, random_state=seed, n_jobs=-1)
                rows.append({"protocol": proto, "features": sname, "model": model, "seed": seed,
                             "accuracy": accuracy_score(yte, clf.fit(tr, ytr).predict(te))})
res = pd.DataFrame(rows)
summary = res.groupby(["protocol", "features", "model"], sort=False)["accuracy"].agg(["mean", "std"]).round(3)
print(summary)
engine = np.array([vg.classify_we(bench.X[i], bench.baseline(i))[0] for i in range(len(bench))]).astype(str)
print("WE rule engine, whole series:", round(accuracy_score(y, engine), 3))
# [/snippet:evaluate]

fig, axes = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
for ax, proto in zip(axes, data):
    sub = summary.loc[proto].reset_index()
    x = np.arange(len(sets))
    for q, model in enumerate(("decision tree", "random forest")):
        s = sub[sub.model == model]
        ax.bar(x + (q - 0.5) * 0.38, s["mean"], yerr=s["std"], width=0.38, color=CATEGORICAL[q], label=model, capsize=2)
    ax.set_xticks(x, list(sets), rotation=30, ha="right", fontsize=8)
    ax.axhline(0.2, color="gray", lw=0.6, ls=":")
    ax.set_title(proto, fontsize=10, loc="left")
    despine(ax)
axes[0].set_ylabel("test accuracy (5 classes)")
axes[0].axhline(accuracy_score(y, engine), color="black", lw=0.8, ls="--", label="WE rule engine")
axes[0].legend(frameon=False, fontsize=8)
fig.tight_layout()

# %%
# Confusions of the best event-window model
# -----------------------------------------
F = data["event windows"]
tr, te, ytr, yte = train_test_split(F, y, test_size=0.3, stratify=y, random_state=0)
rf = RandomForestClassifier(n_estimators=300, random_state=0, n_jobs=-1).fit(tr, ytr)
C = confusion_matrix(yte, rf.predict(te), labels=list("01234"))
imp = pd.Series(rf.feature_importances_, index=F.columns).sort_values(ascending=False).head(12)
print(imp.round(3))
fig, axes = plt.subplots(1, 2, figsize=(11, 4), gridspec_kw={"width_ratios": [1, 1.3]})
axes[0].imshow(C, cmap=BRAND_HEAT)
for a in range(5):
    for b in range(5):
        axes[0].text(b, a, C[a, b], ha="center", va="center", fontsize=8, color="white" if C[a, b] > C.max() / 2 else "black")
axes[0].set_xticks(range(5), ["control", "R1", "R2", "R3", "R4"])
axes[0].set_yticks(range(5), ["control", "R1", "R2", "R3", "R4"])
axes[0].set_xlabel("predicted")
axes[0].set_ylabel("true")
axes[0].set_title("Event windows, all features, random forest", fontsize=9, loc="left")
axes[1].barh(range(len(imp))[::-1], imp.to_numpy(), color=CATEGORICAL[0])
axes[1].set_yticks(range(len(imp))[::-1], imp.index, fontsize=8)
axes[1].set_xlabel("impurity importance")
despine(axes[1])
axes[1].set_title("Most important features", fontsize=9, loc="left")
fig.tight_layout()

# %%
# Parameter study: window width
# -----------------------------
for w in (8, 10, 15, 20, 30):
    Xa, Za, _ = bench.windows(width=w, random_state=0)
    Fa = pd.DataFrame([vg.labelled.label_features(vg.hvg(x, labels=z, label_names=names)) for x, z in zip(Xa, Za)])
    tr, te, ytr, yte = train_test_split(Fa, y, test_size=0.3, stratify=y, random_state=0)
    acc = accuracy_score(yte, RandomForestClassifier(200, random_state=0, n_jobs=-1).fit(tr, ytr).predict(te))
    print(f"window {w:2d}: label-aware features, random forest accuracy {acc:.3f}")
