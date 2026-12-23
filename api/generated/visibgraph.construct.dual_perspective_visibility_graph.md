> Union of the top and bottom visibility graphs. The edge attribute perspective (in G.params["edge_attributes"]) is 1 for top-only, -1 for bottom-only and 0 for edges seen from both sides (only adjacent observations can be seen…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.dual_perspective_visibility_graph.html

# visibgraph.construct.dual_perspective_visibility_graph

visibgraph.construct.dual_perspective_visibility_graph(*y*, *t=None*, ***, *kind='nvg'*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/variants.html#dual_perspective_visibility_graph)

Union of the top and bottom visibility graphs.

The edge attribute `perspective` (in `G.params["edge_attributes"]`) is 1 for top-only, -1 for bottom-only and 0 for edges seen from both sides (only adjacent observations can be seen from both sides).

References

Zheng, M., Domanskyi, S., Piermarocchi, C., Mias, G. I. (2021). Visibility graph based temporal community detection with applications in biological time series. Sci. Rep. 11, 5623.
