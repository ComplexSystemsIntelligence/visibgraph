"""
The graph as a network
======================

Drawn as a network, a visibility graph loses the time axis but shows its
topology: hubs, communities, the long-range links. Force-directed layouts
(Kamada–Kawai, spring) cluster the stretches of the series that see each
other; the circular layout keeps the time order around the circle; the time
layout puts every node at (time, value), so that the series itself is the
drawing. Colour by time, degree or label.
"""

import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import viz

# %%
# Layouts of the NVG of a short logistic-map series
# -------------------------------------------------
# [snippet:layouts]
y = vg.datasets.logistic_map(80, random_state=3)
G = vg.nvg(y, labels=vg.spc_zones(y), label_names=vg.SPC_ZONES.names)
fig, axes = plt.subplots(1, 3, figsize=(13, 4.4))
viz.plot_graph(G, ax=axes[0], layout="kamada_kawai", color_by="time", title="Kamada–Kawai, colour = time")
viz.plot_graph(G, ax=axes[1], layout="circle", color_by="degree", title="circle (time order), colour = degree")
viz.plot_graph(G, ax=axes[2], layout="time", color_by="label", title="time layout, colour = SPC zone")
fig.tight_layout()
# [/snippet:layouts]

# %%
# Parameter study: HVG and NVG of the same series
# -----------------------------------------------
for kind in ("hvg", "nvg"):
    f = vg.graph_features(vg.visibility_graph(y, kind=kind))
    print(kind, {k: round(v, 3) for k, v in f.items()})
