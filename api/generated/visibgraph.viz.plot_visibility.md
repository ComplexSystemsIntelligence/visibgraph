> The series with its lines of sight. Natural visibility edges are drawn as straight lines between the tops of the observations, horizontal ones as horizontal lines at the height of the lower end point, bottom ones from below.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_visibility.html

# visibgraph.viz.plot_visibility

visibgraph.viz.plot_visibility(*G*, *ax=None*, ***, *style='auto'*, *color_by=None*, *edge_color='span'*, *highlight=None*, *max_edges=4000*, *linewidth=0.8*, *alpha=None*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/viz/series.html#plot_visibility)

The series with its lines of sight.

Natural visibility edges are drawn as straight lines between the tops of the observations, horizontal ones as horizontal lines at the height of the lower end point, bottom ones from below.

Parameters:

**style**{“auto”, “bars”, “stems”, “line”}

How the observations are drawn; `"auto"` uses bars up to 60 points.

**color_by**[`None`](https://docs.python.org/3/builtins/constants.html#None), “degree”, “label” or [`array`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Colour of the observations.

**edge_color**“span”, `a``colour` or [`None`](https://docs.python.org/3/builtins/constants.html#None)

Colour of the lines of sight: by temporal length (short light, long dark) or fixed.

**highlight**[`int`](https://docs.python.org/3/builtins/functions.html#int) or [sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Nodes whose lines of sight are drawn in vermilion on top.

**max_edges**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Draw at most this many edges (the longest ones are kept).

## Examples using `visibgraph.viz.plot_visibility`

!

[First steps: natural and horizontal visibility](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/01_basics/plot_01_first_steps.html)

First steps: natural and horizontal visibility

!

[Time stamps, pandas and windows](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/01_basics/plot_04_time_and_windows.html)

Time stamps, pandas and windows

!

[Limited penetrable visibility graphs](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_02_penetrable.html)

Limited penetrable visibility graphs

!

[Difference, bottom and dual-perspective graphs](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_04_difference_dual.html)

Difference, bottom and dual-perspective graphs

!

[SPC-labelled horizontal visibility graphs](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_01_labelled_hvg.html)

SPC-labelled horizontal visibility graphs

!

[Lines of sight](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_01_sight_lines.html)

Lines of sight

!

[Interactive figures](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_06_interactive.html)

Interactive figures
