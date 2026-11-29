"""
What the graph adds to the labels: visibility enrichment
========================================================

Labels and graph are functions of the same values, so part of their agreement
is built in: frequent zones are linked often simply because they are frequent.
:func:`visibgraph.label_enrichment` removes this part. It compares the number of
edges between two zones with its exact expectation under random relabelling of
the nodes (labels permuted, graph fixed), :math:`E\\,2n_an_b/(N(N-1))`, and
reports the :math:`\\log_2` ratio. What remains is structure that the zone
frequencies alone do not explain.

The heatmaps average the enrichment over 300 benchmark series per class: rule
2 shows A\\ :sup:`+`–A\\ :sup:`+` over-visibility, rule 3 an over-visible B\\ :sup:`+`
block, rule 4 a positive C\\ :sup:`+` block.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph.viz._style import DIVERGING

# %%
# Average enrichment per class
# ----------------------------
# [snippet:enrichment]
bench = vg.datasets.load_six_sigma_benchmark(n_per_class=300)
Xw, Zw, _ = bench.windows(width=20, random_state=0)
names = list(vg.SPC_ZONES.names)
avg = {}
for rule in range(5):
    acc = np.zeros((8, 8))
    cnt = np.zeros((8, 8))
    for i in np.nonzero((bench.rule == rule) & ((bench.direction == "up") | (bench.rule == 0)))[0]:
        G = vg.hvg(Xw[i], labels=Zw[i], label_names=names)
        for _, r in vg.label_enrichment(G).iterrows():
            a, b = names.index(r["a"]), names.index(r["b"])
            acc[a, b] += r["log2_ratio"]
            cnt[a, b] += 1
    M = np.divide(acc, cnt, out=np.full((8, 8), np.nan), where=cnt >= 30)
    avg[rule] = np.where(np.isnan(M), M.T, M)
# [/snippet:enrichment]
fig, axes = plt.subplots(2, 3, figsize=(10, 6.6))
sub = slice(2, 8)
axes[1, 2].set_axis_off()
for ax, (rule, M) in zip(axes.ravel(), avg.items()):
    im = ax.imshow(M[sub, sub], cmap=DIVERGING, vmin=-1.5, vmax=1.5)
    ax.set_xticks(range(6), names[sub], fontsize=7)
    ax.set_yticks(range(6), names[sub], fontsize=7)
    ax.set_title("control" if rule == 0 else f"rule {rule} up", fontsize=9)
fig.colorbar(im, ax=axes[1, 2], fraction=0.08, pad=0.02, location="left").set_label("mean log2 obs/exp", fontsize=8)
fig.suptitle("Visibility enrichment between zones, 20-point windows", x=0.01, ha="left", fontsize=10)

# %%
# Parameter study: permutation z-scores of one window
# ---------------------------------------------------
i = int(np.nonzero((bench.rule == 2) & (bench.direction == "up"))[0][0])
G = vg.hvg(Xw[i], labels=Zw[i], label_names=names)
print(vg.label_enrichment(G, n_permutations=500, random_state=0).sort_values("z", ascending=False).head(4).round(2))
