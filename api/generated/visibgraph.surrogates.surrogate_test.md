> Rank test of a statistic against surrogate data. Function of a series returning a number, e.g. lambda s: vg.exponential_fit(vg.hvg(s))["lambda"]. Number of surrogates; with 99 the smallest attainable two-sided p-value is 0.02.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.surrogate_test.html

# visibgraph.surrogates.surrogate_test

visibgraph.surrogates.surrogate_test(*y*, *statistic*, ***, *method='shuffle'*, *n_surrogates=99*, *alternative='two-sided'*, *random_state=None*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/surrogates.html#surrogate_test)

Rank test of a statistic against surrogate data.

Parameters:

**y**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

The series.

**statistic**[`callable()`](https://docs.python.org/3/builtins/functions.html#callable)

Function of a series returning a number, e.g. `lambdas:vg.exponential_fit(vg.hvg(s))["lambda"]`.

**method**{“shuffle”, “phase”, “iaaft”, “block”}

**n_surrogates**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Number of surrogates; with 99 the smallest attainable two-sided p-value is 0.02.

**alternative**{“two-sided”, “greater”, “less”}

Returns:

[`SurrogateTest`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.SurrogateTest.html#visibgraph.surrogates.SurrogateTest)

Observed statistic, surrogate values, p-value $(1+\#\{\text{as extreme}\})/(1+n)$ and the $z$-score.

Examples

```
>>> import numpy as np, visibgraph as vg
>>> y = vg.datasets.ar1(500, phi=0.8, random_state=0)
>>> res = vg.surrogate_test(y, lambda s: vg.exponential_fit(vg.hvg(s))["lambda"], n_surrogates=39, random_state=1)
>>> res.p_value < 0.05
True

```
