> Shewhart individuals chart with SPC zones, zone-coloured points and rule violations. Frozen Phase-I baseline (estimated from y otherwise).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_control_chart.html

# visibgraph.viz.plot_control_chart

visibgraph.viz.plot_control_chart(*y*, *baseline=None*, ***, *t=None*, *graph=None*, *violations=None*, *size_by='degree'*, *ax=None*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/viz/series.html#plot_control_chart)

Shewhart individuals chart with SPC zones, zone-coloured points and rule violations.

Parameters:

**y**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

**baseline**`Baseline`, `optional`

Frozen Phase-I baseline (estimated from `y` otherwise).

**graph**`VisibilityGraph`, `optional`

If given (and `size_by="degree"`), marker areas grow with the visibility degree: hubs of the graph stand out on the chart.

**violations**[`None`](https://docs.python.org/3/builtins/constants.html#None), “we”, “nelson” or `DataFrame`

Rule violations to shade (output of `visibgraph.western_electric()`).

## Examples using `visibgraph.viz.plot_control_chart`

!

[SPC-labelled horizontal visibility graphs](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_01_labelled_hvg.html)

SPC-labelled horizontal visibility graphs

!

[Western Electric and Nelson rules](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_02_run_rules.html)

Western Electric and Nelson rules
