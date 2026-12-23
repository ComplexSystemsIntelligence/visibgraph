> Ferenczi, Kummer and Abonyi (2026) train a decision tree on the structural measures of SPC-labelled HVGs and the zone counts, and report an overall accuracy of about 85 % on their benchmark, with rule 1 the easiest class and…

Source: https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_07_reproduction.html

# Reproducing and extending the classification study

Ferenczi, Kummer and Abonyi (2026) train a decision tree on the structural measures of SPC-labelled HVGs and the zone counts, and report an overall accuracy of about 85 % on their benchmark, with rule 1 the easiest class and rules 2–3 and 3–4 the main confusions. The split ratio, the tree depth and the exact window protocol are not reported. This example evaluates two protocols on the regenerated benchmark, five classes (rules 0–4, both directions pooled), 70/30 stratified splits repeated with five seeds:

- **whole series** — features of the HVG of all 100 points;

- **event windows** — one window of 10 points per series containing the injected pattern (a random window for control series), as in the case study of the paper.

Six feature sets are compared: the eight structural measures of the paper alone, zone counts alone, both together (the paper’s set), and the label-aware representations of [`visibgraph.labelled.label_features()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_features.html#visibgraph.labelled.label_features) — the zone-aggregated visibility counts and the state-transition counts.

```Python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html#sklearn.ensemble.RandomForestClassifier)
from sklearn.metrics import [accuracy_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html#sklearn.metrics.accuracy_score), [confusion_matrix](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html#sklearn.metrics.confusion_matrix)
from sklearn.model_selection import [train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html#sklearn.model_selection.train_test_split)
from sklearn.tree import [DecisionTreeClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html#sklearn.tree.DecisionTreeClassifier)

import visibgraph as vg
from visibgraph.viz._style import BRAND_HEAT, [CATEGORICAL](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.CATEGORICAL.html#visibgraph.viz.CATEGORICAL), despine

```

## Features of both protocols

```Python
bench = [vg.datasets.load_six_sigma_benchmark](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_six_sigma_benchmark.html#visibgraph.datasets.load_six_sigma_benchmark)()
Z = bench.zones()
Xw, Zw, _ = bench.windows(width=10, random_state=0)
names = list(vg.SPC_ZONES.names)

def features(X, Z):
    rows = 
    for x, z in zip(X, Z):
        G = vg.hvg(x, labels=z, label_names=names)
        rows.append({**vg.graph_features(G, "paper"), **[vg.labelled.label_features](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_features.html#visibgraph.labelled.label_features)(G)})
    return [pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)(rows).fillna(0.0)

data = {"whole series": features(bench.X, Z), "event windows": features(Xw, Zw)}
y = bench.rule.astype(str)
sets = {
    "structure (paper)": list([vg.measures.PAPER_FEATURES](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.PAPER_FEATURES.html#visibgraph.measures.PAPER_FEATURES)),
    "zone counts": [f"count_{n}" for n in names],
    "structure + counts (paper)": list([vg.measures.PAPER_FEATURES](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.PAPER_FEATURES.html#visibgraph.measures.PAPER_FEATURES)) + [f"count_{n}" for n in names],
    "counts + zone visibility": [f"count_{n}" for n in names] + [c for c in data["whole series"] if c.startswith("vis_")],
    "counts + transitions": [f"count_{n}" for n in names] + [c for c in data["whole series"] if c.startswith("trans_")],
    "all": None,
}

```

## Repeated evaluation

```Python
rows = 
for proto, F in data.items():
    for sname, cols in sets.items():
        Xf = F if cols is None else F[cols]
        for model in ("decision tree", "random forest"):
            for seed in range(5):
                tr, te, ytr, yte = [train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html#sklearn.model_selection.train_test_split)(Xf, y, test_size=0.3, stratify=y, random_state=seed)
                clf = [DecisionTreeClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html#sklearn.tree.DecisionTreeClassifier)(random_state=seed) if model == "decision tree" else \
                    [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html#sklearn.ensemble.RandomForestClassifier)(n_estimators=200, random_state=seed, n_jobs=-1)
                rows.append({"protocol": proto, "features": sname, "model": model, "seed": seed,
                             "accuracy": [accuracy_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html#sklearn.metrics.accuracy_score)(yte, clf.fit(tr, ytr).predict(te))})
res = [pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)(rows)
summary = res.groupby(["protocol", "features", "model"], sort=False)["accuracy"].agg(["mean", "std"]).round(3)
print(summary)
engine = [np.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html#numpy.array)([vg.classify_we(bench.X[i], bench.baseline(i))[0] for i in range(len(bench))]).astype(str)
print("WE rule engine, whole series:", round([accuracy_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html#sklearn.metrics.accuracy_score)(y, engine), 3))
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(12, 4), sharey=True)
for ax, proto in zip(axes, data):
    sub = summary.loc[proto].reset_index()
    x = [np.arange](https://numpy.org/doc/stable/reference/generated/numpy.arange.html#numpy.arange)(len(sets))
    for q, model in enumerate(("decision tree", "random forest")):
        s = sub[sub.model == model]
        ax.bar(x + (q - 0.5) * 0.38, s["mean"], yerr=s["std"], width=0.38, color=[CATEGORICAL](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.CATEGORICAL.html#visibgraph.viz.CATEGORICAL)[q], label=model, capsize=2)
    ax.set_xticks(x, list(sets), rotation=30, ha="right", fontsize=8)
    ax.axhline(0.2, color="gray", lw=0.6, ls=":")
    ax.set_title(proto, fontsize=10, loc="left")
    despine(ax)
axes[0].set_ylabel("test accuracy (5 classes)")
axes[0].axhline([accuracy_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html#sklearn.metrics.accuracy_score)(y, engine), color="black", lw=0.8, ls="--", label="WE rule engine")
axes[0].legend(frameon=False, fontsize=8)
fig.tight_layout()

```

![whole series, event windows](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_07_reproduction_001.png)

```
                                                         mean    std
protocol      features                   model
whole series  structure (paper)          decision tree  0.205  0.012
                                         random forest  0.209  0.008
              zone counts                decision tree  0.451  0.015
                                         random forest  0.531  0.007
              structure + counts (paper) decision tree  0.407  0.008
                                         random forest  0.505  0.010
              counts + zone visibility   decision tree  0.425  0.004
                                         random forest  0.557  0.012
              counts + transitions       decision tree  0.433  0.021
                                         random forest  0.554  0.010
              all                        decision tree  0.445  0.019
                                         random forest  0.566  0.017
event windows structure (paper)          decision tree  0.226  0.012
                                         random forest  0.233  0.013
              zone counts                decision tree  0.786  0.007
                                         random forest  0.800  0.006
              structure + counts (paper) decision tree  0.754  0.008
                                         random forest  0.817  0.007
              counts + zone visibility   decision tree  0.802  0.006
                                         random forest  0.850  0.008
              counts + transitions       decision tree  0.776  0.009
                                         random forest  0.858  0.006
              all                        decision tree  0.794  0.012
                                         random forest  0.866  0.007
WE rule engine, whole series: 0.546

```

## Confusions of the best event-window model

```Python
F = data["event windows"]
tr, te, ytr, yte = [train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html#sklearn.model_selection.train_test_split)(F, y, test_size=0.3, stratify=y, random_state=0)
rf = [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html#sklearn.ensemble.RandomForestClassifier)(n_estimators=300, random_state=0, n_jobs=-1).fit(tr, ytr)
C = [confusion_matrix](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html#sklearn.metrics.confusion_matrix)(yte, rf.predict(te), labels=list("01234"))
imp = [pd.Series](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series)(rf.feature_importances_, index=F.columns).sort_values(ascending=False).head(12)
print(imp.round(3))
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(11, 4), gridspec_kw={"width_ratios": [1, 1.3]})
axes[0].imshow(C, cmap=BRAND_HEAT)
for a in range(5):
    for b in range(5):
        axes[0].text(b, a, C[a, b], ha="center", va="center", fontsize=8, color="white" if C[a, b] > C.max() / 2 else "black")
axes[0].set_xticks(range(5), ["control", "R1", "R2", "R3", "R4"])
axes[0].set_yticks(range(5), ["control", "R1", "R2", "R3", "R4"])
axes[0].set_xlabel("predicted")
axes[0].set_ylabel("true")
axes[0].set_title("Event windows, all features, random forest", fontsize=9, loc="left")
axes[1].barh(range(len(imp))[::-1], imp.to_numpy(), color=[CATEGORICAL](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.CATEGORICAL.html#visibgraph.viz.CATEGORICAL)[0])
axes[1].set_yticks(range(len(imp))[::-1], imp.index, fontsize=8)
axes[1].set_xlabel("impurity importance")
despine(axes[1])
axes[1].set_title("Most important features", fontsize=9, loc="left")
fig.tight_layout()

```

![Event windows, all features, random forest, Most important features](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_07_reproduction_002.png)

```
count_LCL     0.055
count_A-      0.043
count_UCL     0.036
vis_C-_C-     0.032
count_C+      0.029
vis_A+_A+     0.028
count_C-      0.028
count_A+      0.028
vis_C-_C+     0.026
vis_C+_UCL    0.025
vis_B+_UCL    0.022
vis_LCL_C+    0.022
dtype: float64

```

## Parameter study: window width

```Python
for w in (8, 10, 15, 20, 30):
    Xa, Za, _ = bench.windows(width=w, random_state=0)
    Fa = [pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)([[vg.labelled.label_features](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_features.html#visibgraph.labelled.label_features)(vg.hvg(x, labels=z, label_names=names)) for x, z in zip(Xa, Za)])
    tr, te, ytr, yte = [train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html#sklearn.model_selection.train_test_split)(Fa, y, test_size=0.3, stratify=y, random_state=0)
    acc = [accuracy_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html#sklearn.metrics.accuracy_score)(yte, [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html#sklearn.ensemble.RandomForestClassifier)(200, random_state=0, n_jobs=-1).fit(tr, ytr).predict(te))
    print(f"window {w:2d}: label-aware features, random forest accuracy {acc:.3f}")

```

```
window  8: label-aware features, random forest accuracy 0.911
window 10: label-aware features, random forest accuracy 0.862
window 15: label-aware features, random forest accuracy 0.793
window 20: label-aware features, random forest accuracy 0.749
window 30: label-aware features, random forest accuracy 0.678

```

**Total running time of the script:** (1 minutes 16.638 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
