> Heatmap of visibility between label classes. statistic="enrichment" shows log_2 of observed over expected edges under random relabelling (vermilion = less, blue = more visibility than the label frequencies imply);

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_label_matrix.html

# visibgraph.viz.plot_label_matrix

visibgraph.viz.plot_label_matrix(*G*, *ax=None*, ***, *statistic='enrichment'*, *annotate=True*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/viz/arcs.html#plot_label_matrix)

Heatmap of visibility between label classes.

`statistic="enrichment"` shows $\log_2$ of observed over expected edges under random relabelling (vermilion = less, blue = more visibility than the label frequencies imply); `"count"`, `"density"` or `"mean_span"` show `visibgraph.label_visibility_matrix()`.
