> Global structural features of a visibility graph. "paper" = PAPER_FEATURES; "all" adds EXTENDED_FEATURES.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.graph_features.html

# visibgraph.measures.graph_features

visibgraph.measures.graph_features(*G*, *features='paper'*, ***, *community='greedy'*, *random_state=0*, *prefix=''*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/measures.html#graph_features)

Global structural features of a visibility graph.

Parameters:

**G**`VisibilityGraph`

**features**“paper”, “all” or [iterable](https://docs.python.org/3/glossary.html#term-iterable)`of``names`

`"paper"` = [`PAPER_FEATURES`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.PAPER_FEATURES.html#visibgraph.measures.PAPER_FEATURES); `"all"` adds [`EXTENDED_FEATURES`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.EXTENDED_FEATURES.html#visibgraph.measures.EXTENDED_FEATURES).

**community**{“greedy”, “louvain”}

Modularity maximization for `n_communities` and `modularity`: greedy agglomeration (deterministic) or Louvain (seeded by `random_state`).

**prefix**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Prefix of the keys (useful when several graphs are combined).

Returns:

[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

Feature name → value (NaN where undefined, e.g. assortativity of a regular graph).

Examples

```
>>> import visibgraph as vg
>>> f = vg.graph_features(vg.hvg([1, 3, 2, 5, 1, 4, 2, 3]))
>>> sorted(f)[:3], round(f["average_degree"], 3)
(['assortativity', 'average_clustering', 'average_degree'], 2.5)

```
