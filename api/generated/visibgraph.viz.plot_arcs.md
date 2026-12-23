> Arc diagram: nodes on the time axis, every edge an arc whose height grows with its span. Long-range visibility (hubs, barriers) dominates the picture while the dense short-range structure forms a low band.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_arcs.html

# visibgraph.viz.plot_arcs

visibgraph.viz.plot_arcs(*G*, *ax=None*, ***, *color_by='span'*, *show_series=True*, *max_edges=3000*, *linewidth=0.7*, *alpha=None*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/viz/arcs.html#plot_arcs)

Arc diagram: nodes on the time axis, every edge an arc whose height grows with its span.

Long-range visibility (hubs, barriers) dominates the picture while the dense short-range structure forms a low band. With `show_series` the series is drawn above the axis and the arcs below, so peaks and their reach can be matched. `color_by`: `"span"`, `"label"` (colour of the earlier end point’s class; self-visibility of a class is drawn solid, mixed pairs lighter), `"slope"` or None.

## Examples using `visibgraph.viz.plot_arcs`

!

[Arc diagrams and visibility matrices](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_02_arcs_and_matrices.html)

Arc diagrams and visibility matrices
