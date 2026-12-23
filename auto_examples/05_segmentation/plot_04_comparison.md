> Twenty random series of four standardized regimes (drawn from noise, AR(1), anti-correlated AR(1), logistic and Hénon maps, a noisy cycle, fractional noise; 200–400 points each) are segmented by four methods:

Source: https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_04_comparison.html

# Comparing the segmentation methods

Twenty random series of four standardized regimes (drawn from noise, AR(1), anti-correlated AR(1), logistic and Hénon maps, a noisy cycle, fractional noise; 200–400 points each) are segmented by four methods:

- PELT on HVG window features;

- peaks of the NVG degree-divergence profile;

- the optimal contiguous modularity segmentation of the NVG with the span null model, $K$ chosen by the surrogate stopping rule;

- Louvain communities of the NVG, cut wherever the label changes.

The scores are the F1 measure of the change points (tolerance 25 samples) and the covering of the true segmentation.

```Python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.signal import [find_peaks](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.find_peaks.html#scipy.signal.find_peaks)

import visibgraph as vg
from visibgraph.viz._style import [CATEGORICAL](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.CATEGORICAL.html#visibgraph.viz.CATEGORICAL), despine

```

## Twenty test series

```Python
regimes = ["noise", "ar", "antiar", "chaos", "henon", "periodic", "fgn"]
rng = [np.random.default_rng](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng)(0)
cols = ["average_degree", "average_clustering", "assortativity", "lambda", "mean_span", "irreversibility"]
rows = 
for rep in range(20):
    kinds = list(rng.choice(regimes, 4, replace=False))
    lengths = list(rng.integers(200, 401, 4))
    y, true = [vg.datasets.regime_switching](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.regime_switching.html#visibgraph.datasets.regime_switching)(lengths, kinds, random_state=rep)
    n = len(y)
    wf = vg.window_features(y, width=50, step=5, features="all", align="center")
    b_pelt = [int(wf["time"].iloc[r]) for r in vg.pelt(wf[cols], min_size=6)]
    prof = vg.divergence_profile(y, width=60, kind="nvg")
    b_div = [int(prof.index[p]) for p in [find_peaks](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.find_peaks.html#scipy.signal.find_peaks)(prof.to_numpy(), distance=60, prominence=0.05)[0]]
    G = vg.nvg(y)
    b_dp = vg.modularity_segmentation(G, "auto", max_segments=10, min_size=30, surrogate="shuffle").boundaries
    b_lv = [vg.segment.community_segmentation](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.community_segmentation.html#visibgraph.segment.community_segmentation)(G, "louvain", random_state=rep)["boundaries"]
    for name, b in (("PELT on HVG features", b_pelt), ("NVG divergence peaks", b_div),
                    ("contiguous modularity (DP)", b_dp), ("Louvain communities", b_lv)):
        s = vg.segmentation_scores(true, b, n, margin=25)
        rows.append({"method": name, "series": rep, "n_bkps": len(b), **s})
res = [pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)(rows)
print(res.groupby("method", sort=False)[["f1", "covering", "n_bkps"]].agg(["mean", "std"]).round(2))
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(11, 3.6))
methods = list(dict.fromkeys(res["method"]))
for ax, metric in zip(axes, ("f1", "covering")):
    data = [res.loc[res.method == m, metric] for m in methods]
    bp = ax.boxplot(data, patch_artist=True, widths=0.55)
    for patch, c in zip(bp["boxes"], [CATEGORICAL](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.CATEGORICAL.html#visibgraph.viz.CATEGORICAL)):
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

```

![F1 of change points (±25 samples), Covering of the true segmentation](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_04_comparison_001.png)

```
                              f1       covering       n_bkps
                            mean   std     mean   std   mean   std
method
PELT on HVG features        0.69  0.25     0.78  0.14   2.70  0.92
NVG divergence peaks        0.31  0.09     0.36  0.05  12.75  1.80
contiguous modularity (DP)  0.11  0.19     0.50  0.13   3.95  3.12
Louvain communities         0.20  0.07     0.27  0.02  20.30  3.33

```

**Total running time of the script:** (0 minutes 52.724 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
