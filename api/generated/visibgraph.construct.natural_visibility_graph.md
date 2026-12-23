> Natural visibility graph (NVG) of a series. Strictly increasing time stamps (irregular sampling is allowed); the index positions by default, or the numeric/datetime index of a Series.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.natural_visibility_graph.html

# visibgraph.construct.natural_visibility_graph

visibgraph.construct.natural_visibility_graph(*y*, *t=None*, ***, *method='auto'*, *max_span=None*, *directed=False*, *labels=None*, *label_names=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/natural.html#natural_visibility_graph)

Natural visibility graph (NVG) of a series.

Parameters:

**y**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or [`pandas.Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series)

The series $y_1,\dots,y_N$.

**t**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like), `optional`

Strictly increasing time stamps (irregular sampling is allowed); the index positions by default, or the numeric/datetime index of a Series.

**method**{“auto”, “dc”, “scan”, “naive”}

Algorithm; `"auto"` uses divide and conquer.

**max_span**[`float`](https://docs.python.org/3/builtins/functions.html#float), `optional`

Keep only edges with $t_j-t_i\le$`max_span` (limited horizon). The visibility criterion itself is unchanged.

**directed**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Return the directed graph (edges point forward in time).

**labels, label_names**`optional`

Node labels to attach (see `VisibilityGraph.set_labels()`).

Returns:

`VisibilityGraph`

References

Lacasa, L., Luque, B., Ballesteros, F., Luque, J., Nuño, J. C. (2008). From time series to complex networks: The visibility graph. PNAS 105, 4972–4975. Lan, X., Mo, H., Chen, S., Liu, Q., Deng, Y. (2015). Fast transformation from time series to visibility graphs. Chaos 25, 083105.

Examples

```
>>> import visibgraph as vg
>>> G = vg.nvg([1, 3, 2, 4])
>>> G.edges.tolist()
[[0, 1], [1, 2], [1, 3], [2, 3]]

```
