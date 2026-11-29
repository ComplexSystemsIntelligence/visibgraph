"""
Horizons and barriers
=====================

Two new condensed views summarize the reach of every observation:

* the *horizon chart* draws, for each observation, a horizontal bar at its
  height from its farthest visible neighbour in the past to the farthest in the
  future — long dark bars are dominant peaks;
* the *barrier profile* counts the lines of sight that cross every gap between
  consecutive observations (:func:`visibgraph.cut_profile`); it dips where a dominant
  peak blocks the view, and in the bottom graph where a deep trough does.

The yearly sunspot numbers show the eleven-year cycle and the variable height
of its maxima: the strongest maxima are barriers that cut the series into
epochs.
"""

import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import viz

# %%
# Sunspot numbers, 1700–1988
# --------------------------
# [snippet:horizon]
sun = vg.datasets.load_sunspots()
G = sun.vg.nvg()
B = vg.bottom_visibility_graph(sun, kind="nvg")
fig, ax = plt.subplots(figsize=(11, 3.4))
viz.plot_horizon(G, ax=ax, title="Visibility horizons of the yearly sunspot numbers (NVG)")
fig.tight_layout()
viz.plot_barriers(G, bottom=B, title="Sunspot numbers and barrier profiles (top: peaks block, bottom: troughs block)")
# [/snippet:horizon]

# %%
# Parameter study: barriers of the HVG and the NVG
# ------------------------------------------------
for kind in ("hvg", "nvg"):
    c = vg.cut_profile(vg.visibility_graph(sun, kind=kind))
    low = sun.index[1:][c <= 2]
    print(f"{kind}: {len(low)} gaps crossed by at most two lines of sight, e.g. after", list(low[:6]))
