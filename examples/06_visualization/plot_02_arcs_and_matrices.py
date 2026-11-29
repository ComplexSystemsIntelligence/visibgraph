"""
Arc diagrams and visibility matrices
====================================

An *arc diagram* places the observations on the time axis and draws every
edge as an arc whose height grows with its span; the series above the axis
lets peaks and their reach be matched. The *visibility matrix* puts a dot at
:math:`(t_i,t_j)` for every edge — the visibility analogue of a recurrence
plot: blocks along the diagonal are stretches whose observations see each
other, long lines are hubs, white crosses are barriers. Arcs can be coloured by
span, by the slope of the line of sight, or by the labels of the end points.
"""

import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import viz

# %%
# Arcs coloured three ways
# ------------------------
# [snippet:arcs]
y = vg.datasets.regime_switching((120, 120), ("chaos", "ar"), random_state=1)[0]
G = vg.nvg(y, labels=vg.spc_zones(y), label_names=vg.SPC_ZONES.names)
fig, axes = plt.subplots(3, 1, figsize=(10, 8))
viz.plot_arcs(G, ax=axes[0], color_by="span", title="Arcs by span (logistic map, then AR(1))")
viz.plot_arcs(G, ax=axes[1], color_by="slope", title="Arcs by slope (vermilion: falling, blue: rising lines of sight)")
viz.plot_arcs(G, ax=axes[2], color_by="label", title="Arcs by SPC zone (solid: two points of the same zone)")
fig.tight_layout()
# [/snippet:arcs]

# %%
# Parameter study: visibility matrices of three processes
# -------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(12, 4))
for ax, (name, s) in zip(axes, {"white noise": vg.datasets.white_noise(300, random_state=0),
                                "logistic map": vg.datasets.logistic_map(300, random_state=0),
                                "random walk": vg.datasets.white_noise(300, random_state=0).cumsum()}.items()):
    viz.plot_adjacency(vg.nvg(s), ax=ax, title=name)
fig.tight_layout()
