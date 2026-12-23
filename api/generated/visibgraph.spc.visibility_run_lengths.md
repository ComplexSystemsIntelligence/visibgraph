> Run lengths of a control limit read off the edges of a visibility graph. Two consecutive exceedances of a level u — observations y_i≥ u, y_j≥ u with every observation between them below u — always see each other, horizontally and…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.visibility_run_lengths.html

# visibgraph.spc.visibility_run_lengths

visibgraph.spc.visibility_run_lengths(*G*, *level*, *side='up'*, *unit='index'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/spc.html#visibility_run_lengths)

Run lengths of a control limit read off the edges of a visibility graph.

Two consecutive exceedances of a level $u$ — observations $y_i\ge u$, $y_j\ge u$ with every observation between them below $u$ — always see each other, horizontally and therefore also naturally. The spans of these edges are the times between successive alarms of the limit $u$; their mean is the empirical average run length of the limit. For `side="down"` pass a bottom visibility graph (`visibgraph.bottom_visibility_graph()`).

Returns:

[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Spans of the edges between consecutive exceedances, in time order.
