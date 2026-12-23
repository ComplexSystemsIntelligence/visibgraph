> Zone ladder: label classes stacked in their natural order, visibility and transitions as arcs. The classes (for SPC zones LCL at the bottom, UCL at the top) form a vertical ladder; node area is the occupancy.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_zone_ladder.html

# visibgraph.viz.plot_zone_ladder

visibgraph.viz.plot_zone_ladder(*G*, *ax=None*, ***, *show='both'*, *unit='index'*, *min_count=1*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/viz/graphs.html#plot_zone_ladder)

Zone ladder: label classes stacked in their natural order, visibility and transitions as arcs.

The classes (for SPC zones LCL at the bottom, UCL at the top) form a vertical ladder; node area is the occupancy. Arcs on the right are the zone-aggregated visibility edges (width = number of edges, colour = mean span, light = short, dark = long); a loop on the right marks the self-visibility of a class, annotated with the number of edges and their mean span. Arcs on the left are the transitions between consecutive observations (width = frequency), loops on the left persistence. The picture puts the two aggregate networks of Ferenczi, Kummer and Abonyi (2026) side by side in one frame of reference.

Parameters:

**show**{“both”, “visibility”, “transitions”}

**min_count**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Hide aggregated edges with fewer edges than this.

## Examples using `visibgraph.viz.plot_zone_ladder`

!

[SPC-labelled horizontal visibility graphs](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_01_labelled_hvg.html)

SPC-labelled horizontal visibility graphs

!

[Transition networks and zone ladders](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_03_zone_ladders.html)

Transition networks and zone ladders
