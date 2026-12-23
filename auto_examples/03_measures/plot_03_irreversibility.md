> A stationary process is time-reversible if its statistics do not change when time runs backwards. Linear Gaussian processes are reversible; dissipative chaos is not.

Source: https://complexsystemsintelligence.github.io/visibgraph/auto_examples/03_measures/plot_03_irreversibility.html

# Time irreversibility and surrogate tests

A stationary process is time-reversible if its statistics do not change when time runs backwards. Linear Gaussian processes are reversible; dissipative chaos is not. The Kullback–Leibler divergence between the out-degree (future links) and in-degree (past links) distributions of the directed HVG estimates the degree of irreversibility (Lacasa et al., 2012). Whether a value is significant is decided against surrogates: shuffled series (no structure at all) or IAAFT surrogates (same values and spectrum, reversible by construction).

```Python
import matplotlib.pyplot as plt
import numpy as np

import visibgraph as vg
from visibgraph.viz._style import [BRAND](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.BRAND.html#visibgraph.viz.BRAND), GRAY, VERM, despine

```

## Irreversibility of six processes

```Python
n = 4000
series = {"white noise": [vg.datasets.white_noise](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.white_noise.html#visibgraph.datasets.white_noise)(n, random_state=0), "AR(1) 0.8": [vg.datasets.ar1](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.ar1.html#visibgraph.datasets.ar1)(n, 0.8, random_state=0),
          "fGn H=0.8": [vg.datasets.fgn](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.fgn.html#visibgraph.datasets.fgn)(n, 0.8, random_state=0), "logistic map": [vg.datasets.logistic_map](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.logistic_map.html#visibgraph.datasets.logistic_map)(n, random_state=0),
          "Hénon map": [vg.datasets.henon_map](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.henon_map.html#visibgraph.datasets.henon_map)(n, random_state=0), "Lorenz x": [vg.datasets.lorenz](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.lorenz.html#visibgraph.datasets.lorenz)(n, dt=0.05, random_state=0)}
stat = lambda s: vg.irreversibility(s, statistic="kld")  # noqa: E731
tests = {k: vg.surrogate_test(v, stat, method="iaaft", n_surrogates=39, alternative="greater", random_state=1) for k, v in series.items()}
for k, r in tests.items():
    print(f"{k:13s} KLD={r.statistic:.4f}  surrogate mean={r.surrogates.mean():.4f}  p={r.p_value:.3f}")
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(7, 3.4))
for q, r in enumerate(tests.values()):
    ax.scatter([np.full](https://numpy.org/doc/stable/reference/generated/numpy.full.html#numpy.full)(r.surrogates.size, q) + [np.random.default_rng](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng)(q).uniform(-0.15, 0.15, r.surrogates.size), r.surrogates,
               s=8, color=GRAY, alpha=0.6)
    ax.scatter([q], [r.statistic], s=50, color=VERM if r.p_value < 0.05 else [BRAND](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.BRAND.html#visibgraph.viz.BRAND), zorder=3)
ax.set_yscale("symlog", linthresh=1e-3)
ax.set_xticks(range(len(tests)), list(tests), fontsize=8)
ax.set_ylabel("KLD(out || in)")
despine(ax)
ax.set_title("Irreversibility (dots: series, gray: IAAFT surrogates; vermilion = significant)", fontsize=9, loc="left")
fig.tight_layout()

```

![Irreversibility (dots: series, gray: IAAFT surrogates; vermilion = significant)](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_03_irreversibility_001.png)

```
white noise   KLD=0.0017  surrogate mean=0.0025  p=0.825
AR(1) 0.8     KLD=0.0037  surrogate mean=0.0019  p=0.100
fGn H=0.8     KLD=0.0023  surrogate mean=0.0022  p=0.400
logistic map  KLD=0.3619  surrogate mean=0.0022  p=0.025
Hénon map     KLD=0.1692  surrogate mean=0.0020  p=0.025
Lorenz x      KLD=0.0046  surrogate mean=0.0022  p=0.150

```

## Parameter study: length of the series

```Python
for n in (500, 2000, 8000, 32000):
    print(f"N={n:6d}: logistic {vg.irreversibility([vg.datasets.logistic_map](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.logistic_map.html#visibgraph.datasets.logistic_map)(n, random_state=2)):.4f}   "
          f"AR(1) {vg.irreversibility([vg.datasets.ar1](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.ar1.html#visibgraph.datasets.ar1)(n, 0.8, random_state=2)):.4f}")

```

```
N=   500: logistic 0.2700   AR(1) 0.0065
N=  2000: logistic 0.3560   AR(1) 0.0035
N=  8000: logistic 0.3627   AR(1) 0.0007
N= 32000: logistic 0.3677   AR(1) 0.0005

```

**Total running time of the script:** (0 minutes 3.503 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
