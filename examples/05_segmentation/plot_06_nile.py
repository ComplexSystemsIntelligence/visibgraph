"""
The Nile: a classic change point
================================

The annual flow of the Nile at Aswan from 1871 to 1970 drops around 1898; the
series is the standard example of a change in level (Cobb, 1978). The natural
visibility graph sees the level change: the high years before the change see
each other across the low years after it far less often. With the span null
model the contiguous modularity segmentation cuts the series in 1895, three
years before the commonly cited change; the configuration null model prefers a
balanced cut in 1917, an example of its bias.
"""

import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import viz

# %%
# Segmenting the Nile flow
# ------------------------
# [snippet:nile]
nile = vg.datasets.load_nile()
G = nile.vg.nvg()                                   # time stamps = years
res = vg.modularity_segmentation(G, "auto", max_segments=5, min_size=10, surrogate="shuffle")
print(res, "-> first year of each new segment:", [int(nile.index[b]) for b in res.boundaries])
r2 = vg.modularity_segmentation(G, 2, min_size=10)
print("best two-segment cut (span null): first year", int(nile.index[r2.boundaries[0]]))
# [/snippet:nile]
fig = plt.figure(figsize=(11, 4.2))
gs = fig.add_gridspec(1, 2, width_ratios=[1.8, 1])
ax = fig.add_subplot(gs[0])
viz.plot_segmentation(nile.to_numpy(), r2.boundaries, t=nile.index.to_numpy(), ax=ax, true=[1898 - 1871],
                      title="Nile flow (10$^8$ m$^3$): best two-segment NVG cut and 1898 (dashed)")
viz.plot_adjacency(G, ax=fig.add_subplot(gs[1]), segments=r2.boundaries, title="Visibility matrix")
fig.tight_layout()

# %%
# Parameter study: HVG and NVG
# ----------------------------
for kind in ("hvg", "nvg"):
    for null in ("configuration", "span"):
        rk = vg.modularity_segmentation(vg.visibility_graph(nile, kind=kind), 2, min_size=10, null=null)
        print(f"{kind} {null:13s}: two-segment cut at {int(nile.index[rk.boundaries[0]])}")
