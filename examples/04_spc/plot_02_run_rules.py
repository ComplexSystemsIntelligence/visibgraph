"""
Western Electric and Nelson rules
=================================

The Western Electric rules flag four kinds of non-random patterns on a
Shewhart chart: (1) a point beyond :math:`3\\sigma`; (2) two of three
consecutive points beyond :math:`2\\sigma` on the same side; (3) four of five
beyond :math:`1\\sigma` on the same side; (4) eight consecutive points on the
same side of the centre line. Ferenczi et al. (2026) split each into an upward
and a downward check. Nelson (1984) extended the set to eight rules (trends,
alternation, stratification, mixtures).

Run rules are sensitive, but their false alarms add up: the parameter study
simulates in-control normal data and shows how often at least one rule fires as
the series gets longer.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import viz
from visibgraph.viz._style import CATEGORICAL, despine

# %%
# Rules on a series with several special causes
# ---------------------------------------------
# [snippet:rules]
rng = np.random.default_rng(7)
y = rng.normal(size=120)
y[20] = 3.6                                       # rule 1
y[45:53] = np.abs(y[45:53]) * 0.5 + 0.3           # rule 4 (eight above the centre line)
y[80:86] = np.linspace(-1.5, 1.6, 6)              # Nelson rule 3 (trend)
base = vg.Baseline(0.0, 1.0)
print(vg.western_electric(y, base))
print(vg.nelson_rules(y, base))
# [/snippet:rules]
fig, ax = plt.subplots(figsize=(10, 3.4))
viz.plot_control_chart(y, base, graph=vg.hvg(y), violations=vg.nelson_rules(y, base), ax=ax, title="Nelson rules on a chart with special causes")
fig.tight_layout()

# %%
# Parameter study: false alarms of run rules on in-control data
# -------------------------------------------------------------
# [snippet:false_alarms]
lengths = [10, 20, 50, 100, 200, 500]
rates = {r: [] for r in (1, 2, 3, 4)}
rates["any"] = []
for L in lengths:
    X = rng.normal(size=(2000, L))
    fired = np.array([[len(vg.western_electric(x, base, rules=[r])) > 0 for r in (1, 2, 3, 4)] for x in X])
    for q, r in enumerate((1, 2, 3, 4)):
        rates[r].append(fired[:, q].mean())
    rates["any"].append(fired.any(1).mean())
# [/snippet:false_alarms]
fig, ax = plt.subplots(figsize=(5.4, 3.6))
for (r, v), c in zip(rates.items(), CATEGORICAL):
    ax.plot(lengths, v, "o-", color=c if r != "any" else "black", ms=4, label=f"rule {r}" if r != "any" else "any rule")
ax.set_xscale("log")
ax.set_xlabel("length of an in-control series")
ax.set_ylabel("share of series with an alarm")
ax.legend(frameon=False, fontsize=8)
despine(ax)
ax.set_title("False alarms of the WE rules (normal data, known baseline)", fontsize=9, loc="left")
fig.tight_layout()
