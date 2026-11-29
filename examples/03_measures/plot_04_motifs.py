"""
Sequential visibility-graph motifs
==================================

Every run of :math:`n` consecutive observations induces a small subgraph that
always contains the path of consecutive nodes; the *motif* is the set of the
remaining edges. Its frequency profile along the series (Iacovacci and Lacasa,
2016) is a compact fingerprint. For the HVG the motif probabilities of an
uncorrelated series follow from counting orderings: with :math:`n=4` there are
five admissible motifs with probabilities :math:`1/3,1/4,1/4,1/12,1/12` (the
motif with both edges {0,2} and {1,3} is forbidden in any HVG).
"""

import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import measures as M
from visibgraph import viz

# %%
# Exact reference and measured profiles
# -------------------------------------
# [snippet:motifs]
print(M.iid_motif_profile("hvg", 4).round(4))
n = 30_000
graphs = {"logistic": vg.hvg(vg.datasets.logistic_map(n, random_state=0)),
          "AR(1) 0.8": vg.hvg(vg.datasets.ar1(n, 0.8, random_state=0)),
          "periodic T=5": vg.hvg(vg.datasets.periodic(n, 5, noise=0.05, random_state=0))}
# [/snippet:motifs]
fig, axes = plt.subplots(1, 2, figsize=(11, 3.4))
viz.plot_motif_profile(graphs, ax=axes[0], size=4, title="HVG motifs (size 4)")
viz.plot_motif_profile({k: vg.nvg(vg.datasets.logistic_map(5000, random_state=0)) if k == "logistic" else vg.nvg(vg.datasets.ar1(5000, 0.8, random_state=0))
                        for k in ("logistic", "AR(1) 0.8")}, ax=axes[1], size=4, reference=None, title="NVG motifs (size 4)")
fig.tight_layout()

# %%
# Parameter study: motif size
# ---------------------------
for size in (3, 4, 5):
    ref = M.iid_motif_profile("hvg", size)
    print(f"size {size}: {int((ref > 0).sum())} admissible HVG motifs of {ref.size} edge patterns")
