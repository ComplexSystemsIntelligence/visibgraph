> Ferenczi, Kummer and Abonyi (2026) describe a visibility graph by eight structural measures: density, average degree, diameter, the number of communities and the modularity of the best partition, average clustering, transitivity…

Source: https://complexsystemsintelligence.github.io/visibgraph/auto_examples/03_measures/plot_05_features.html

# Global and node features

Ferenczi, Kummer and Abonyi (2026) describe a visibility graph by eight structural measures: density, average degree, diameter, the number of communities and the modularity of the best partition, average clustering, transitivity and degree assortativity. `vg.graph_features(G,"all")` adds further measures (degree spread and entropy, tail exponent, spans, path length, articulation points, irreversibility, horizons, algebraic connectivity). `vg.node_features` returns a table with one row per observation.

The heatmap compares the standardized features of six processes; each column is a feature, so the rows are fingerprints.

```Python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import visibgraph as vg
from visibgraph.viz._style import DIVERGING

```

## A feature table of six processes

```Python
n = 400
gens = {"white noise": lambda s: [vg.datasets.white_noise](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.white_noise.html#visibgraph.datasets.white_noise)(n, random_state=s),
        "AR(1) 0.9": lambda s: [vg.datasets.ar1](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.ar1.html#visibgraph.datasets.ar1)(n, 0.9, random_state=s),
        "AR(1) -0.7": lambda s: [vg.datasets.ar1](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.ar1.html#visibgraph.datasets.ar1)(n, -0.7, random_state=s),
        "logistic": lambda s: [vg.datasets.logistic_map](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.logistic_map.html#visibgraph.datasets.logistic_map)(n, random_state=s),
        "periodic T=7": lambda s: [vg.datasets.periodic](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.periodic.html#visibgraph.datasets.periodic)(n, 7, noise=0.3, random_state=s),
        "random walk": lambda s: [np.cumsum](https://numpy.org/doc/stable/reference/generated/numpy.cumsum.html#numpy.cumsum)([vg.datasets.white_noise](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.white_noise.html#visibgraph.datasets.white_noise)(n, random_state=s))}
rows = 
for name, g in gens.items():
    for s in range(5):
        rows.append({"process": name, **vg.graph_features(vg.hvg(g(s)), "all")})
F = [pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)(rows).groupby("process", sort=False).mean()
print(F.round(3).T)
Z = (F - F.mean()) / F.std().replace(0, 1)
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(10, 3.4))
im = ax.imshow(Z.to_numpy(), cmap=DIVERGING.reversed(), vmin=-2, vmax=2, aspect="auto")
ax.set_yticks(range(len(Z)), Z.index, fontsize=8)
ax.set_xticks(range(Z.shape[1]), [c.replace("_", " ") for c in Z.columns], rotation=55, ha="right", fontsize=7)
[plt.colorbar](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.colorbar.html#matplotlib.pyplot.colorbar)(im, ax=ax, fraction=0.02, pad=0.01).set_label("z-score", fontsize=8)
ax.set_title("HVG features of six processes (mean of five series)", fontsize=10, loc="left")
fig.tight_layout()

```

![HVG features of six processes (mean of five series)](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_05_features_001.png)

```
process                 white noise  AR(1) 0.9  ...  periodic T=7  random walk
density                       0.010      0.010  ...         0.010        0.009
average_degree                3.934      3.895  ...         3.929        3.738
diameter                     15.400     29.000  ...        14.200       57.000
n_communities                11.000     12.400  ...         9.600       15.800
modularity                    0.832      0.843  ...         0.830        0.871
average_clustering            0.648      0.610  ...         0.650        0.596
transitivity                  0.347      0.388  ...         0.347        0.394
assortativity                 0.129      0.029  ...         0.230        0.044
max_degree                   14.200     11.800  ...        14.400       10.600
degree_std                    2.290      1.852  ...         2.290        1.740
degree_entropy                2.715      2.644  ...         2.521        2.543
lambda                        0.421      0.560  ...         0.408        0.622
mean_span                     4.480      7.109  ...         4.035        5.513
max_span                    171.600    149.400  ...       163.800      117.200
average_path_length           6.781     12.257  ...         6.471       22.516
n_articulation_points        10.200     18.000  ...        11.200       49.400
irreversibility               0.005      0.004  ...         0.117        0.004
mean_horizon                  9.812     14.849  ...         8.925       11.340
algebraic_connectivity        0.010      0.003  ...         0.007        0.001

[19 rows x 6 columns]

```

## Parameter study: node features

```Python
nf = vg.node_features(vg.hvg(gens["logistic"](0)))
print(nf.describe().loc[["mean", "max"]].round(2))
print("correlation value / horizon:", [np.corrcoef](https://numpy.org/doc/stable/reference/generated/numpy.corrcoef.html#numpy.corrcoef)(nf["value"], nf["horizon_past"] + nf["horizon_future"])[0, 1].round(3))

```

```
       time  value  degree  ...  horizon_past  horizon_future  mean_span
mean  199.5   0.51    3.94  ...          5.06             4.2       2.30
max   399.0   1.00   25.00  ...        177.00           177.0      35.28

[2 rows x 9 columns]
correlation value / horizon: 0.36

```

**Total running time of the script:** (0 minutes 4.399 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
