"""
SPC-labelled horizontal visibility graphs
=========================================

Ferenczi, Kummer and Abonyi (2026) label every node of a horizontal visibility
graph with the zone of a Shewhart control chart: C (within :math:`1\\sigma` of
the centre line), B (:math:`1`–:math:`2\\sigma`), A (:math:`2`–:math:`3\\sigma`)
and beyond the limits, on either side of the centre line — eight zones coded
LCL, A\\ :sup:`-`, ..., A\\ :sup:`+`, UCL. The Phase-I baseline
:math:`(\\mu,\\sigma)` is estimated once and frozen. The labelled graph can then
be read against the run rules of statistical process control.

The case study reproduces the situation discussed in the paper: a window of
ten points with a Western Electric rule-2 violation (two of three consecutive
points in zone A on the same side). The two A\\ :sup:`+` points become hubs of
the graph and see each other over two steps — the *self-visibility* of zone
A\\ :sup:`+` at distance 2 in the zone-aggregated graph.
"""

import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import viz

# %%
# A rule-2 window of the benchmark
# --------------------------------
# [snippet:labelled]
bench = vg.datasets.load_six_sigma_benchmark(n_per_class=60)
i, (s, e) = 120, (10, 20)                         # rule 2 upward, injected at sample 14
base = bench.baseline(i)                          # frozen Phase-I statistics of the series
y = bench.X[i, s:e]
zones = vg.spc_zones(y, base)
G = vg.hvg(y, labels=zones, label_names=vg.SPC_ZONES.names)
print([G.label_of(k) for k in range(G.n_nodes)])
print("degrees:", G.degree())
print(vg.label_visibility_matrix(G, statistic="count").loc[["C+", "B+", "A+"], ["C+", "B+", "A+"]])
print(vg.label_visibility_matrix(G, statistic="mean_span").loc["A+", "A+"], "= span of the A+ self-visibility")
# [/snippet:labelled]

fig = plt.figure(figsize=(11, 4.4))
gs = fig.add_gridspec(1, 3, width_ratios=[1.5, 1.0, 1.1])
ax0 = fig.add_subplot(gs[0])
viz.plot_control_chart(y, base, t=range(s, e), graph=G, ax=ax0, title="Window with a rule-2 violation (marker area = degree)")
ax1 = fig.add_subplot(gs[1])
G.t = G.t + s
viz.plot_visibility(G, ax=ax1, color_by="label", highlight=[4, 6], title="Labelled HVG")
ax2 = fig.add_subplot(gs[2])
viz.plot_zone_ladder(G, ax=ax2, show="visibility", title="Zone-aggregated HVG")
fig.tight_layout()

# %%
# Parameter study: the same series, longer windows
# ------------------------------------------------
# With longer windows the injected pattern competes with chance visits to the
# outer zones; the A+ self-visibility count grows with the window.
for w in (10, 20, 50, 100):
    a, b = max(0, 15 - w // 2), max(0, 15 - w // 2) + w
    Gw = vg.hvg(bench.X[i, a:b], labels=vg.spc_zones(bench.X[i, a:b], base), label_names=vg.SPC_ZONES.names)
    C = vg.label_visibility_matrix(Gw, statistic="count")
    print(f"window {w:3d}: A+ points {int((Gw.labels == 6).sum())}, A+–A+ edges {int(C.loc['A+', 'A+'])}")
