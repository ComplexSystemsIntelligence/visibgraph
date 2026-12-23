> Visibility graphs of a pandas.Series (series.vg). Degrees as a Series with the original index. visibgraph.graph_features() of the whole Series. visibgraph.visibility_graph() of the Series (index used as time axis).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.accessor.VisibilityAccessor.html

# visibgraph.accessor.VisibilityAccessor

classvisibgraph.accessor.VisibilityAccessor(*series*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/accessor.html#VisibilityAccessor)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Visibility graphs of a [`pandas.Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series) (`series.vg`).

degree(*kind='nvg'*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/accessor.html#VisibilityAccessor.degree)

Degrees as a Series with the original index.

features(*kind='hvg'*, *features='paper'*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/accessor.html#VisibilityAccessor.features)

`visibgraph.graph_features()` of the whole Series.

graph(*kind='nvg'*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/accessor.html#VisibilityAccessor.graph)

`visibgraph.visibility_graph()` of the Series (index used as time axis).

hvg(***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/accessor.html#VisibilityAccessor.hvg)

Horizontal visibility graph.

nvg(***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/accessor.html#VisibilityAccessor.nvg)

Natural visibility graph.

window_features(*width*, *step=1*, *kind='hvg'*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/accessor.html#VisibilityAccessor.window_features)

`visibgraph.window_features()`, indexed by the index label of each window’s last point.

zones(*baseline=None*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/accessor.html#VisibilityAccessor.zones)

SPC zones as a categorical Series.
