> Horizontal visibility graph (HVG) of a series. Time stamps; they do not change the edges of an HVG, but they are kept for spans, plots and export. Keep only edges with t_j-t_i≤ max_span.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.horizontal_visibility_graph.html

# visibgraph.construct.horizontal_visibility_graph

visibgraph.construct.horizontal_visibility_graph(*y*, *t=None*, ***, *max_span=None*, *directed=False*, *labels=None*, *label_names=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/horizontal.html#horizontal_visibility_graph)

Horizontal visibility graph (HVG) of a series.

Parameters:

**y**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or [`pandas.Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series)

The series.

**t**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like), `optional`

Time stamps; they do not change the edges of an HVG, but they are kept for spans, plots and export.

**max_span**[`float`](https://docs.python.org/3/builtins/functions.html#float), `optional`

Keep only edges with $t_j-t_i\le$`max_span`.

**directed**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Return the directed HVG (DHVG): edges point forward in time; the in- and out-degree distributions of the DHVG measure time irreversibility.

**labels, label_names**`optional`

Node labels to attach, e.g. SPC zones (`visibgraph.spc_zones()`).

Notes

Ties are resolved by the strict criterion: an intermediate observation equal to the lower end point blocks the view. For a series of independent, identically distributed continuous values the degree distribution is $P(k)=\tfrac13(\tfrac23)^{k-2}$, $k\ge2$, whatever the distribution, and the mean degree tends to 4.

References

Luque, B., Lacasa, L., Ballesteros, F., Luque, J. (2009). Horizontal visibility graphs: Exact results for random time series. Phys. Rev. E 80, 046103.

Examples

```
>>> import visibgraph as vg
>>> vg.hvg([2, 1, 1, 3]).edges.tolist()
[[0, 1], [0, 3], [1, 2], [2, 3]]

```
