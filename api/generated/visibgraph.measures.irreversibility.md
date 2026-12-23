> Time irreversibility from the directed visibility graph. The divergence between the out-degree (future links) and in-degree (past links) distributions vanishes for time-reversible processes and is positive for irreversible ones…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.irreversibility.html

# visibgraph.measures.irreversibility

visibgraph.measures.irreversibility(*G_or_y*, *kind='hvg'*, *statistic='kld'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/measures.html#irreversibility)

Time irreversibility from the directed visibility graph.

The divergence between the out-degree (future links) and in-degree (past links) distributions vanishes for time-reversible processes and is positive for irreversible ones such as dissipative chaotic maps (Lacasa et al., 2012).

Parameters:

**G_or_y**`VisibilityGraph` or [array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

A graph, or a series from which a graph of `kind` is built.

**statistic**{“kld”, “jsd”, “tv”}

`"kld"` is $D[P_{\mathrm{out}}\Vert P_{\mathrm{in}}]$ over the common support.
