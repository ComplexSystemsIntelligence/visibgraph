"""
Multiplex visibility graphs of multivariate series
==================================================

An :math:`M`-variate series maps to an :math:`M`-layer multiplex network on the
common time axis (Lacasa, Nicosia and Latora, 2015): layer :math:`\\alpha` is the
visibility graph of component :math:`\\alpha`. The *average edge overlap*
:math:`\\omega` is the expected fraction of layers that contain an edge present in
any layer; the *interlayer mutual information* of the degree sequences measures
how strongly two components co-structure. Both grow with the coupling of the
components.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import viz
from visibgraph.viz._style import BRAND, VERM, despine

# %%
# The Lorenz system as a three-layer multiplex
# --------------------------------------------
# [snippet:lorenz]
X = vg.datasets.lorenz(600, dt=0.03, component=None, random_state=0)
M = vg.multiplex_visibility_graph(X, kind="hvg", names=["x", "y", "z"])
print(M, "edge overlap", round(M.edge_overlap(), 3))
print(M.interlayer_mutual_information().round(3))
# [/snippet:lorenz]
viz.plot_multiplex(M, title="Lorenz system: multiplex HVG")

# %%
# Parameter study: coupling strength of two noisy channels
# --------------------------------------------------------
# Two channels share a common AR(1) driver with weight :math:`c`; both
# multiplex measures increase monotonically with :math:`c`.
# [snippet:coupling]
rng = np.random.default_rng(1)
cs = np.linspace(0, 1, 11)
omega, mi = [], []
for c in cs:
    drv = vg.datasets.ar1(4000, 0.8, random_state=7)
    Y = np.column_stack([c * drv + (1 - c) * rng.normal(size=4000) * 1.6, c * drv + (1 - c) * rng.normal(size=4000) * 1.6])
    Mc = vg.multiplex_visibility_graph(Y)
    omega.append(Mc.edge_overlap())
    mi.append(Mc.mean_mutual_information())
# [/snippet:coupling]
fig, ax = plt.subplots(figsize=(5.2, 3.3))
ax.plot(cs, omega, "o-", color=BRAND, ms=4, label=r"edge overlap $\omega$")
ax2 = ax.twinx()
ax2.plot(cs, mi, "s-", color=VERM, ms=4, label="mutual information (bits)")
ax.set_xlabel("coupling $c$")
ax.set_ylabel(r"$\omega$", color=BRAND)
ax2.set_ylabel("$I$", color=VERM)
despine(ax, keep=("left", "bottom"))
ax2.spines["top"].set_visible(False)
ax.set_title("Multiplex measures against coupling", fontsize=10, loc="left")
fig.tight_layout()
