"""
Window features and change points
=================================

The sliding-window pipeline of Ferenczi, Kummer and Abonyi (2026) turns a
series into a multivariate feature series: one visibility graph per window,
one row of structural measures per graph. Any change-point method can then
segment the feature series; here PELT (Killick et al., 2012) with a squared
error cost. The test series switches between four regimes — noise, AR(1),
chaos, a noisy cycle — each standardized to zero mean and unit variance, so
that the regimes differ in temporal organization only: a detector of level or
variance changes would see nothing.
"""

import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import viz

# %%
# Features of 50-point windows
# ----------------------------
# [snippet:windows]
y, true = vg.datasets.regime_switching((300, 300, 300, 300), ("noise", "ar", "chaos", "periodic"), random_state=1)
wf = vg.window_features(y, width=50, step=5, kind="hvg", features="all", align="center")
cols = ["average_degree", "average_clustering", "assortativity", "lambda", "mean_span", "irreversibility", "modularity", "diameter"]
bps_rows = vg.pelt(wf[cols], min_size=6)
bps = [int(wf["time"].iloc[b]) for b in bps_rows]
print("true:", true, " detected:", bps)
print(vg.segmentation_scores(true, bps, len(y), margin=25))
# [/snippet:windows]
fig, axes = plt.subplots(2, 1, figsize=(10, 5.4), sharex=True)
viz.plot_segmentation(y, bps, ax=axes[0], true=true, title="Regimes (dashed: true change points) and PELT on HVG window features")
viz.plot_feature_timeline(wf, cols, ax=axes[1], boundaries=bps, true=true, title="Standardized window features")
fig.tight_layout()

# %%
# Parameter study: window width
# -----------------------------
for w in (25, 50, 100):
    f = vg.window_features(y, width=w, step=5, features="all", align="center")
    b = [int(f["time"].iloc[r]) for r in vg.pelt(f[cols], min_size=max(3, w // 10))]
    s = vg.segmentation_scores(true, b, len(y), margin=25)
    print(f"width {w:3d}: {len(b)} change points, F1 {s['f1']:.2f}, covering {s['covering']:.2f}")
