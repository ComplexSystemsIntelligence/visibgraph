"""
Difference, bottom and dual-perspective graphs
==============================================

Three derived graphs refine what a visibility graph sees:

* the *difference visibility graph* (Zhu, Li and Wen, 2014) keeps the natural
  visibility edges that are not horizontal visibility edges — lines of sight that
  need a slope;
* the *bottom* visibility graph looks from below, so it sees troughs instead of
  peaks (the graph of :math:`-y`);
* the *dual-perspective* graph (Zheng et al., 2021) is the union of the top and
  bottom graphs and responds to peaks and pits alike.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import viz

# %%
# Top, bottom and difference graphs of one series
# -----------------------------------------------
# [snippet:dual]
y = vg.datasets.henon_map(70, random_state=2)
top = vg.nvg(y)
bottom = vg.bottom_visibility_graph(y, kind="nvg")
diff = vg.difference_visibility_graph(y)
dual = vg.dual_perspective_visibility_graph(y)
print(top, bottom, diff, dual, sep="\n")
# [/snippet:dual]
fig, axes = plt.subplots(3, 1, figsize=(9, 7.4))
viz.plot_visibility(top, ax=axes[0], style="stems", title="Top (ordinary) NVG — peaks are hubs")
viz.plot_visibility(bottom, ax=axes[1], style="stems", title="Bottom NVG — troughs are hubs")
viz.plot_visibility(diff, ax=axes[2], style="stems", title="Difference graph NVG − HVG")
fig.tight_layout()

# %%
# Parameter study: peak–pit asymmetry of different processes
# ----------------------------------------------------------
# For a process symmetric under :math:`y\\mapsto-y` the top and bottom degree
# distributions agree; a skewed process (here the squared AR(1) and the Hénon map)
# separates them.
for name, s in {"AR(1)": vg.datasets.ar1(20000, 0.5, random_state=0),
                "AR(1) squared": vg.datasets.ar1(20000, 0.5, random_state=0) ** 2,
                "Hénon x": vg.datasets.henon_map(20000, random_state=0)}.items():
    kt = vg.measures.degree_distribution(vg.nvg(s), kmax=60)[1]
    kb = vg.measures.degree_distribution(vg.bottom_visibility_graph(s), kmax=60)[1]
    print(f"{name:14s} JSD(top, bottom) = {vg.measures.distribution_divergence(kt, kb, 'jsd', base=2):.4f}")
_ = np
