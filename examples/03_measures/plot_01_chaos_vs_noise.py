"""
Chaos, noise and correlation in the degree tail
===============================================

The degree distribution of a horizontal visibility graph has an exponential
tail :math:`P(k)\\propto e^{-\\lambda k}`. Uncorrelated noise gives
:math:`\\lambda=\\ln(3/2)\\approx0.405`; correlated stochastic processes give
larger values (their peaks see less far), low-dimensional chaos gives smaller
ones (Luque et al., 2009; Lacasa and Toral, 2010). The tail must be fitted above
the smallest degrees: because the mean degree of the HVG of *every* aperiodic
series tends to 4, a geometric fit from :math:`k=2` returns :math:`\\ln(3/2)` for
any dynamics. The parameter study shows this pitfall.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import viz
from visibgraph.viz._style import CATEGORICAL, INK, despine

# %%
# Degree distributions and tail exponents
# ---------------------------------------
# [snippet:lambda]
n = 50_000
series = {"white noise": vg.datasets.white_noise(n, random_state=0),
          "AR(1) 0.8": vg.datasets.ar1(n, 0.8, random_state=0),
          "fGn H=0.8": vg.datasets.fgn(n, 0.8, random_state=0),
          "logistic map": vg.datasets.logistic_map(n, random_state=0),
          "Hénon map": vg.datasets.henon_map(n, random_state=0)}
graphs = {k: vg.hvg(v) for k, v in series.items()}
for name, G in graphs.items():
    f = vg.exponential_fit(G)           # tail above the median degree
    print(f"{name:13s} lambda = {f['lambda']:.3f} ± {f['se']:.3f} (k >= {f['kmin']})")
# [/snippet:lambda]
fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
viz.plot_degree_distribution(graphs, ax=axes[0], fit=True, title="HVG degree distributions")

# %%
# Parameter study: the start of the tail
# --------------------------------------
kmins = np.arange(2, 13)
for (name, G), c in zip(graphs.items(), CATEGORICAL):
    axes[1].plot(kmins, [vg.exponential_fit(G, kmin=k)["lambda"] for k in kmins], "o-", ms=3.5, color=c, label=name)
axes[1].axhline(np.log(1.5), color=INK, ls="--", lw=0.9, label="ln(3/2)")
axes[1].set_xlabel("$k_{\\min}$ of the fit")
axes[1].set_ylabel(r"$\hat\lambda$")
axes[1].legend(frameon=False, fontsize=7, ncol=2)
despine(axes[1])
axes[1].set_title(r"Tail exponent against $k_{\min}$: identical at $k_{\min}=2$", fontsize=10, loc="left")
fig.tight_layout()
