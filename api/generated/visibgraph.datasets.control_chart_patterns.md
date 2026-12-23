> Six classic control chart patterns: normal, cyclic, increasing and decreasing trend, upward and downward shift. The six classes are those of the synthetic control chart data set of the UCI Machine Learning Repository;

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.control_chart_patterns.html

# visibgraph.datasets.control_chart_patterns

visibgraph.datasets.control_chart_patterns(*n_per_class=100*, *length=60*, ***, *mean=30.0*, *sd=2.0*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/datasets/generators.html#control_chart_patterns)

Six classic control chart patterns: normal, cyclic, increasing and decreasing trend, upward and downward shift.

The six classes are those of the synthetic control chart data set of the UCI Machine Learning Repository; the parameters are ours, stated in units of $\sigma$: Gaussian noise around `mean`; plus a sine of random amplitude ($[1.5,2.5]\,\sigma$) and period (10–15 samples); plus a linear trend of slope $\pm[0.1,0.25]\,\sigma$ per sample; plus a step of $\pm[1.5,3]\,\sigma$ at a random time in the middle third.

Returns:

**X**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (6 * `n_per_class`, `length`)

**y**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

`"normal"`, `"cyclic"`, `"up-trend"`, `"down-trend"`, `"up-shift"`, `"down-shift"`.

## Examples using `visibgraph.datasets.control_chart_patterns`

!

[Comparing series through their graphs](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/03_measures/plot_06_series_distance.html)

Comparing series through their graphs

!

[Visibility features in a scikit-learn pipeline](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/07_applications/plot_03_sklearn_pipeline.html)

Visibility features in a scikit-learn pipeline
