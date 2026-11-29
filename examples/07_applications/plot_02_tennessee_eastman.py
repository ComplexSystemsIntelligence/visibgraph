"""
Monitoring the Tennessee Eastman process
========================================

The Tennessee Eastman process (Downs and Vogel, 1993) is a standard benchmark
of industrial process monitoring: 52 variables sampled every three minutes, a
fault introduced after eight hours (sample 160) in each test run. This example
monitors a run with fault 1 (a step in the A/C feed ratio) with SPC-labelled
visibility graphs:

1. the Phase-I baseline of every variable is estimated on the normal training
   run (500 samples, sample standard deviation) and frozen;
2. every variable of the test run gets its SPC zones; the heatmap shows the
   observations in zone A or beyond;
3. for causal windows of 20 samples the monitoring statistics are the share of
   variables beyond the :math:`3\\sigma` limits, the share in zone A or beyond,
   and the average edge overlap of the multiplex HVG of the standardized
   variables — how strongly the variables move together.

Process variables are autocorrelated, which inflates the run rules 2–4
(they assume independent observations); the zone-based statistics stay calm
before the fault.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph.viz._style import BRAND, BRAND_HEAT, GREEN, VERM, despine

# %%
# Frozen baselines and zones
# --------------------------
# [snippet:tep]
train = vg.datasets.load_tep(0, "train")
test = vg.datasets.load_tep(1)
start = test.attrs["fault_start"]
base = {c: vg.estimate_baseline(train[c], "std") for c in train.columns}
active = [c for c in train.columns if base[c].sigma > 1e-9]
zones = np.column_stack([vg.spc_zones(test[c], base[c]) for c in active])
beyond = np.isin(zones, [0, 7])                 # beyond the 3-sigma limits
outer = np.isin(zones, [0, 1, 6, 7])            # zone A or beyond
Z = (test[active] - np.array([base[c].mu for c in active])) / np.array([base[c].sigma for c in active])
M = vg.multiplex_visibility_graph(Z, kind="hvg")
# [/snippet:tep]

# %%
# Window statistics
# -----------------
# [snippet:windows]
ends, s_beyond, s_outer, overlap = [], [], [], []
for s, e in vg.sliding_windows(len(test), 20, 2):
    ends.append(e - 1)
    s_beyond.append(beyond[s:e].any(0).mean())
    s_outer.append(outer[s:e].mean())
    overlap.append(M.window(s, e).edge_overlap())
ends = np.array(ends)
pre, post = ends < start, ends >= start + 20
for name, v in (("beyond limits", s_beyond), ("zone A or beyond", s_outer), ("edge overlap", overlap)):
    v = np.asarray(v)
    print(f"{name:17s} before {v[pre].mean():.3f}   after {v[post].mean():.3f}")
# [/snippet:windows]
fig, axes = plt.subplots(3, 1, figsize=(11, 7.6), sharex=True, gridspec_kw={"height_ratios": [1.4, 1, 1]})
order = np.argsort(-outer[start:].mean(0))[:20]
axes[0].imshow(outer[:, order].T, aspect="auto", cmap=BRAND_HEAT, interpolation="nearest", extent=[0, len(test), 20, 0])
axes[0].set_yticks(np.arange(20) + 0.5, [active[k] for k in order], fontsize=6)
axes[0].set_title("Fault 1: observations in zone A or beyond (20 most affected variables)", fontsize=9, loc="left")
axes[1].plot(ends, s_beyond, color=VERM, label="share of variables beyond the limits")
axes[1].plot(ends, s_outer, color=BRAND, label="share of observations in zone A or beyond")
axes[1].legend(frameon=False, fontsize=8, loc="upper left")
axes[2].plot(ends, overlap, color=GREEN)
axes[2].set_ylabel("multiplex edge\noverlap")
axes[2].set_xlabel("sample (3 min)")
for ax in axes:
    ax.axvline(start, color="black", lw=1, ls="--")
for ax in axes[1:]:
    despine(ax)
fig.tight_layout()

# %%
# Parameter study: other faults
# -----------------------------
for f in (0, 4, 5, 6, 11):
    d = vg.datasets.load_tep(f)
    zz = np.column_stack([vg.spc_zones(d[c], base[c]) for c in active])
    b = np.isin(zz, [0, 7])
    top = active[int(np.argmax(b[200:].mean(0)))]
    print(f"fault {f:2d} ({vg.datasets.TEP_FAULTS[f]}): beyond-limit rate {b[:160].mean():.3f} before, "
          f"{b[200:].mean():.3f} after; most affected {top}")
