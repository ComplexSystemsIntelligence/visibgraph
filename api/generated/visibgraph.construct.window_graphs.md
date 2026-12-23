> Yield (start, stop, G_window) for sliding windows of the series. The global graph is built once (or passed as graph) and every window graph is its induced subgraph, which is exact for all hereditary kinds.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.window_graphs.html

# visibgraph.construct.window_graphs

visibgraph.construct.window_graphs(*y*, *t=None*, ***, *width*, *step=1*, *kind='hvg'*, *labels=None*, *label_names=None*, *graph=None*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/windows.html#window_graphs)

Yield `(start,stop,G_window)` for sliding windows of the series.

The global graph is built once (or passed as `graph`) and every window graph is its induced subgraph, which is exact for all hereditary kinds.
