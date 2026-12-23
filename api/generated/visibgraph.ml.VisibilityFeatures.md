> Visibility-graph features of a collection of series (scikit-learn transformer). Structural measures (see visibgraph.graph_features()). Append label counts: "spc" uses the eight SPC zones;

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.VisibilityFeatures.html

# visibgraph.ml.VisibilityFeatures

classvisibgraph.ml.VisibilityFeatures(*kind='hvg'*, *features='paper'*, *labels=None*, *baseline='series'*, *label_features=('counts',)*, *motifs=False*, *graph_kw=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/ml.html#VisibilityFeatures)

Bases: [`TransformerMixin`](https://scikit-learn.org/stable/modules/generated/sklearn.base.TransformerMixin.html#sklearn.base.TransformerMixin), [`BaseEstimator`](https://scikit-learn.org/stable/modules/generated/sklearn.base.BaseEstimator.html#sklearn.base.BaseEstimator)

Visibility-graph features of a collection of series (scikit-learn transformer).

Parameters:

**kind**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Visibility criterion.

**features**“paper”, “all” or [iterable](https://docs.python.org/3/glossary.html#term-iterable)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Structural measures (see `visibgraph.graph_features()`).

**labels**[`None`](https://docs.python.org/3/builtins/constants.html#None), “spc” or [`callable()`](https://docs.python.org/3/builtins/functions.html#callable)

Append label counts: `"spc"` uses the eight SPC zones; a callable maps a series (and a baseline) to integer labels.

**baseline**“series”, “mr”, (`mu`, `sigma`) `or`[`None`](https://docs.python.org/3/builtins/constants.html#None)

Baseline of the SPC zones: estimated from each series (sample standard deviation or moving range) or fixed.

**label_features**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

With labels: which label-aware blocks to append, any of `"counts"` (class occupancies), `"visibility"` (edges between classes, the zone-aggregated graph) and `"transitions"` (state transition counts); see [`visibgraph.labelled.label_features()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_features.html#visibgraph.labelled.label_features).

**motifs**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Append the size-4 motif profile.

**graph_kw**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), `optional`

Extra arguments of the graph builder (`rho`, `alpha`, …).

Examples

```
>>> import numpy as np
>>> from visibgraph.ml import VisibilityFeatures
>>> X = np.random.default_rng(0).normal(size=(5, 60))
>>> F = VisibilityFeatures(labels="spc").fit_transform(X)
>>> F.shape
(5, 16)
>>> VisibilityFeatures(features=None, labels="spc", label_features=("counts", "visibility")).fit_transform(X).shape
(5, 44)

```

## Examples using `visibgraph.ml.VisibilityFeatures`

!

[Visibility features in a scikit-learn pipeline](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/07_applications/plot_03_sklearn_pipeline.html)

Visibility features in a scikit-learn pipeline
