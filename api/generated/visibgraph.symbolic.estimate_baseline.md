> Estimate the Phase-I baseline (μ,σ) of an individuals chart. In-control reference data. "std" — sample standard deviation (used by Ferenczi et al., 2026);

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.estimate_baseline.html

# visibgraph.symbolic.estimate_baseline

visibgraph.symbolic.estimate_baseline(*y*, *method='std'*, *ddof=1*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/symbolic.html#estimate_baseline)

Estimate the Phase-I baseline $(\mu,\sigma)$ of an individuals chart.

Parameters:

**y**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

In-control reference data.

**method**{“std”, “mr”, “robust”}

`"std"` — sample standard deviation (used by Ferenczi et al., 2026); `"mr"` — average moving range divided by $d_2=1.128$, the textbook estimator of the individuals chart, insensitive to slow drifts; `"robust"` — median and normalized median absolute deviation.

**ddof**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Degrees of freedom of the sample standard deviation.

Examples

```
>>> b = estimate_baseline([0.0, 1.0, 2.0, 1.0, 0.0])
>>> round(b.mu, 3), round(b.sigma, 3)
(0.8, 0.837)

```
