> Builders of visibility graphs and of related series-to-network mappings. Natural, horizontal, directed, weighted, limited penetrable, parametric, difference, bottom and dual-perspective, sliding-window, online, multiplex and…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/construct.html

# Construction

Builders of visibility graphs and of related series-to-network mappings.

Natural, horizontal, directed, weighted, limited penetrable, parametric, difference, bottom and dual-perspective, sliding-window, online, multiplex and image visibility graphs.

## Classes

| [`FieldVisibilityGraph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.FieldVisibilityGraph.html#visibgraph.construct.FieldVisibilityGraph)(field, edges, ...) | Visibility graph of a 2-D field; nodes are pixels in row-major order. |
|---|---|
| [`MultiplexVisibilityGraph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.MultiplexVisibilityGraph.html#visibgraph.construct.MultiplexVisibilityGraph)(layers[, names]) | Layers of visibility graphs on a common time axis. |
| [`OnlineHVG`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.OnlineHVG.html#visibgraph.construct.OnlineHVG)([max_history]) | Horizontal visibility graph grown one observation at a time. |

## Functions

| [`bottom_visibility_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.bottom_visibility_graph.html#visibgraph.construct.bottom_visibility_graph)(y[, t, kind]) | Visibility graph seen from below: the graph of $-y$drawn on $y$. |
|---|---|
| [`difference_visibility_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.difference_visibility_graph.html#visibgraph.construct.difference_visibility_graph)(y[, t]) | Difference visibility graph: edges of the NVG that are not in the HVG. |
| [`dual_perspective_visibility_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.dual_perspective_visibility_graph.html#visibgraph.construct.dual_perspective_visibility_graph)(y[, t, kind]) | Union of the top and bottom visibility graphs. |
| [`horizontal_visibility_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.horizontal_visibility_graph.html#visibgraph.construct.horizontal_visibility_graph)(y[, t, ...]) | Horizontal visibility graph (HVG) of a series. |
| [`hvg`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.hvg.html#visibgraph.construct.hvg)(y[, t, max_span, directed, labels, ...]) | Horizontal visibility graph (HVG) of a series. |
| [`hvg_edges`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.hvg_edges.html#visibgraph.construct.hvg_edges)(y[, max_span]) | Edges of the HVG of `y` (`(E,2)` array, $i<j$) by the stack algorithm. |
| [`image_visibility_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.image_visibility_graph.html#visibgraph.construct.image_visibility_graph)(Z, *[, kind, directions]) | Visibility graph of a two-dimensional field or gray-scale image. |
| [`limited_penetrable_hvg`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.limited_penetrable_hvg.html#visibgraph.construct.limited_penetrable_hvg)(y[, t, rho, ...]) | Limited penetrable horizontal visibility graph (LPHVG). |
| [`limited_penetrable_visibility_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.limited_penetrable_visibility_graph.html#visibgraph.construct.limited_penetrable_visibility_graph)(y[, t, ...]) | Limited penetrable (natural) visibility graph (LPVG). |
| [`lphvg`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.lphvg.html#visibgraph.construct.lphvg)(y[, t, rho, max_span, directed, ...]) | Limited penetrable horizontal visibility graph (LPHVG). |
| [`lpvg`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.lpvg.html#visibgraph.construct.lpvg)(y[, t, rho, max_span, directed, ...]) | Limited penetrable (natural) visibility graph (LPVG). |
| [`multiplex_visibility_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.multiplex_visibility_graph.html#visibgraph.construct.multiplex_visibility_graph)(Y[, t, kind, names]) | Multiplex visibility graph of a multivariate series. |
| [`natural_visibility_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.natural_visibility_graph.html#visibgraph.construct.natural_visibility_graph)(y[, t, method, ...]) | Natural visibility graph (NVG) of a series. |
| [`nvg`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.nvg.html#visibgraph.construct.nvg)(y[, t, method, max_span, directed, ...]) | Natural visibility graph (NVG) of a series. |
| [`parametric_visibility_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.parametric_visibility_graph.html#visibgraph.construct.parametric_visibility_graph)(y[, t, alpha, ...]) | Parametric natural visibility graph PNVG($\alpha$). |
| [`pnvg`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.pnvg.html#visibgraph.construct.pnvg)(y[, t, alpha, directed]) | Parametric natural visibility graph PNVG($\alpha$). |
| [`sliding_windows`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.sliding_windows.html#visibgraph.construct.sliding_windows)(n, width[, step, drop_last]) | Start and stop indices of windows of `width` observations, moved by `step`. |
| [`visibility_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.visibility_graph.html#visibgraph.construct.visibility_graph)(y[, t, kind]) | Build a visibility graph of any kind by name. |
| [`window_graphs`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.window_graphs.html#visibgraph.construct.window_graphs)(y[, t, step, kind, labels, ...]) | Yield `(start,stop,G_window)` for sliding windows of the series. |

## Constants

| [`KINDS`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.KINDS.html#visibgraph.construct.KINDS) |  |
|---|---|
