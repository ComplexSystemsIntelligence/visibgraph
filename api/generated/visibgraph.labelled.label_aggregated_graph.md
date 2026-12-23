> Aggregate the visibility edges over label classes (zone-aggregated graph). One node per label class with occupancy; one edge per pair of classes that see each other, with count, mean_span, min_span, max_span and weight (= count).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_aggregated_graph.html

# visibgraph.labelled.label_aggregated_graph

visibgraph.labelled.label_aggregated_graph(*G*, *labels=None*, *names=None*, ***, *unit='index'*, *include_empty=False*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/labelled.html#label_aggregated_graph)

Aggregate the visibility edges over label classes (zone-aggregated graph).

Returns:

[`networkx.Graph`](https://networkx.org/documentation/stable/reference/classes/graph.html#networkx.Graph)

One node per label class with `occupancy`; one edge per pair of classes that see each other, with `count`, `mean_span`, `min_span`, `max_span` and `weight` (= count). Self-loops record the self-visibility of a class, e.g. two A+ points that see each other over two steps — the signature of the WE rule 2 in the paper.
