> Visibility matrix: a dot at (t_i,t_j) and (t_j,t_i) for every edge. The picture is the visibility analogue of a recurrence plot: blocks along the diagonal are stretches whose observations see each other, long horizontal and…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_adjacency.html

# visibgraph.viz.plot_adjacency

visibgraph.viz.plot_adjacency(*G*, *ax=None*, ***, *segments=None*, *color_by='span'*, *markersize=None*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/viz/arcs.html#plot_adjacency)

Visibility matrix: a dot at $(t_i,t_j)$ and $(t_j,t_i)$ for every edge.

The picture is the visibility analogue of a recurrence plot: blocks along the diagonal are stretches whose observations see each other, long horizontal and vertical lines are hubs, white crosses are barriers. `segments` (change points) are drawn as squares along the diagonal.

## Examples using `visibgraph.viz.plot_adjacency`

!

[Optimal contiguous modularity segmentation](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_03_modularity_dp.html)

Optimal contiguous modularity segmentation

!

[The Nile: a classic change point](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_06_nile.html)

The Nile: a classic change point

!

[Arc diagrams and visibility matrices](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_02_arcs_and_matrices.html)

Arc diagrams and visibility matrices
