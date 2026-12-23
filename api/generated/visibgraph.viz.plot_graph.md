> Draw the visibility graph as a network. layout: "kamada_kawai", "spring", "circle" (nodes on a circle in time order) or "time" (x = time, y = value — the series itself). color_by: "time", "degree", "label" or None.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_graph.html

# visibgraph.viz.plot_graph

visibgraph.viz.plot_graph(*G*, *ax=None*, ***, *layout='kamada_kawai'*, *color_by='time'*, *size_by='degree'*, *with_labels=False*, *seed=0*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/viz/graphs.html#plot_graph)

Draw the visibility graph as a network.

`layout`: `"kamada_kawai"`, `"spring"`, `"circle"` (nodes on a circle in time order) or `"time"` (x = time, y = value — the series itself). `color_by`: `"time"`, `"degree"`, `"label"` or None.

## Examples using `visibgraph.viz.plot_graph`

!

[First steps: natural and horizontal visibility](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/01_basics/plot_01_first_steps.html)

First steps: natural and horizontal visibility

!

[Other routes from series to networks](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_07_other_networks.html)

Other routes from series to networks

!

[The graph as a network](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_04_networks.html)

The graph as a network
