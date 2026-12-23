> The horizontal visibility graph of a series of independent, identically distributed continuous values has the degree distribution whatever the distribution of the values (Luque et al., 2009): only the order of the values matters…

Source: https://complexsystemsintelligence.github.io/visibgraph/auto_examples/01_basics/plot_03_exact_results.html

# Exact results for uncorrelated and periodic series

The horizontal visibility graph of a series of independent, identically distributed continuous values has the degree distribution

$$
P(k)=\tfrac13\bigl(\tfrac23\bigr)^{k-2},\qquad k\ge 2,
$$

whatever the distribution of the values (Luque et al., 2009): only the order of the values matters, and every order is equally likely. Its mean degree is 4. The directed graph splits the degree into links to the past and to the future, each distributed as $P(k)=2^{-k}$ (Lacasa et al., 2012). A periodic series of period $T$ has mean degree $4(1-1/(2T))$ (Núñez et al., 2012). These results are the reference against which a real series is read.

```Python
import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph import measures as M
from visibgraph import viz
from visibgraph.viz._style import [BRAND](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.BRAND.html#visibgraph.viz.BRAND), INK, VERM, despine

```

## Universality: three distributions, one degree distribution

```Python
graphs = {d: vg.hvg([vg.datasets.white_noise](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.white_noise.html#visibgraph.datasets.white_noise)(100_000, d, random_state=1)) for d in ("normal", "uniform", "exponential")}
for d, G in graphs.items():
    print(f"{d:12s} mean degree {G.degree().mean():.4f}   lambda {[M.exponential_fit](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.exponential_fit.html#visibgraph.measures.exponential_fit)(G)['lambda']:.4f}")
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(10, 3.6))
[viz.plot_degree_distribution](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_degree_distribution.html#visibgraph.viz.plot_degree_distribution)(graphs, ax=axes[0], title="HVG of i.i.d. series")

```

![HVG of i.i.d. series](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_03_exact_results_001.png)

```
normal       mean degree 3.9995   lambda 0.4042
uniform      mean degree 3.9995   lambda 0.4061
exponential  mean degree 3.9997   lambda 0.4056

<Axes: title={'left': 'HVG of i.i.d. series'}, xlabel='degree $k$', ylabel='$P(k)$'>

```

## Links to the past and to the future

```Python
G = vg.hvg([vg.datasets.white_noise](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.white_noise.html#visibgraph.datasets.white_noise)(100_000, random_state=2), directed=True)
for which, c in (("in", [BRAND](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.BRAND.html#visibgraph.viz.BRAND)), ("out", VERM)):
    k, p = [M.degree_distribution](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.degree_distribution.html#visibgraph.measures.degree_distribution)(G, which, kmax=12)
    axes[1].semilogy(k[1:], p[1:], "o", color=c, label=f"{which}-degree", ms=4)
kk = [np.arange](https://numpy.org/doc/stable/reference/generated/numpy.arange.html#numpy.arange)(1, 13)
axes[1].semilogy(kk, [M.dhvg_iid_distribution](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.dhvg_iid_distribution.html#visibgraph.measures.dhvg_iid_distribution)(kk), "--", color=INK, lw=1, label="$2^{-k}$")
axes[1].set_xlabel("degree $k$")
axes[1].legend(frameon=False, fontsize=8)
despine(axes[1])
axes[1].set_title("Directed HVG of an i.i.d. series", fontsize=10, loc="left")
fig.tight_layout()

```

## Parameter study: the period of a periodic series

```Python
periods = [np.arange](https://numpy.org/doc/stable/reference/generated/numpy.arange.html#numpy.arange)(1, 21)
kbar = [vg.hvg([vg.datasets.periodic](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.periodic.html#visibgraph.datasets.periodic)(20_000, T, random_state=T)).degree().mean() for T in periods]
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.2, 3.4))
ax.plot(periods, [[M.periodic_mean_degree](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.periodic_mean_degree.html#visibgraph.measures.periodic_mean_degree)(T) for T in periods], "-", color=INK, lw=1, label=r"$4(1-\frac{1}{2T})$")
ax.plot(periods, kbar, "o", color=VERM, ms=4, label="measured")
ax.axhline(4, color="gray", lw=0.6, ls=":")
ax.set_xlabel("period $T$")
ax.set_ylabel("mean degree")
ax.legend(frameon=False)
despine(ax)
ax.set_title("Mean degree of periodic series", fontsize=10, loc="left")
fig.tight_layout()

```

![Mean degree of periodic series](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_03_exact_results_002.png)

**Total running time of the script:** (0 minutes 1.060 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
