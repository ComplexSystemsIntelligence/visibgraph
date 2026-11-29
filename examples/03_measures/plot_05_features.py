"""
Global and node features
========================

Ferenczi, Kummer and Abonyi (2026) describe a visibility graph by eight
structural measures: density, average degree, diameter, the number of
communities and the modularity of the best partition, average clustering,
transitivity and degree assortativity. ``vg.graph_features(G, "all")`` adds
further measures (degree spread and entropy, tail exponent, spans, path length,
articulation points, irreversibility, horizons, algebraic connectivity).
``vg.node_features`` returns a table with one row per observation.

The heatmap compares the standardized features of six processes; each column
is a feature, so the rows are fingerprints.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import visibgraph as vg
from visibgraph.viz._style import DIVERGING

# %%
# A feature table of six processes
# --------------------------------
# [snippet:features]
n = 400
gens = {"white noise": lambda s: vg.datasets.white_noise(n, random_state=s),
        "AR(1) 0.9": lambda s: vg.datasets.ar1(n, 0.9, random_state=s),
        "AR(1) -0.7": lambda s: vg.datasets.ar1(n, -0.7, random_state=s),
        "logistic": lambda s: vg.datasets.logistic_map(n, random_state=s),
        "periodic T=7": lambda s: vg.datasets.periodic(n, 7, noise=0.3, random_state=s),
        "random walk": lambda s: np.cumsum(vg.datasets.white_noise(n, random_state=s))}
rows = []
for name, g in gens.items():
    for s in range(5):
        rows.append({"process": name, **vg.graph_features(vg.hvg(g(s)), "all")})
F = pd.DataFrame(rows).groupby("process", sort=False).mean()
print(F.round(3).T)
# [/snippet:features]
Z = (F - F.mean()) / F.std().replace(0, 1)
fig, ax = plt.subplots(figsize=(10, 3.4))
im = ax.imshow(Z.to_numpy(), cmap=DIVERGING.reversed(), vmin=-2, vmax=2, aspect="auto")
ax.set_yticks(range(len(Z)), Z.index, fontsize=8)
ax.set_xticks(range(Z.shape[1]), [c.replace("_", " ") for c in Z.columns], rotation=55, ha="right", fontsize=7)
plt.colorbar(im, ax=ax, fraction=0.02, pad=0.01).set_label("z-score", fontsize=8)
ax.set_title("HVG features of six processes (mean of five series)", fontsize=10, loc="left")
fig.tight_layout()

# %%
# Parameter study: node features
# ------------------------------
# [snippet:nodes]
nf = vg.node_features(vg.hvg(gens["logistic"](0)))
print(nf.describe().loc[["mean", "max"]].round(2))
print("correlation value / horizon:", np.corrcoef(nf["value"], nf["horizon_past"] + nf["horizon_future"])[0, 1].round(3))
# [/snippet:nodes]
