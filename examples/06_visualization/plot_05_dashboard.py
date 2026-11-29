"""
A visibility dashboard
======================

``viz.plot_dashboard`` collects six views of one series in one figure: the
lines of sight, the arc diagram, the visibility matrix, the degree
distribution with its fitted tail exponent and the i.i.d. reference, the motif
profile against the exact i.i.d. profile, and the relation of value and
horizon. The Canadian lynx trappings (1821–1934), a classic cyclic series, show
a strongly non-random motif profile and a steep degree tail.
"""

import visibgraph as vg
from visibgraph import viz

# %%
# Dashboard of the lynx series
# ----------------------------
# [snippet:dashboard]
lynx = vg.datasets.load_lynx()
viz.plot_dashboard(lynx, kind="hvg", title="Canadian lynx trappings 1821–1934: HVG dashboard")
# [/snippet:dashboard]

# %%
# Parameter study: the natural visibility graph
# ---------------------------------------------
viz.plot_dashboard(lynx, kind="nvg", title="Canadian lynx trappings: NVG dashboard")
