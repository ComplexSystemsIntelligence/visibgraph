> The VisibilityGraph container shared by every builder of the package. A visibility graph of a series (t_1,y_1),…,(t_N,y_N) has one node per observation and an edge (i,j), i<j, whenever the two observations “see” each other under…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/core.html

# Visibility graphs

The [`VisibilityGraph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.core.VisibilityGraph.html#visibgraph.core.VisibilityGraph) container shared by every builder of the package.

A visibility graph of a series $(t_1,y_1),\dots,(t_N,y_N)$ has one node per observation and an edge $(i,j)$, $i<j$, whenever the two observations “see” each other under a visibility criterion. Every builder of [`visibgraph.construct`](https://complexsystemsintelligence.github.io/visibgraph/api/construct.html#module-visibgraph.construct) returns the graph in the same compact form: the series, the time stamps, and an `(E,2)` integer array of edges with $i<j$, sorted lexicographically. Everything else (degrees, spans, weights, adjacency matrices, NetworkX graphs, tables) is derived from these arrays on demand.

The VisibilityGraph container: degrees, spans, edge weights, windows, set operations, tables.

## Classes

| [`VisibilityGraph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.core.VisibilityGraph.html#visibgraph.core.VisibilityGraph)(y, edges[, t, kind, ...]) | Visibility graph of a (univariate) series. |
|---|---|

## Functions

| [`as_series`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.core.as_series.html#visibgraph.core.as_series)(y[, t]) | Convert the input of a builder to float arrays `(y,t)`and an optional index. |
|---|---|

## Constants

| [`EDGE_WEIGHTS`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.core.EDGE_WEIGHTS.html#visibgraph.core.EDGE_WEIGHTS) | names of the edge weights that can be derived from the geometry of an edge |
|---|---|
