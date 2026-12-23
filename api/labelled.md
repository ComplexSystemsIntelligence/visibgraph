> Analysis of labelled visibility graphs. Once every node carries a symbol (an SPC zone, a quantile bin, an ordinal pattern), the graph can be summarized on the level of the alphabet:

Source: https://complexsystemsintelligence.github.io/visibgraph/api/labelled.html

# Labelled visibility graphs

Analysis of labelled visibility graphs.

Once every node carries a symbol (an SPC zone, a quantile bin, an ordinal pattern), the graph can be summarized on the level of the alphabet:

- [`state_transition_network()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.state_transition_network.html#visibgraph.labelled.state_transition_network) — the symbols as nodes and the transitions between consecutive observations as edges (the *state transition network* of Ferenczi, Kummer and Abonyi, 2026), weighted by frequency, probability or zone distance;

- [`label_aggregated_graph()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_aggregated_graph.html#visibgraph.labelled.label_aggregated_graph) — the visibility edges aggregated over the label pairs (the *zone-aggregated HVG* of the paper): counts, mean and range of the spans, and self-visibility of a zone;

- [`label_visibility_matrix()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_visibility_matrix.html#visibgraph.labelled.label_visibility_matrix) and [`label_enrichment()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_enrichment.html#visibgraph.labelled.label_enrichment) — the same counts as matrices, compared with their exact expectation under random relabelling. The enrichment separates what the graph adds from what the label frequencies alone imply, and is one answer to the circularity of labels and graph being functions of the same values.

Label-aware features, state transition networks, label-aggregated graphs, visibility matrices and enrichment.

## Functions

| [`label_features`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_features.html#visibgraph.labelled.label_features)(G[, labels, names, include, ...]) | Label-aware features of a labelled visibility graph. |
|---|---|
| [`state_transition_network`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.state_transition_network.html#visibgraph.labelled.state_transition_network)(labels[, names, ...]) | State transition network of a label sequence. |
| [`transition_matrix`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.transition_matrix.html#visibgraph.labelled.transition_matrix)(labels[, n_states, normalize]) | Counts (or row-normalized probabilities) of transitions between consecutive labels. |
| [`label_aggregated_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_aggregated_graph.html#visibgraph.labelled.label_aggregated_graph)(G[, labels, names, ...]) | Aggregate the visibility edges over label classes (zone-aggregated graph). |
| [`label_visibility_matrix`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_visibility_matrix.html#visibgraph.labelled.label_visibility_matrix)(G[, labels, names, ...]) | Matrix of visibility statistics between label classes. |
| [`label_enrichment`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_enrichment.html#visibgraph.labelled.label_enrichment)(G[, labels, names, ...]) | Over- and under-representation of visibility between label classes. |
