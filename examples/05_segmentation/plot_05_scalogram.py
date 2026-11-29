"""
Visibility scalogram
====================

A window statistic computed for every window width and every position gives a
two-dimensional picture of the series, the visibility analogue of a wavelet
scalogram. With the HVG tail exponent :math:`\\lambda` minus its i.i.d. value
:math:`\\ln(3/2)`, blue marks correlated (persistent) and vermilion chaotic or
anti-persistent stretches, at the scale on which the behaviour is visible.
Change points appear as vertical edges whose sharpness grows with the width.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import viz

# %%
# Scalogram of a regime-switching series
# --------------------------------------
# [snippet:scalogram]
y, true = vg.datasets.regime_switching((400, 400, 400, 400), ("noise", "fgn", "chaos", "ar"), random_state=2)
S = vg.scalogram(y, widths=[48, 64, 96, 128, 192, 256, 384], kind="hvg", statistic="lambda", step=8, reference=np.log(1.5))
# [/snippet:scalogram]
fig, axes = plt.subplots(2, 1, figsize=(10, 5.6), sharex=True, gridspec_kw={"height_ratios": [1, 1.4]})
viz.plot_segmentation(y, true, ax=axes[0], title="noise | fGn (H=0.85) | logistic map | AR(1) 0.9")
viz.plot_scalogram(S, ax=axes[1], center=0.0, label=r"$\lambda-\ln(3/2)$", title="HVG tail-exponent scalogram")
for b in true:
    axes[1].axvline(b, color="black", lw=0.8, ls="--")
fig.tight_layout()

# %%
# Parameter study: other statistics
# ---------------------------------
for stat in ("mean_degree", "irreversibility", "mean_span"):
    Ss = vg.scalogram(y, widths=[64, 128], statistic=stat, step=50)
    print(stat, Ss.round(3).iloc[:, ::4].to_string())
