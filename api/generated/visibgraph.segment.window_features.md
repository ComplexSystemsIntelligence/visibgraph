> Structural features and label occupancies of sliding-window visibility graphs. Window length m and shift. Visibility criterion (see visibgraph.visibility_graph()).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.window_features.html

# visibgraph.segment.window_features

visibgraph.segment.window_features(*y*, *t=None*, ***, *width*, *step=1*, *kind='hvg'*, *features='paper'*, *labels=None*, *n_labels=None*, *label_names=None*, *align='end'*, *graph=None*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/segment.html#window_features)

Structural features and label occupancies of sliding-window visibility graphs.

Parameters:

**y, t**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

Series and time stamps.

**width, step**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Window length $m$ and shift.

**kind**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Visibility criterion (see `visibgraph.visibility_graph()`).

**features**“paper”, “all” or [iterable](https://docs.python.org/3/glossary.html#term-iterable)`of``names`

Passed to `visibgraph.graph_features()`.

**labels**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Node labels (e.g. `visibgraph.spc_zones()`); their counts per window are appended as columns `count_<name>`.

**align**{“end”, “center”, “start”}

Time point that represents a window. `"end"` uses only past observations (causal monitoring).

Returns:

[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

One row per window: `start`, `stop`, `time` and the features.

Notes

The global graph is built once; the window graphs are its induced subgraphs (exact for every hereditary criterion), so the construction costs $O(N)$ for the HVG instead of $O(Nm)$.
