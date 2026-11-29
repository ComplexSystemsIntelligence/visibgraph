"""
The six-sigma benchmark
=======================

The benchmark of Ferenczi, Kummer and Abonyi (2026) consists of 5000 series
of 100 standard normal values. Every series has its Phase-I statistics frozen
and either no injection (control) or exactly one injected Western Electric
violation of rule 1–4, upward or downward, 1000 series per rule. Values of
rules 2–4 are kept below :math:`3\\sigma` so that they do not also trigger rule 1.
:func:`visibgraph.datasets.load_six_sigma_benchmark` regenerates the published file
value for value.

The ground truth comes from the injector. A random series of 100 points,
however, contains run-rule violations by chance (see the false-alarm study),
so a deterministic rule engine assigns many control series to a rule class and
many injected series to a rule they also happen to contain: the confusion
matrix shows how ambiguous the whole-series task is.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import visibgraph as vg
from visibgraph.viz._style import BRAND_HEAT, VERM, ZONE_TINTS, despine

# %%
# Loading the benchmark
# ---------------------
# [snippet:bench]
bench = vg.datasets.load_six_sigma_benchmark()
print(bench)
print(bench.to_frame().iloc[:3, [0, 1, 2, -8, -7, -6, -5]])
# [/snippet:bench]
fig, axes = plt.subplots(5, 1, figsize=(9, 8), sharex=True)
for ax, rule in zip(axes, range(5)):
    i = int(np.nonzero(bench.rule == rule)[0][3])
    b = bench.baseline(i)
    for z, (lo, hi) in enumerate(zip([-4, -3, -2, -1, 0, 1, 2, 3], [-3, -2, -1, 0, 1, 2, 3, 4])):
        ax.axhspan(b.mu + lo * b.sigma, b.mu + hi * b.sigma, color=ZONE_TINTS[z], linewidth=0)
    ax.plot(bench.X[i], color="#1F2A36", lw=0.8)
    if rule:
        s, L = bench.start[i], bench.length[i]
        ax.plot(range(s, s + L), bench.X[i, s:s + L], "o", color=VERM, ms=4)
    ax.set_ylabel("control" if rule == 0 else f"rule {rule}\n{bench.direction[i]}", fontsize=8)
    ax.set_ylim(b.mu - 4 * b.sigma, b.mu + 4 * b.sigma)
    despine(ax)
axes[-1].set_xlabel("sample")
fig.suptitle("One series per class (injected points in vermilion)", x=0.01, ha="left", fontsize=10)
fig.tight_layout()

# %%
# Parameter study: the rule engine on the benchmark
# -------------------------------------------------
# [snippet:engine]
pred = np.array([vg.classify_we(bench.X[i], bench.baseline(i))[0] for i in range(len(bench))])
C = pd.crosstab(pd.Series(bench.rule, name="injected"), pd.Series(pred, name="rule engine"))
print(C)
print("agreement:", (pred == bench.rule).mean().round(3))
# [/snippet:engine]
fig, ax = plt.subplots(figsize=(4.4, 3.8))
ax.imshow(C.to_numpy(), cmap=BRAND_HEAT)
for a in range(5):
    for b in range(C.shape[1]):
        ax.text(b, a, C.iat[a, b], ha="center", va="center", fontsize=8, color="white" if C.iat[a, b] > 500 else "black")
ax.set_xticks(range(C.shape[1]), C.columns)
ax.set_yticks(range(5), C.index)
ax.set_xlabel("class assigned by the WE rule engine")
ax.set_ylabel("injected class")
ax.set_title("Rule engine vs ground truth", fontsize=10, loc="left")
fig.tight_layout()
