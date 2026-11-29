"""
Other routes from series to networks
====================================

Visibility graphs are one of several ways to turn a series into a network.
Three other widely used constructions make useful comparisons:

* the *ordinal partition network* (Small, 2013; McCullough et al., 2015) — nodes
  are ordinal patterns of :math:`d` consecutive values, edges the transitions
  between consecutive patterns;
* the *quantile graph* (Campanharo et al., 2011) — nodes are quantile bins,
  edges transition probabilities; a random walk on it maps back to a series;
* the *recurrence network* (Marwan et al., 2009) — nodes are states of the delay
  embedding, linked when they are close.

Unlike these, the visibility graph keeps one node per observation and needs no
embedding, binning or threshold.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import viz

# %%
# Four networks of the logistic map
# ---------------------------------
# [snippet:others]
y = vg.datasets.logistic_map(3000, random_state=0)
opn = vg.networks.ordinal_partition_network(y, order=4)
qg = vg.networks.quantile_graph(y, q=8)
rn = vg.networks.recurrence_network(y[:400], dim=2, recurrence_rate=0.03)
G = vg.hvg(y[:60])
print("ordinal patterns observed:", opn.number_of_nodes(), "of 24 (forbidden patterns reveal determinism)")
# [/snippet:others]
fig, axes = plt.subplots(2, 2, figsize=(9, 8))
viz.plot_graph(G, ax=axes[0, 0], layout="kamada_kawai", title="HVG (60 observations)")
viz.plot_network(opn, ax=axes[0, 1], layout="spring", title="Ordinal partition network (d=4)")
viz.plot_network(qg, ax=axes[1, 0], title="Quantile graph (8 bins)")
import networkx as nx  # noqa: E402

pos = {k: (rn.nodes[k]["value"], y[k + 1]) for k in rn.nodes}
nx.draw_networkx_edges(rn, pos, ax=axes[1, 1], width=0.2, alpha=0.3)
nx.draw_networkx_nodes(rn, pos, ax=axes[1, 1], node_size=4, node_color="#285780")
axes[1, 1].set_title("Recurrence network (delay plane)", fontsize=10, loc="left")
axes[1, 1].set_axis_off()
fig.tight_layout()

# %%
# Parameter study: walking back from the quantile graph
# -----------------------------------------------------
# The random walk on the quantile graph reproduces the distribution and the
# one-step transitions, but not the determinism of the map: its HVG has the
# tail exponent of a correlated stochastic process rather than that of chaos.
w = vg.networks.quantile_graph_walk(qg, 3000, random_state=1)
for name, s in (("logistic map", y), ("quantile-graph walk", w)):
    print(f"{name:20s} lambda = {vg.exponential_fit(vg.hvg(s))['lambda']:.3f}")
_ = np
