"""
Time stamps, pandas and windows
===============================

Real series are often sampled irregularly. The natural visibility criterion
uses the time stamps: the line of sight between two observations depends on
their temporal distance. The builders accept a ``t`` argument or a
:class:`pandas.Series` with a numeric or datetime index; the pandas accessor
``series.vg`` builds graphs directly.

Every visibility criterion is *hereditary*: whether two observations see each
other depends only on the observations between them. The graph of a window of
consecutive observations is therefore the induced subgraph of the global graph,
and ``G.window(start, stop)`` cuts it out without recomputation.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import visibgraph as vg
from visibgraph import viz

# %%
# Irregular sampling changes the natural visibility graph
# -------------------------------------------------------
# [snippet:irregular]
rng = np.random.default_rng(3)
y = rng.normal(size=40)
t_regular = np.arange(40.0)
t_irregular = np.cumsum(rng.exponential(1.0, 40))
G_reg, G_irr = vg.nvg(y, t_regular), vg.nvg(y, t_irregular)
print("edges regular:", G_reg.n_edges, " irregular:", G_irr.n_edges, " common:", G_reg.intersection(G_irr).n_edges)
# [/snippet:irregular]
fig, axes = plt.subplots(2, 1, figsize=(9, 5.2))
viz.plot_visibility(G_reg, ax=axes[0], style="stems", title="NVG, regular sampling")
viz.plot_visibility(G_irr, ax=axes[1], style="stems", title="NVG, irregular sampling (same values)")
fig.tight_layout()

# %%
# The pandas accessor
# -------------------
# [snippet:pandas]
s = pd.Series(vg.datasets.ar1(500, 0.7, random_state=0), index=pd.date_range("2026-01-01", periods=500, freq="h"))
G = s.vg.nvg()                                   # time stamps in seconds from the first observation
print(G, G.spans()[:3] / 3600, "hours")
print(s.vg.degree().head(3))
print(s.vg.zones().value_counts().sort_index())
wf = s.vg.window_features(width=48, step=24)     # one row per window, indexed by its last timestamp
print(wf[["average_degree", "average_clustering"]].head(3))
# [/snippet:pandas]

# %%
# Parameter study: windows cut from the global graph
# --------------------------------------------------
# [snippet:windows]
Gfull = vg.hvg(s)
same = all(np.array_equal(Gfull.window(a, b).edges, vg.hvg(s.iloc[a:b]).edges) for a, b in vg.sliding_windows(500, 64, 32))
print("window graphs equal to graphs of the windows:", same)
# [/snippet:windows]
