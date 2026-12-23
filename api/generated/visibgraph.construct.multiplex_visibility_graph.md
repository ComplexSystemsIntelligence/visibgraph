> Multiplex visibility graph of a multivariate series. One column per component (variable). Visibility criterion of every layer (see visibility_graph()).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.multiplex_visibility_graph.html

# visibgraph.construct.multiplex_visibility_graph

visibgraph.construct.multiplex_visibility_graph(*Y*, *t=None*, ***, *kind='hvg'*, *names=None*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/multivariate.html#multiplex_visibility_graph)

Multiplex visibility graph of a multivariate series.

Parameters:

**Y**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of``shape` (`N`, `M`) `or`[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

One column per component (variable).

**kind**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Visibility criterion of every layer (see [`visibility_graph()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.visibility_graph.html#visibgraph.construct.visibility_graph)).

**names**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Layer names; the DataFrame columns by default.

References

Lacasa, L., Nicosia, V., Latora, V. (2015). Network structure of multivariate time series. Sci. Rep. 5, 15508.

Examples

```
>>> import numpy as np, visibgraph as vg
>>> Y = np.random.default_rng(0).normal(size=(200, 3))
>>> M = vg.multiplex_visibility_graph(Y, kind="hvg")
>>> 1/3 <= M.edge_overlap() <= 1
True

```
