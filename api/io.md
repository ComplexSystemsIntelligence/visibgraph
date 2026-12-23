> Import and export: NetworkX, igraph, ts2vg, pandas tables and graph files. Every VisibilityGraph converts to a NetworkX graph whose node and edge attributes are plain scalars, so it can be written to GraphML (yEd, Cytoscape)…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/io.html

# Import and export

Import and export: NetworkX, igraph, ts2vg, pandas tables and graph files.

Every `VisibilityGraph` converts to a NetworkX graph whose node and edge attributes are plain scalars, so it can be written to GraphML (yEd, Cytoscape), GEXF (Gephi), GML, Pajek or node-link JSON without loss; the reverse conversions rebuild a `VisibilityGraph` from these files, from igraph graphs and from the graphs of the `ts2vg` package.

NetworkX, igraph, ts2vg; GraphML, GEXF, GML, Pajek, JSON, CSV.

## Functions

| [`to_networkx`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.to_networkx.html#visibgraph.io.to_networkx)(G[, weights]) | NetworkX graph of a visibility graph (see `VisibilityGraph.to_networkx()`). |
|---|---|
| [`from_networkx`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.from_networkx.html#visibgraph.io.from_networkx)(H[, value, time, label, kind]) | Rebuild a `VisibilityGraph` from a NetworkX graph written by [`to_networkx()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.to_networkx.html#visibgraph.io.to_networkx). |
| [`to_igraph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.to_igraph.html#visibgraph.io.to_igraph)(G[, weights]) | igraph `Graph` with vertex attributes `time`, `value` (and `label`) and edge weights. |
| [`from_igraph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.from_igraph.html#visibgraph.io.from_igraph)(g[, kind]) | Rebuild a `VisibilityGraph` from an igraph graph made by [`to_igraph()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.to_igraph.html#visibgraph.io.to_igraph). |
| [`from_ts2vg`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.from_ts2vg.html#visibgraph.io.from_ts2vg)(g[, y, t, kind]) | Convert a graph built with the `ts2vg` package (`NaturalVG`, `HorizontalVG`). |
| [`to_frames`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.to_frames.html#visibgraph.io.to_frames)(G[, weights]) | Node and edge tables (see `VisibilityGraph.node_frame()`, `VisibilityGraph.edge_frame()`). |
| [`write_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.write_graph.html#visibgraph.io.write_graph)(G, path[, weights, fmt]) | Write a graph; the format follows the extension (or `fmt`). |
| [`read_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.read_graph.html#visibgraph.io.read_graph)(path[, fmt]) | Read a graph written by [`write_graph()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.io.write_graph.html#visibgraph.io.write_graph). |
