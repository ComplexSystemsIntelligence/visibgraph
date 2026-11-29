"""
Visibility along the route to chaos
===================================

The logistic map :math:`x_{t+1}=rx_t(1-x_t)` passes through period doubling to
chaos as :math:`r` grows, with periodic windows inside the chaotic band. The
mean degree of the horizontal visibility graph follows the period through
:math:`\\bar k=4(1-1/(2T))` and approaches 4 in the chaotic region; the tail
exponent :math:`\\lambda` stays below the i.i.d. value :math:`\\ln(3/2)` for chaos.
The picture recovers the bifurcation structure from the graphs alone (compare
the "Feigenbaum graphs" of Luque et al., 2011).
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph.viz._style import BRAND, GRAY, INK, VERM, despine

# %%
# Mean degree and tail exponent against r
# ---------------------------------------
# [snippet:bifurcation]
rs = np.linspace(3.4, 4.0, 400)
kbar, lam, orbit = [], [], []
for r in rs:
    x = vg.datasets.logistic_map(4000, r=r, x0=0.4, discard=2000)
    G = vg.hvg(x)
    kbar.append(G.degree().mean())
    lam.append(vg.exponential_fit(G)["lambda"] if G.degree().max() > 6 else np.nan)
    orbit.append(x[-120:])
# [/snippet:bifurcation]
fig, axes = plt.subplots(3, 1, figsize=(9, 7.4), sharex=True)
for r, o in zip(rs, orbit):
    axes[0].plot(np.full(o.size, r), o, ",", color=INK, alpha=0.5)
axes[0].set_ylabel("$x$")
axes[0].set_title("Logistic map: bifurcation diagram", fontsize=10, loc="left")
axes[1].plot(rs, kbar, color=BRAND, lw=0.8)
for T in (1, 2, 4, 8, 3):
    axes[1].axhline(4 * (1 - 1 / (2 * T)), color=GRAY, lw=0.5, ls=":")
    axes[1].text(3.402, 4 * (1 - 1 / (2 * T)) + 0.02, f"T={T}", fontsize=7, color=GRAY)
axes[1].set_ylabel("mean degree")
axes[2].plot(rs, lam, color=VERM, lw=0.8)
axes[2].axhline(np.log(1.5), color=INK, lw=0.8, ls="--")
axes[2].set_ylabel(r"tail exponent $\lambda$")
axes[2].set_xlabel("$r$")
for ax in axes:
    despine(ax)
fig.tight_layout()

# %%
# Parameter study: the period-3 window
# ------------------------------------
for r in (3.82, 3.83, 3.84, 3.85, 3.86):
    G = vg.hvg(vg.datasets.logistic_map(4000, r=r, x0=0.4, discard=2000))
    print(f"r={r}: mean degree {G.degree().mean():.3f} (period 3 gives {4 * (1 - 1 / 6):.3f})")
