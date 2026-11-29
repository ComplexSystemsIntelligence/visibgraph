"""
Directed and weighted visibility graphs
=======================================

Reading the edges in the direction of time splits the degree of an observation
into links to the past (in-degree) and to the future (out-degree). For a
time-reversible process the two distributions coincide; their divergence
measures irreversibility (Lacasa et al., 2012). Edge weights add geometry:
the *span* :math:`t_j-t_i` (how long two observations see each other, the edge
weight of Ferenczi, Kummer and Abonyi, 2026), the *angle* of the line of sight,
its Euclidean length, the absolute difference of the values.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import measures as M
from visibgraph.viz._style import BRAND, VERM, despine

# %%
# In- and out-degrees of a reversible and an irreversible series
# --------------------------------------------------------------
# [snippet:directed]
series = {"AR(1), reversible": vg.datasets.ar1(20000, 0.6, random_state=0),
          "logistic map, irreversible": vg.datasets.logistic_map(20000, random_state=0)}
fig, axes = plt.subplots(1, 2, figsize=(10, 3.4), sharey=True)
for ax, (name, y) in zip(axes, series.items()):
    G = vg.hvg(y, directed=True)
    for which, c in (("in", BRAND), ("out", VERM)):
        k, p = M.degree_distribution(G, which, kmax=14)
        ax.semilogy(k[1:], p[1:], "o-", color=c, ms=3.5, lw=1, label=f"{which}-degree")
    ax.set_title(f"{name}\nKLD(out||in) = {M.irreversibility(G):.3f}", fontsize=9, loc="left")
    ax.set_xlabel("degree $k$")
    despine(ax)
axes[0].legend(frameon=False)
fig.tight_layout()
# [/snippet:directed]

# %%
# Edge weights
# ------------
# [snippet:weights]
y = vg.datasets.ar1(2000, 0.6, random_state=1)
G = vg.nvg(y)
fig, axes = plt.subplots(1, 3, figsize=(11, 3))
for ax, w in zip(axes, ("span", "angle", "distance")):
    ax.hist(G.weight(w), bins=60, color=BRAND, log=(w != "angle"))
    ax.set_xlabel(w)
    despine(ax)
fig.suptitle("Edge weights of an NVG", x=0.02, ha="left", fontsize=10)
fig.tight_layout()
s = G.strength("span")          # weighted degree: total visibility time of every observation
print("correlation of value and span strength:", np.corrcoef(y, s)[0, 1].round(3))
# [/snippet:weights]

# %%
# Parameter study: irreversibility against the logistic parameter
# ---------------------------------------------------------------
for r in (3.6, 3.8, 3.9, 4.0):
    print(f"r={r}: KLD = {M.irreversibility(vg.datasets.logistic_map(20000, r=r, random_state=0)):.3f}")
