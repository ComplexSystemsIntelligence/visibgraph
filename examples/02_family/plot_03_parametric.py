"""
Parametric visibility graphs
============================

The parametric natural visibility graph PNVG(:math:`\\alpha`) of Bezsudnov and
Snarskii (2014) keeps only those natural visibility edges whose *view angle* —
the angle between the line of sight, oriented in the direction of time, and
the downward vertical — is smaller than :math:`\\alpha`. At :math:`\\alpha=\\pi`
all edges survive, at :math:`\\alpha=\\pi/2` only the descending lines of sight.
The graph falls apart into components as :math:`\\alpha` decreases; how fast
depends on the dynamics.
"""

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

import visibgraph as vg
from visibgraph.viz._style import CATEGORICAL, despine

# %%
# Mean degree and number of components against the view angle
# -----------------------------------------------------------
# [snippet:pnvg]
series = {"white noise": vg.datasets.white_noise(3000, random_state=0),
          "AR(1) 0.9": vg.datasets.ar1(3000, 0.9, random_state=0),
          "logistic map": vg.datasets.logistic_map(3000, random_state=0)}
alphas = np.linspace(0.2, np.pi, 30)
fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
for (name, y), c in zip(series.items(), CATEGORICAL):
    z = (y - y.mean()) / y.std()                      # the view angle depends on the units
    N = vg.nvg(z, directed=True)
    theta = N.weight("view_angle")
    kbar, comps = [], []
    for a in alphas:
        P = N.filter_edges(theta < a)
        kbar.append(P.degree().mean())
        comps.append(nx.number_connected_components(P.to_networkx(weights=(), node_attributes=False).to_undirected()) / len(z))
    axes[0].plot(alphas, kbar, color=c, label=name)
    axes[1].plot(alphas, comps, color=c, label=name)
# [/snippet:pnvg]
for ax, lab in zip(axes, ("mean degree", "components / N")):
    ax.set_xlabel(r"view angle $\alpha$ (rad)")
    ax.set_ylabel(lab)
    ax.axvline(np.pi / 2, color="gray", lw=0.6, ls=":")
    despine(ax)
axes[0].legend(frameon=False, fontsize=8)
fig.suptitle("Parametric natural visibility graph", x=0.02, ha="left", fontsize=10)
fig.tight_layout()

# %%
# Parameter study: the PNVG at three view angles
# ----------------------------------------------
y = series["AR(1) 0.9"][:60]
for a in (np.pi / 3, np.pi / 2, np.pi):
    print(f"alpha={a:.2f}: {vg.pnvg(y, alpha=a).n_edges} edges")
