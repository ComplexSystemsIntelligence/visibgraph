"""
Exact results for uncorrelated and periodic series
===================================================

The horizontal visibility graph of a series of independent, identically
distributed continuous values has the degree distribution

.. math:: P(k)=\\tfrac13\\bigl(\\tfrac23\\bigr)^{k-2},\\qquad k\\ge 2,

whatever the distribution of the values (Luque et al., 2009): only the order of
the values matters, and every order is equally likely. Its mean degree is 4. The
directed graph splits the degree into links to the past and to the future, each
distributed as :math:`P(k)=2^{-k}` (Lacasa et al., 2012). A periodic series of
period :math:`T` has mean degree :math:`4(1-1/(2T))` (Núñez et al., 2012). These
results are the reference against which a real series is read.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import measures as M
from visibgraph import viz
from visibgraph.viz._style import BRAND, INK, VERM, despine

# %%
# Universality: three distributions, one degree distribution
# ----------------------------------------------------------
# [snippet:universal]
graphs = {d: vg.hvg(vg.datasets.white_noise(100_000, d, random_state=1)) for d in ("normal", "uniform", "exponential")}
for d, G in graphs.items():
    print(f"{d:12s} mean degree {G.degree().mean():.4f}   lambda {M.exponential_fit(G)['lambda']:.4f}")
# [/snippet:universal]
fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
viz.plot_degree_distribution(graphs, ax=axes[0], title="HVG of i.i.d. series")

# %%
# Links to the past and to the future
# -----------------------------------
G = vg.hvg(vg.datasets.white_noise(100_000, random_state=2), directed=True)
for which, c in (("in", BRAND), ("out", VERM)):
    k, p = M.degree_distribution(G, which, kmax=12)
    axes[1].semilogy(k[1:], p[1:], "o", color=c, label=f"{which}-degree", ms=4)
kk = np.arange(1, 13)
axes[1].semilogy(kk, M.dhvg_iid_distribution(kk), "--", color=INK, lw=1, label="$2^{-k}$")
axes[1].set_xlabel("degree $k$")
axes[1].legend(frameon=False, fontsize=8)
despine(axes[1])
axes[1].set_title("Directed HVG of an i.i.d. series", fontsize=10, loc="left")
fig.tight_layout()

# %%
# Parameter study: the period of a periodic series
# ------------------------------------------------
# [snippet:periodic]
periods = np.arange(1, 21)
kbar = [vg.hvg(vg.datasets.periodic(20_000, T, random_state=T)).degree().mean() for T in periods]
# [/snippet:periodic]
fig, ax = plt.subplots(figsize=(5.2, 3.4))
ax.plot(periods, [M.periodic_mean_degree(T) for T in periods], "-", color=INK, lw=1, label=r"$4(1-\frac{1}{2T})$")
ax.plot(periods, kbar, "o", color=VERM, ms=4, label="measured")
ax.axhline(4, color="gray", lw=0.6, ls=":")
ax.set_xlabel("period $T$")
ax.set_ylabel("mean degree")
ax.legend(frameon=False)
despine(ax)
ax.set_title("Mean degree of periodic series", fontsize=10, loc="left")
fig.tight_layout()
