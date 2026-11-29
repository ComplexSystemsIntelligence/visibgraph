"""
Interactive figures
===================

With plotly installed, ``visibgraph.interactive`` draws the series with its lines
of sight as an interactive figure: zoom into a stretch, hover an observation
to see its degree, label and horizons. ``write_html`` stores the figure as a
self-contained page that can be shared or embedded. (In the book the figure is
shown as a static picture.)
"""

import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import viz

# %%
# An interactive HVG
# ------------------
# [snippet:interactive]
y = vg.datasets.henon_map(300, random_state=1)
G = vg.hvg(y, labels=vg.spc_zones(y), label_names=vg.SPC_ZONES.names)
try:
    from visibgraph import interactive

    fig = interactive.plotly_visibility(G, title="Hénon map: HVG (hover a point)")
    fig_arcs = interactive.plotly_arcs(G)
    # interactive.write_html(fig, "henon_hvg.html")
    print(type(fig).__name__, "with", len(fig.data), "traces")
except ImportError:
    print("plotly is not installed")
# [/snippet:interactive]

# %%
# The static counterpart
# ----------------------
fig, ax = plt.subplots(figsize=(10, 3.2))
viz.plot_visibility(G, ax=ax, color_by="degree", title="Hénon map: HVG, observations coloured by degree")
fig.tight_layout()
