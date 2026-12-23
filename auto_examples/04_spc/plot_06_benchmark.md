> The benchmark of Ferenczi, Kummer and Abonyi (2026) consists of 5000 series of 100 standard normal values.

Source: https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_06_benchmark.html

# The six-sigma benchmark

The benchmark of Ferenczi, Kummer and Abonyi (2026) consists of 5000 series of 100 standard normal values. Every series has its Phase-I statistics frozen and either no injection (control) or exactly one injected Western Electric violation of rule 1–4, upward or downward, 1000 series per rule. Values of rules 2–4 are kept below $3\sigma$ so that they do not also trigger rule 1. [`visibgraph.datasets.load_six_sigma_benchmark()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_six_sigma_benchmark.html#visibgraph.datasets.load_six_sigma_benchmark) regenerates the published file value for value.

The ground truth comes from the injector. A random series of 100 points, however, contains run-rule violations by chance (see the false-alarm study), so a deterministic rule engine assigns many control series to a rule class and many injected series to a rule they also happen to contain: the confusion matrix shows how ambiguous the whole-series task is.

```Python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import visibgraph as vg
from visibgraph.viz._style import BRAND_HEAT, VERM, ZONE_TINTS, despine

```

## Loading the benchmark

```Python
bench = [vg.datasets.load_six_sigma_benchmark](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_six_sigma_benchmark.html#visibgraph.datasets.load_six_sigma_benchmark)()
print(bench)
print(bench.to_frame().iloc[:3, [0, 1, 2, -8, -7, -6, -5]])
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(5, 1, figsize=(9, 8), sharex=True)
for ax, rule in zip(axes, range(5)):
    i = int([np.nonzero](https://numpy.org/doc/stable/reference/generated/numpy.nonzero.html#numpy.nonzero)(bench.rule == rule)[0][3])
    b = bench.baseline(i)
    for z, (lo, hi) in enumerate(zip([-4, -3, -2, -1, 0, 1, 2, 3], [-3, -2, -1, 0, 1, 2, 3, 4])):
        ax.axhspan(b.mu + lo * b.sigma, b.mu + hi * b.sigma, color=ZONE_TINTS[z], linewidth=0)
    ax.plot(bench.X[i], color="#1F2A36", lw=0.8)
    if rule:
        s, L = bench.start[i], bench.length[i]
        ax.plot(range(s, s + L), bench.X[i, s:s + L], "o", color=VERM, ms=4)
    ax.set_ylabel("control" if rule == 0 else f"rule {rule}\n{bench.direction[i]}", fontsize=8)
    ax.set_ylim(b.mu - 4 * b.sigma, b.mu + 4 * b.sigma)
    despine(ax)
axes[-1].set_xlabel("sample")
fig.suptitle("One series per class (injected points in vermilion)", x=0.01, ha="left", fontsize=10)
fig.tight_layout()

```

![One series per class (injected points in vermilion)](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_06_benchmark_001.png)

```
SixSigmaBenchmark(5000 series of length 100, classes {'0': 1000, '1down': 515, '1up': 485, '2down': 509, '2up': 491, '3down': 499, '3up': 501, '4down': 528, '4up': 472})
         V1        V2        V3  y_rule y_dir  inj_start  inj_len
0  0.496714 -0.138264  0.647689       0  none         -1        0
1 -1.415371 -0.420645 -0.342715       0  none         -1        0
2  0.357787  0.560785  1.083051       0  none         -1        0

```

## Parameter study: the rule engine on the benchmark

```Python
pred = [np.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html#numpy.array)([vg.classify_we(bench.X[i], bench.baseline(i))[0] for i in range(len(bench))])
C = [pd.crosstab](https://pandas.pydata.org/docs/reference/api/pandas.crosstab.html#pandas.crosstab)([pd.Series](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series)(bench.rule, name="injected"), [pd.Series](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series)(pred, name="rule engine"))
print(C)
print("agreement:", (pred == bench.rule).mean().round(3))
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(4.4, 3.8))
ax.imshow(C.to_numpy(), cmap=BRAND_HEAT)
for a in range(5):
    for b in range(C.shape[1]):
        ax.text(b, a, C.iat[a, b], ha="center", va="center", fontsize=8, color="white" if C.iat[a, b] > 500 else "black")
ax.set_xticks(range(C.shape[1]), C.columns)
ax.set_yticks(range(5), C.index)
ax.set_xlabel("class assigned by the WE rule engine")
ax.set_ylabel("injected class")
ax.set_title("Rule engine vs ground truth", fontsize=10, loc="left")
fig.tight_layout()

```

![Rule engine vs ground truth](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_06_benchmark_002.png)

```
rule engine    0    1    2    3     4
injected
0            373   99   66  183   279
1              0  438  107  168   287
2              0    0  384  302   314
3              0    0    0  535   465
4              0    0    0    0  1000
agreement: 0.546

```

**Total running time of the script:** (0 minutes 0.408 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
