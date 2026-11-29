"""
Lines of sight
==============

The most direct picture of a visibility graph draws the series and every line
of sight: straight lines between the tops of the observations for natural
visibility, horizontal lines at the height of the lower end point for
horizontal visibility, lines from below for the bottom graph. Colour encodes
the span of an edge (light = short, dark = long), so the long-range structure
stands out from the dense band of short edges. ``style`` chooses bars, stems or
a line, ``color_by`` colours the observations by degree or label, ``highlight``
emphasizes the lines of sight of chosen observations.
"""

import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import viz

# %%
# Four graphs of one series
# -------------------------
# [snippet:sight]
y = vg.datasets.ar1(45, 0.5, random_state=8)
fig, axes = plt.subplots(2, 2, figsize=(11, 6))
viz.plot_visibility(vg.nvg(y), ax=axes[0, 0], color_by="degree", title="NVG, observations coloured by degree")
viz.plot_visibility(vg.hvg(y), ax=axes[0, 1], highlight=int(y.argmax()), title="HVG, lines of sight of the maximum")
viz.plot_visibility(vg.lphvg(y, rho=1), ax=axes[1, 0], title="LPHVG ($\\rho=1$)")
viz.plot_visibility(vg.bottom_visibility_graph(y, kind="hvg"), ax=axes[1, 1], highlight=int(y.argmin()),
                    title="Bottom HVG, lines of sight of the minimum")
fig.tight_layout()
# [/snippet:sight]

# %%
# Parameter study: long series
# ----------------------------
# For long series only the longest edges are drawn (``max_edges``) and the
# observations become a line.
z = vg.datasets.lorenz(1500, dt=0.03, random_state=0)
fig, ax = plt.subplots(figsize=(11, 3.2))
viz.plot_visibility(vg.nvg(z), ax=ax, max_edges=800, title="Lorenz x: the 800 longest lines of sight of the NVG")
fig.tight_layout()
