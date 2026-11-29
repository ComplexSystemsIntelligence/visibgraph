"""
Algorithms and their cost
=========================

The natural visibility graph is computed by divide and conquer (Lan et al.,
2015): the maximum of a segment blocks every line of sight across it, so after
the visible neighbours of the maximum have been found the two halves are
independent. The average cost is :math:`O(N\\log N)`, the worst case (a
monotone series) :math:`O(N^2)`. A vectorized scan from every node and the
brute-force check of the definition are available for comparison. The
horizontal visibility graph needs a single pass with a stack, :math:`O(N)`.

The figure shows the measured running times; the dashed lines are slopes 1 and 2
on the log–log scale.
"""

import time

import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph.viz._style import BRAND, GREEN, VERM, despine

# %%
# The three NVG algorithms give identical graphs
# ----------------------------------------------
# [snippet:methods]
y = np.random.default_rng(0).normal(size=300)
edges = {m: vg.nvg(y, method=m).edges for m in ("dc", "scan", "naive")}
print({m: e.shape[0] for m, e in edges.items()},
      "identical:", all(np.array_equal(edges["dc"], e) for e in edges.values()))
# [/snippet:methods]

# %%
# Running time against the length of the series
# ---------------------------------------------
rng = np.random.default_rng(1)
sizes = [500, 1000, 2000, 4000, 8000, 16000, 32000]
res = {"NVG divide & conquer": [], "NVG scan": [], "HVG stack": [], "NVG d&c, random walk": []}
for n in sizes:
    y = rng.normal(size=n)
    w = np.cumsum(rng.normal(size=n))
    for name, f in (("NVG divide & conquer", lambda y=y: vg.nvg(y, method="dc")),
                    ("NVG scan", lambda y=y: vg.nvg(y, method="scan")),
                    ("HVG stack", lambda y=y: vg.hvg(y)),
                    ("NVG d&c, random walk", lambda w=w: vg.nvg(w, method="dc"))):
        if name == "NVG scan" and n > 16000:
            res[name].append(np.nan)
            continue
        t0 = time.perf_counter()
        f()
        res[name].append(time.perf_counter() - t0)

fig, ax = plt.subplots(figsize=(5.6, 4))
for (name, ts), c in zip(res.items(), [BRAND, VERM, GREEN, "#CC79A7"]):
    ax.loglog(sizes, ts, "o-", color=c, label=name, ms=4)
x = np.array(sizes, float)
ax.loglog(x, 2e-6 * x, "--", color="gray", lw=0.8)
ax.loglog(x, 2e-9 * x**2, ":", color="gray", lw=0.8)
ax.set_xlabel("length of the series $N$")
ax.set_ylabel("seconds")
ax.legend(frameon=False, fontsize=8)
despine(ax)
ax.set_title("Construction time", fontsize=10, loc="left")
fig.tight_layout()

# %%
# Parameter study: worst case of divide and conquer
# -------------------------------------------------
# A monotone series is the worst case: the maximum is always at the end and the
# recursion degenerates into a scan. Long series of this kind are better
# handled with a limited horizon ``max_span``, which keeps only edges up to a
# given temporal length.
y = np.sort(np.random.default_rng(2).normal(size=4000))
for ms in (None, 200, 50):
    t0 = time.perf_counter()
    G = vg.nvg(y, max_span=ms)
    print(f"max_span={ms}: {G.n_edges} edges in {time.perf_counter() - t0:.3f} s")
