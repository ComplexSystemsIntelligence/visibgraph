"""
Comparing the segmentation methods
==================================

Twenty random series of four standardized regimes (drawn from noise, AR(1),
anti-correlated AR(1), logistic and Hénon maps, a noisy cycle, fractional
noise; 200–400 points each) are segmented by four methods:

* PELT on HVG window features;
* peaks of the NVG degree-divergence profile;
* the optimal contiguous modularity segmentation of the NVG with the span null
  model, :math:`K` chosen by the surrogate stopping rule;
* Louvain communities of the NVG, cut wherever the label changes.

The scores are the F1 measure of the change points (tolerance 25 samples) and
the covering of the true segmentation.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.signal import find_peaks

import visibgraph as vg
from visibgraph.viz._style import CATEGORICAL, despine

# %%
# Twenty test series
# ------------------
# [snippet:compare]
regimes = ["noise", "ar", "antiar", "chaos", "henon", "periodic", "fgn"]
rng = np.random.default_rng(0)
cols = ["average_degree", "average_clustering", "assortativity", "lambda", "mean_span", "irreversibility"]
rows = []
for rep in range(20):
    kinds = list(rng.choice(regimes, 4, replace=False))
    lengths = list(rng.integers(200, 401, 4))
    y, true = vg.datasets.regime_switching(lengths, kinds, random_state=rep)
    n = len(y)
    wf = vg.window_features(y, width=50, step=5, features="all", align="center")
    b_pelt = [int(wf["time"].iloc[r]) for r in vg.pelt(wf[cols], min_size=6)]
    prof = vg.divergence_profile(y, width=60, kind="nvg")
    b_div = [int(prof.index[p]) for p in find_peaks(prof.to_numpy(), distance=60, prominence=0.05)[0]]
    G = vg.nvg(y)
    b_dp = vg.modularity_segmentation(G, "auto", max_segments=10, min_size=30, surrogate="shuffle").boundaries
    b_lv = vg.segment.community_segmentation(G, "louvain", random_state=rep)["boundaries"]
    for name, b in (("PELT on HVG features", b_pelt), ("NVG divergence peaks", b_div),
                    ("contiguous modularity (DP)", b_dp), ("Louvain communities", b_lv)):
        s = vg.segmentation_scores(true, b, n, margin=25)
        rows.append({"method": name, "series": rep, "n_bkps": len(b), **s})
res = pd.DataFrame(rows)
print(res.groupby("method", sort=False)[["f1", "covering", "n_bkps"]].agg(["mean", "std"]).round(2))
# [/snippet:compare]
fig, axes = plt.subplots(1, 2, figsize=(11, 3.6))
methods = list(dict.fromkeys(res["method"]))
for ax, metric in zip(axes, ("f1", "covering")):
    data = [res.loc[res.method == m, metric] for m in methods]
    bp = ax.boxplot(data, patch_artist=True, widths=0.55)
    for patch, c in zip(bp["boxes"], CATEGORICAL):
        patch.set_facecolor(c)
        patch.set_alpha(0.6)
    short = {"PELT on HVG features": "PELT on\nHVG features", "NVG divergence peaks": "NVG\ndivergence",
             "contiguous modularity (DP)": "contiguous\nmodularity", "Louvain communities": "Louvain\ncommunities"}
    ax.set_xticks(range(1, len(methods) + 1), [short[m] for m in methods], fontsize=8)
    ax.set_ylabel(metric)
    despine(ax)
axes[0].set_title("F1 of change points (±25 samples)", fontsize=10, loc="left")
axes[1].set_title("Covering of the true segmentation", fontsize=10, loc="left")
fig.tight_layout()
