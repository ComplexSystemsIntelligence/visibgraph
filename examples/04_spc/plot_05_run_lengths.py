"""
Average run length from visibility spans
========================================

The paper interprets the mean span of the visibility edges between labelled
states as an estimate of the average run length (ARL). The following
proposition makes this precise. Let :math:`u` be a control limit. Two
consecutive exceedances :math:`y_i\\ge u`, :math:`y_j\\ge u` — every observation
between them below :math:`u` — always see each other horizontally, because all
intermediate values are below :math:`\\min(y_i,y_j)`. The spans of these edges
are therefore exactly the times between successive alarms of the limit, and
their mean is the empirical ARL. For an in-control normal process the one-sided
ARL of the :math:`3\\sigma` limit is :math:`1/(1-\\Phi(3))\\approx740.8`.
"""

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph.viz._style import BRAND, INK, VERM, despine

# %%
# Run lengths read off the HVG
# ----------------------------
# [snippet:arl]
y = vg.datasets.white_noise(500_000, random_state=3)
G = vg.hvg(y)
rl = vg.visibility_run_lengths(G, level=3.0)                 # spans of edges between consecutive exceedances
print("identical to the direct run lengths:", np.array_equal(rl, vg.spc.run_lengths(y, 3.0)))
print(f"empirical ARL {rl.mean():.1f}, theory {vg.spc.arl_normal(3.0, two_sided=False):.1f}")
# [/snippet:arl]
fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
axes[0].hist(rl, bins=40, color=BRAND, density=True)
x = np.linspace(0, rl.max(), 200)
p = 1 / vg.spc.arl_normal(3.0, two_sided=False)
axes[0].plot(x, p * np.exp(-p * x), color=VERM, lw=1.2, label="geometric law")
axes[0].set_xlabel("run length (samples)")
axes[0].legend(frameon=False)
despine(axes[0])
axes[0].set_title("Run lengths of the 3σ limit from HVG edges", fontsize=10, loc="left")

# %%
# Parameter study: ARL against the limit
# --------------------------------------
ks = np.linspace(1.5, 3.2, 9)
emp = [vg.visibility_run_lengths(G, level=k).mean() for k in ks]
axes[1].semilogy(ks, [vg.spc.arl_normal(k, two_sided=False) for k in ks], "-", color=INK, lw=1, label="theory 1/(1-Φ(k))")
axes[1].semilogy(ks, emp, "o", color=VERM, ms=5, label="mean HVG span")
axes[1].set_xlabel("limit $k\\sigma$")
axes[1].set_ylabel("ARL")
axes[1].legend(frameon=False)
despine(axes[1])
axes[1].set_title("One-sided ARL", fontsize=10, loc="left")
fig.tight_layout()
