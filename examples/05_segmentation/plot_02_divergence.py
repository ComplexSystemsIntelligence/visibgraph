"""
Divergence profile
==================

For every time point the graphs of the windows just before and just after it
are compared through their degree distributions with the Jensen–Shannon
divergence. Under one regime the two windows are exchangeable and the
divergence stays at a low noise level; at a change of dynamics it peaks.
Because the horizontal visibility graph depends only on the order of the
values, its profile ignores pure changes of level or scale and reacts to
changes of temporal structure. The natural visibility graph sees level shifts
as well.
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks

import visibgraph as vg
from visibgraph import viz

# %%
# HVG and NVG profiles of a series with structural and level changes
# ------------------------------------------------------------------
# [snippet:divergence]
y1, _ = vg.datasets.regime_switching((300, 300), ("noise", "chaos"), random_state=4)
y = np.concatenate([y1, y1[:300] + 3.0])          # a pure level shift at 600
true = [300, 600]
prof_h = vg.divergence_profile(y, width=60, kind="hvg")
prof_n = vg.divergence_profile(y, width=60, kind="nvg")
peaks = [int(prof_n.index[p]) for p in find_peaks(prof_n.to_numpy(), distance=60, prominence=0.05)[0]]
print("NVG divergence peaks:", peaks)
# [/snippet:divergence]
fig, axes = plt.subplots(3, 1, figsize=(10, 6.6), sharex=True)
viz.plot_segmentation(y, true, ax=axes[0], title="Noise → logistic map at 300, level shift at 600")
viz.plot_divergence(prof_h, ax=axes[1], true=true, title="HVG degree divergence: blind to the level shift")
viz.plot_divergence(prof_n, ax=axes[2], true=true, boundaries=peaks, title="NVG degree divergence: sees both changes")
fig.tight_layout()

# %%
# Parameter study: degree or motif representation, window width
# --------------------------------------------------------------
for rep in ("degree", "motif"):
    for w in (30, 60, 120):
        p = vg.divergence_profile(y1, width=w, kind="hvg", representation=rep)
        print(f"{rep:6s} width {w:3d}: peak at {int(p.idxmax())} (true 300), peak/median = {p.max() / p.median():.1f}")
