"""
Comparing series through their graphs
=====================================

Two series can be compared through their visibility graphs, independently of
their length, level and scale: by the Jensen–Shannon divergence of their degree
distributions, of their motif profiles, or both. The distance matrix of the six
classic control chart patterns (normal, cyclic, trends, shifts) shows which
patterns a graph distinguishes; a multidimensional scaling map places the series
in the plane.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph.viz._style import BRAND_HEAT, CATEGORICAL, clean

# %%
# Distance matrix of control chart patterns
# -----------------------------------------
# [snippet:distance]
X, labels = vg.datasets.control_chart_patterns(n_per_class=25, length=120, random_state=0)
D = vg.measures.distance_matrix(X, kind="nvg", method="degree+motif")
# [/snippet:distance]
from sklearn.manifold import MDS  # noqa: E402

import inspect  # noqa: E402

# scikit-learn >= 1.7 names the option ``metric="precomputed"`` (``dissimilarity`` was removed in 1.8)
_mds_kw = ({"metric": "precomputed"} if "metric_mds" in inspect.signature(MDS).parameters
           else {"dissimilarity": "precomputed"})
Y = MDS(n_components=2, random_state=0, n_init=4, **_mds_kw).fit_transform(D)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))
axes[0].imshow(D, cmap=BRAND_HEAT)
classes = list(dict.fromkeys(labels))
ticks = [labels.tolist().index(c) + 12 for c in classes]
axes[0].set_xticks(ticks, classes, rotation=45, fontsize=7)
axes[0].set_yticks(ticks, classes, fontsize=7)
axes[0].set_title("NVG distance (degree + motif JSD)", fontsize=10, loc="left")
for c, col in zip(classes, CATEGORICAL):
    m = labels == c
    axes[1].scatter(Y[m, 0], Y[m, 1], s=18, color=col, label=c)
axes[1].legend(frameon=False, fontsize=8, loc="best")
clean(axes[1])
axes[1].set_title("MDS map of the series", fontsize=10, loc="left")
fig.tight_layout()

# %%
# Parameter study: which distance separates the classes
# -----------------------------------------------------
# Leave-one-out 1-nearest-neighbour accuracy of three graph distances.
for kind in ("hvg", "nvg"):
    for method in ("degree", "motif", "degree+motif"):
        Dm = vg.measures.distance_matrix(X, kind=kind, method=method)
        np.fill_diagonal(Dm, np.inf)
        acc = np.mean(labels[Dm.argmin(1)] == labels)
        print(f"{kind} {method:13s} 1-NN accuracy {acc:.2f}")
