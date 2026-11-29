"""
First steps: natural and horizontal visibility
===============================================

A visibility graph has one node per observation. In the *natural* visibility
graph (NVG) two observations are linked if the straight line between their
tops passes above every observation in between; in the *horizontal* visibility
graph (HVG) the line must be horizontal, so every intermediate observation must
be lower than both. The HVG is a subgraph of the NVG. Both graphs always contain
the path of consecutive observations, so they are connected.

The highlighted observation (the highest one) sees far in both graphs: peaks
become hubs.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import viz

# %%
# Building the two graphs
# -----------------------
# [snippet:build]
y = np.array([0.8, 2.1, 1.2, 3.4, 0.9, 1.7, 2.8, 0.6, 1.5, 2.4, 1.1, 3.0, 1.9, 0.7, 2.2])
G = vg.nvg(y)                      # natural visibility graph
H = vg.hvg(y)                      # horizontal visibility graph
print(G, H, sep="\n")
print("degrees NVG:", G.degree())
print("degrees HVG:", H.degree())
print("HVG is a subgraph of the NVG:", H.difference(G).n_edges == 0)
# [/snippet:build]

fig, axes = plt.subplots(1, 2, figsize=(11, 3.4))
viz.plot_visibility(G, ax=axes[0], highlight=3, title="Natural visibility (NVG)")
viz.plot_visibility(H, ax=axes[1], highlight=3, title="Horizontal visibility (HVG)")
fig.tight_layout()

# %%
# The graphs as networks
# ----------------------
# The same graphs drawn as networks (Kamada–Kawai layout), coloured by time
# and sized by degree. ``G.to_networkx()`` returns a NetworkX graph with the
# time, value and degree of every node and the span of every edge.
# [snippet:networkx]
nxG = G.to_networkx(weights=("span", "slope"))
print(nxG.nodes[3], list(nxG.edges(data=True))[:2])
print(G.edge_frame().head())
# [/snippet:networkx]
fig, axes = plt.subplots(1, 2, figsize=(9, 4))
viz.plot_graph(G, ax=axes[0], with_labels=True, title="NVG")
viz.plot_graph(H, ax=axes[1], with_labels=True, title="HVG")
fig.tight_layout()

# %%
# Parameter study: how the series shapes the graph
# ------------------------------------------------
# A monotone series makes every observation see only its neighbours in the
# HVG but all observations in the NVG of a convex series; random noise lies in
# between. The mean degree summarizes this.
cases = {"increasing": np.arange(15.0), "convex": (np.arange(15.0) - 7) ** 2, "noise": np.random.default_rng(1).normal(size=15)}
for name, s in cases.items():
    print(f"{name:10s} NVG mean degree {vg.nvg(s).degree().mean():5.2f}   HVG mean degree {vg.hvg(s).degree().mean():5.2f}")
