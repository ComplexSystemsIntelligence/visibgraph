> Visibility horizon chart: how far every observation sees. For each observation a horizontal bar at its height spans from its farthest visible neighbor in the past to the farthest in the future;

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_horizon.html

# visibgraph.viz.plot_horizon

visibgraph.viz.plot_horizon(*G*, *ax=None*, ***, *cmap=<matplotlib.colors.LinearSegmentedColormapobject>*, *title=None*, *linewidth=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/viz/series.html#plot_horizon)

Visibility horizon chart: how far every observation sees.

For each observation a horizontal bar at its height spans from its farthest visible neighbor in the past to the farthest in the future; bar colour encodes the total horizon. Dominant peaks show as long dark bars, observations in a valley as short light ones. The chart condenses the whole edge set into $N$ segments and stays readable for long series.

## Examples using `visibgraph.viz.plot_horizon`

!

[Horizons and barriers](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_03_horizons_and_barriers.html)

Horizons and barriers
