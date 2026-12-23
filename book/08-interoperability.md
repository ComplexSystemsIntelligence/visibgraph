# 8 Interoperability

> A toolbox is useful only if its results flow into the rest of an analysis. This chapter describes how visibgraph connects to the Python ecosystem: the data model, pandas input and the series.vg accessor, conversion to and from…

Source: https://complexsystemsintelligence.github.io/visibgraph/book/08-interoperability.html

## Chapter 8
Interoperability

A toolbox is useful only if its results flow into the rest of an analysis. This chapter describes how visibgraph connects to the Python ecosystem: the data model, pandas input and the series.vg accessor, conversion to and from NetworkX, igraph and ts2vg, graph files for Gephi, Cytoscape and yEd, scikit-learn transformers and classifiers, and change-point libraries.

### 8.1 Data model

A VisibilityGraph is deliberately thin: two float arrays (values and time stamps), an integer edge array, optional integer labels with names, and a dictionary of parameters. Everything else is derived. The arrays are NumPy arrays [[29]], sparse matrices are SciPy CSR matrices [[70]], and tables are pandas DataFrames [[24]]. Exported graphs carry only plain Python scalars as attributes, so that no information is lost in any file format.

### 8.2 pandas

Every builder accepts a pandas.Series. A numeric index becomes the time axis; a DatetimeIndex is converted to seconds since the first observation, so that spans and natural visibility use physical time. Importing visibgraph registers the accessor series.vg with the methods graph, nvg, hvg, degree (a Series with the original index), features, zones (a categorical Series of SPC zones) and window_features (indexed by the timestamp of the last observation of each window); the listing of section [2.6](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#using-it-in-visibgraph) shows them. Node and edge tables are available as G.node_frame() and G.edge_frame().

### 8.3 Graph libraries and files

G.to_networkx() returns a NetworkX graph [[22]] — directed for directed visibility graphs — whose nodes carry time, value, degree and label and whose edges carry the requested weights; io.from_networkx reverses the conversion. io.to_igraph and io.from_igraph do the same for igraph [[23]], whose community detection and layout algorithms are fast on large graphs, and io.from_ts2vg converts the graphs of the ts2vg package [[30]]. io.write_graph and io.read_graph handle GraphML, GEXF (Gephi), GML, Pajek, node-link JSON and CSV edge lists with a node table; round trips preserve the series, the edges and the labels.

```
y = vg.datasets.logistic_map(200, random_state=0)
G = vg.hvg(y, labels=vg.spc_zones(y), label_names=vg.SPC_ZONES.names)
nodes, edges = vg.io.to_frames(G)
print(nodes.head(3), edges.head(3), sep="\n")
H = G.to_networkx(weights=("span", "angle"))
tmp = pathlib.Path(tempfile.mkdtemp())
for ext in ("graphml", "gexf", "json", "csv"):
    path = vg.io.write_graph(G, tmp / f"logistic.{ext}")
    back = vg.io.read_graph(path)
    print(ext, "round trip identical:", np.array_equal(back.edges, G.edges) and np.allclose(back.y, G.y))

```

### 8.4 scikit-learn

visibgraph.ml.VisibilityFeatures is a scikit-learn transformer [[25]]: it maps every row of an array — a series or a window — to a vector of visibility features. Its parameters select the visibility criterion, the structural features ("paper", "all" or a list), SPC labels with a baseline estimated per series or fixed, the label-aware blocks (counts, zone visibility, transitions) and the motif profile; get_feature_names_out returns the column names. Because it follows the estimator conventions, it can be placed in pipelines, tuned by grid search and evaluated by cross-validation without leakage. WERuleClassifier wraps the Western Electric rule engine as a classifier, the natural baseline for learned detectors (section [5.7](https://complexsystemsintelligence.github.io/visibgraph/book/05-labelled-visibility-graphs-and-statistical.html#the-classification-study-revisited)). An example of a pipeline is given in section [9.3](https://complexsystemsintelligence.github.io/visibgraph/book/09-applications.html#visibility-features-in-a-pipeline).

### 8.5 Change-point libraries

The feature tables of window_features are ordinary numeric arrays, so any change-point library can segment them. visibgraph contains PELT and binary segmentation with the squared-error cost, enough for the analyses of this book; the ruptures package [[58], [60]] adds further costs and search methods and accepts the same tables (ruptures.Pelt(model="l2").fit(table).predict(pen=...)).

In a nutshell: Interoperability

- pandas: Series input with time from the index; series.vgaccessor; node and edge tables.
- Graphs: NetworkX, igraph and ts2vg in both directions; GraphML, GEXF, GML, Pajek, JSON, CSV.
- Learning: VisibilityFeatures transformer and WERuleClassifier in scikit-learn pipelines.
- Change points: built-in PELT and binary segmentation; tables ready for ruptures.
