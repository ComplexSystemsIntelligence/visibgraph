> Static visualizations of visibility graphs (matplotlib). Every function returns the matplotlib Axes it drew on (multi-panel views return the Figure) and accepts an ax argument where it draws a single panel; none calls plt.show().

Source: https://complexsystemsintelligence.github.io/visibgraph/api/viz.html

# Static visualizations

Static visualizations of visibility graphs (matplotlib).

Every function returns the matplotlib `Axes` it drew on (multi-panel views return the `Figure`) and accepts an `ax` argument where it draws a single panel; none calls `plt.show()`.

| family | functions |
|---|---|
| time axis | [`plot_visibility()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_visibility.html#visibgraph.viz.plot_visibility) (lines of sight), [`plot_horizon()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_horizon.html#visibgraph.viz.plot_horizon) (horizon chart), [`plot_barriers()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_barriers.html#visibgraph.viz.plot_barriers) (barrier profile), [`plot_control_chart()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_control_chart.html#visibgraph.viz.plot_control_chart) (SPC zones) |
| arcs and matrices | [`plot_arcs()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_arcs.html#visibgraph.viz.plot_arcs), [`plot_adjacency()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_adjacency.html#visibgraph.viz.plot_adjacency) (visibility matrix), [`plot_label_matrix()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_label_matrix.html#visibgraph.viz.plot_label_matrix) |
| networks | [`plot_graph()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_graph.html#visibgraph.viz.plot_graph), [`plot_zone_ladder()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_zone_ladder.html#visibgraph.viz.plot_zone_ladder), [`plot_network()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_network.html#visibgraph.viz.plot_network) |
| distributions | [`plot_degree_distribution()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_degree_distribution.html#visibgraph.viz.plot_degree_distribution), [`plot_motif_profile()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_motif_profile.html#visibgraph.viz.plot_motif_profile) |
| windows and segments | [`plot_feature_timeline()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_feature_timeline.html#visibgraph.viz.plot_feature_timeline), [`plot_divergence()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_divergence.html#visibgraph.viz.plot_divergence), [`plot_segmentation()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_segmentation.html#visibgraph.viz.plot_segmentation), [`plot_modularity_profile()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_modularity_profile.html#visibgraph.viz.plot_modularity_profile), [`plot_scalogram()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_scalogram.html#visibgraph.viz.plot_scalogram) |
| multivariate and images | [`plot_multiplex()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_multiplex.html#visibgraph.viz.plot_multiplex), [`plot_degree_image()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_degree_image.html#visibgraph.viz.plot_degree_image) |
| overview | [`plot_dashboard()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_dashboard.html#visibgraph.viz.plot_dashboard) |

Matplotlib views of series, graphs, labels, distributions, segmentations and scales.

## Functions

| [`plot_adjacency`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_adjacency.html#visibgraph.viz.plot_adjacency)(G[, ax, segments, color_by, ...]) | Visibility matrix: a dot at $(t_i,t_j)$and $(t_j,t_i)$for every edge. |
|---|---|
| [`plot_arcs`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_arcs.html#visibgraph.viz.plot_arcs)(G[, ax, color_by, show_series, ...]) | Arc diagram: nodes on the time axis, every edge an arc whose height grows with its span. |
| [`plot_barriers`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_barriers.html#visibgraph.viz.plot_barriers)(G, *[, bottom, normalized, ...]) | Series and its visibility barrier profile (lines of sight crossing every gap). |
| [`plot_control_chart`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_control_chart.html#visibgraph.viz.plot_control_chart)(y[, baseline, t, graph, ...]) | Shewhart individuals chart with SPC zones, zone-coloured points and rule violations. |
| [`plot_dashboard`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_dashboard.html#visibgraph.viz.plot_dashboard)(y[, t, kind, figsize, title]) | Six-panel summary: sight lines, arcs, visibility matrix, degree distribution, motifs, horizons. |
| [`plot_degree_distribution`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_degree_distribution.html#visibgraph.viz.plot_degree_distribution)(graphs[, ax, ...]) | Degree distributions on a semi-logarithmic scale, with the i.i.d. |
| [`plot_degree_image`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_degree_image.html#visibgraph.viz.plot_degree_image)(F, *[, figsize, ...]) | A field and its degree image side by side. |
| [`plot_divergence`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_divergence.html#visibgraph.viz.plot_divergence)(profile[, ax, boundaries, ...]) | Divergence profile with detected (vermilion) and true (dashed) change points. |
| [`plot_feature_timeline`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_feature_timeline.html#visibgraph.viz.plot_feature_timeline)(df[, columns, ax, ...]) | Heatmap of standardized window features over time (rows = features). |
| [`plot_graph`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_graph.html#visibgraph.viz.plot_graph)(G[, ax, layout, color_by, ...]) | Draw the visibility graph as a network. |
| [`plot_horizon`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_horizon.html#visibgraph.viz.plot_horizon)(G[, ax, cmap, title, linewidth]) | Visibility horizon chart: how far every observation sees. |
| [`plot_label_matrix`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_label_matrix.html#visibgraph.viz.plot_label_matrix)(G[, ax, statistic, ...]) | Heatmap of visibility between label classes. |
| [`plot_modularity_profile`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_modularity_profile.html#visibgraph.viz.plot_modularity_profile)(result[, ax, title]) | Best contiguous modularity $Q^*_K$ against the number of segments $K$. |
| [`plot_motif_profile`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_motif_profile.html#visibgraph.viz.plot_motif_profile)(graphs[, ax, size, ...]) | Sequential motif profiles as grouped bars, with the exact i.i.d. |
| [`plot_multiplex`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_multiplex.html#visibgraph.viz.plot_multiplex)(M, *[, max_layers, figsize, ...]) | Stacked arc diagrams of the layers and the interlayer mutual information matrix. |
| [`plot_network`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_network.html#visibgraph.viz.plot_network)(H[, ax, weight, layout, ...]) | Draw a small weighted NetworkX graph (layer graph, transition network, ordinal partition network). |
| [`plot_scalogram`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_scalogram.html#visibgraph.viz.plot_scalogram)(S[, ax, cmap, center, title, ...]) | Visibility scalogram (`visibgraph.scalogram()`): widths on a log axis, time horizontal. |
| [`plot_segmentation`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_segmentation.html#visibgraph.viz.plot_segmentation)(y, boundaries[, ax, t, ...]) | Series with the segments shaded in alternating colours; true change points dashed. |
| [`plot_visibility`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_visibility.html#visibgraph.viz.plot_visibility)(G[, ax, style, color_by, ...]) | The series with its lines of sight. |
| [`plot_zone_ladder`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_zone_ladder.html#visibgraph.viz.plot_zone_ladder)(G[, ax, show, unit, ...]) | Zone ladder: label classes stacked in their natural order, visibility and transitions as arcs. |

## Constants

| [`BRAND`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.BRAND.html#visibgraph.viz.BRAND) | str(object='') -> str str(bytes_or_buffer[, encoding[, errors]]) -> str |
|---|---|
| [`CATEGORICAL`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.CATEGORICAL.html#visibgraph.viz.CATEGORICAL) | Built-in mutable sequence. |
| [`OKABE_ITO`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.OKABE_ITO.html#visibgraph.viz.OKABE_ITO) | Built-in mutable sequence. |
| [`ZONE_COLORS`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.ZONE_COLORS.html#visibgraph.viz.ZONE_COLORS) | Built-in mutable sequence. |
