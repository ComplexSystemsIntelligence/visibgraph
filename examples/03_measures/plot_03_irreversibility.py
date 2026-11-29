"""
Time irreversibility and surrogate tests
========================================

A stationary process is time-reversible if its statistics do not change when
time runs backwards. Linear Gaussian processes are reversible; dissipative
chaos is not. The Kullback–Leibler divergence between the out-degree (future
links) and in-degree (past links) distributions of the directed HVG estimates
the degree of irreversibility (Lacasa et al., 2012). Whether a value is
significant is decided against surrogates: shuffled series (no structure at
all) or IAAFT surrogates (same values and spectrum, reversible by construction).
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph.viz._style import BRAND, GRAY, VERM, despine

# %%
# Irreversibility of six processes
# --------------------------------
# [snippet:irrev]
n = 4000
series = {"white noise": vg.datasets.white_noise(n, random_state=0), "AR(1) 0.8": vg.datasets.ar1(n, 0.8, random_state=0),
          "fGn H=0.8": vg.datasets.fgn(n, 0.8, random_state=0), "logistic map": vg.datasets.logistic_map(n, random_state=0),
          "Hénon map": vg.datasets.henon_map(n, random_state=0), "Lorenz x": vg.datasets.lorenz(n, dt=0.05, random_state=0)}
stat = lambda s: vg.irreversibility(s, statistic="kld")  # noqa: E731
tests = {k: vg.surrogate_test(v, stat, method="iaaft", n_surrogates=39, alternative="greater", random_state=1) for k, v in series.items()}
for k, r in tests.items():
    print(f"{k:13s} KLD={r.statistic:.4f}  surrogate mean={r.surrogates.mean():.4f}  p={r.p_value:.3f}")
# [/snippet:irrev]
fig, ax = plt.subplots(figsize=(7, 3.4))
for q, r in enumerate(tests.values()):
    ax.scatter(np.full(r.surrogates.size, q) + np.random.default_rng(q).uniform(-0.15, 0.15, r.surrogates.size), r.surrogates,
               s=8, color=GRAY, alpha=0.6)
    ax.scatter([q], [r.statistic], s=50, color=VERM if r.p_value < 0.05 else BRAND, zorder=3)
ax.set_yscale("symlog", linthresh=1e-3)
ax.set_xticks(range(len(tests)), list(tests), fontsize=8)
ax.set_ylabel("KLD(out || in)")
despine(ax)
ax.set_title("Irreversibility (dots: series, gray: IAAFT surrogates; vermilion = significant)", fontsize=9, loc="left")
fig.tight_layout()

# %%
# Parameter study: length of the series
# -------------------------------------
for n in (500, 2000, 8000, 32000):
    print(f"N={n:6d}: logistic {vg.irreversibility(vg.datasets.logistic_map(n, random_state=2)):.4f}   "
          f"AR(1) {vg.irreversibility(vg.datasets.ar1(n, 0.8, random_state=2)):.4f}")
