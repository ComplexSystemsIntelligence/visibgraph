"""
Limited penetrable visibility graphs
====================================

The limited penetrable variants tolerate up to :math:`\\rho` blocking
observations between two nodes. They link observations over longer horizons
and are less sensitive to isolated spikes. For uncorrelated series the
horizontal version has the exponential degree distribution
:math:`P(k)=\\frac{1}{2\\rho+3}(\\frac{2\\rho+2}{2\\rho+3})^{k-2\\rho-2}`,
:math:`k\\ge2\\rho+2`, and the mean degree :math:`4(\\rho+1)` (Wang et al., 2018).
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import measures as M
from visibgraph import viz
from visibgraph.viz._style import CATEGORICAL, INK, despine

# %%
# Degree distributions against the exact result
# ---------------------------------------------
# [snippet:lphvg]
y = vg.datasets.white_noise(60000, random_state=4)
fig, ax = plt.subplots(figsize=(5.6, 3.8))
for rho, c in zip(range(4), CATEGORICAL):
    G = vg.lphvg(y, rho=rho)
    k, p = M.degree_distribution(G, kmax=40)
    m = p > 0
    ax.semilogy(k[m], p[m], "o", ms=3, color=c, label=f"$\\rho$={rho}: mean degree {G.degree().mean():.2f}")
    kk = np.arange(2 * rho + 2, 41)
    ax.semilogy(kk, M.lphvg_iid_distribution(kk, rho), "-", color=c, lw=0.9)
# [/snippet:lphvg]
ax.set_xlabel("degree $k$")
ax.set_ylabel("$P(k)$")
ax.legend(frameon=False, fontsize=8)
despine(ax)
ax.set_title("LPHVG of white noise: measured (dots) and exact (lines)", fontsize=10, loc="left")
fig.tight_layout()

# %%
# Robustness to spikes
# --------------------
# A few large spikes block many lines of sight in the HVG. The LPHVG with
# :math:`\\rho=1` lets the view pass through a single spike.
rng = np.random.default_rng(5)
z = vg.datasets.ar1(200, 0.8, random_state=5)
zs = z.copy()
zs[rng.choice(200, 6, replace=False)] += 6
fig, axes = plt.subplots(2, 1, figsize=(9, 5))
viz.plot_visibility(vg.hvg(zs), ax=axes[0], style="line", title="HVG of a series with six spikes")
viz.plot_visibility(vg.lphvg(zs, rho=1), ax=axes[1], style="line", title="LPHVG ($\\rho$=1) of the same series")
fig.tight_layout()

# %%
# Parameter study: how much of the clean graph survives the spikes
# ----------------------------------------------------------------
for rho in range(4):
    a, b = vg.lphvg(z, rho=rho), vg.lphvg(zs, rho=rho)
    print(f"rho={rho}: Jaccard similarity of clean and spiked edge sets = {a.intersection(b).n_edges / a.union(b).n_edges:.3f}")
_ = INK
