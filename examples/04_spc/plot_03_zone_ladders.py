"""
Transition networks and zone ladders
====================================

Two aggregate networks summarize a labelled series on the level of the zones
(Ferenczi et al., 2026): the *state transition network* links the zones of
consecutive observations (self-loops are persistence), the *zone-aggregated
visibility graph* sums the visibility edges between zones. The zone ladder
draws both in one frame: zones stacked from LCL to UCL, transitions on the
left, visibility on the right. Each rule leaves its own trace: rule 4 a heavy
self-loop on one side, rule 1 an isolated limit zone with long lines of sight,
rule 2 self-visibility in zone A.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import viz

# %%
# One series of every class
# -------------------------
# [snippet:ladders]
bench = vg.datasets.load_six_sigma_benchmark(n_per_class=40)
Z = bench.zones()
picks = {"control": 3, "rule 1 up": 41, "rule 2 up": 120, "rule 3 up": 0, "rule 4 up": 0}
for cls, rule in zip(list(picks)[3:], (3, 4)):
    picks[cls] = int(np.nonzero((bench.rule == rule) & (bench.direction == "up"))[0][0])
graphs = {}
for name, i in picks.items():
    s = max(0, bench.start[i] - 6) if bench.rule[i] else 30
    sl = slice(s, s + 25)
    graphs[name] = vg.hvg(bench.X[i, sl], labels=Z[i, sl], label_names=vg.SPC_ZONES.names)
# [/snippet:ladders]
fig, axes = plt.subplots(2, 3, figsize=(11, 8.6))
for ax, (name, G) in zip(axes.ravel(), graphs.items()):
    viz.plot_zone_ladder(G, ax=ax, title=name)
axes[1, 2].set_axis_off()
axes[1, 2].text(0.05, 0.6, "left: transitions between\nconsecutive observations\n(loops: persistence)\n\nright: visibility edges\nbetween zones (loops:\nedges | mean span)",
                fontsize=10, va="center", transform=axes[1, 2].transAxes)
fig.tight_layout()

# %%
# Parameter study: weighting of the transition network
# ----------------------------------------------------
# [snippet:stn]
G = graphs["rule 4 up"]
for w in ("frequency", "probability", "distance"):
    S = vg.state_transition_network(G.labels, vg.SPC_ZONES.names, weighting=w)
    top = sorted(S.edges(data=True), key=lambda e: -e[2]["weight"])[:3]
    print(w, [(a, b, round(d["weight"], 2)) for a, b, d in top])
# [/snippet:stn]
