"""
The Hurst exponent from the natural visibility graph
====================================================

Fractional Brownian motion with Hurst exponent :math:`H` maps to a scale-free
natural visibility graph, :math:`P(k)\\propto k^{-\\gamma}`, and Lacasa et al.
(2009) found the linear relation :math:`\\gamma=3-2H` (for fractional Gaussian
noise :math:`\\gamma=5-2H`). The calibration plot checks how well the relation
inverts on series of :math:`10^4` points with a tail fitted from :math:`k=10`:
the estimate orders the series correctly but carries a bias, in particular
for anti-persistent motion, so it is best used comparatively.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph.viz._style import BRAND, INK, VERM, despine

# %%
# Calibration on simulated fBm
# ----------------------------
# [snippet:hurst]
Hs = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
est = {H: [vg.hurst_exponent(vg.datasets.fbm(10_000, H, random_state=s))["H"] for s in range(5)] for H in Hs}
for H, e in est.items():
    print(f"H = {H:.1f}: estimate {np.mean(e):.3f} ± {np.std(e):.3f}")
# [/snippet:hurst]
fig, ax = plt.subplots(figsize=(4.8, 4))
ax.plot([0, 1], [0, 1], color=INK, lw=0.8, ls="--")
for H, e in est.items():
    ax.plot([H] * len(e), e, "o", color=BRAND, alpha=0.5, ms=4)
ax.plot(Hs, [np.mean(e) for e in est.values()], "-", color=VERM, lw=1.4, label="mean of 5 series")
ax.set_xlabel("true $H$")
ax.set_ylabel(r"estimated $H=(3-\gamma)/2$")
ax.legend(frameon=False)
despine(ax)
ax.set_title("NVG Hurst estimate on fBm ($N=10^4$)", fontsize=10, loc="left")
fig.tight_layout()

# %%
# Parameter study: the cut-off of the power-law fit
# -------------------------------------------------
y = vg.datasets.fbm(10_000, 0.7, random_state=0)
for kmin in (5, 10, 20, 40):
    r = vg.hurst_exponent(y, kmin=kmin)
    print(f"kmin={kmin:3d}: gamma={r['gamma']:.3f}  H={r['H']:.3f}  ({r['n_tail']} nodes in the tail)")
