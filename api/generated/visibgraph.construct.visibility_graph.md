> Build a visibility graph of any kind by name. Series and optional time stamps. "nvg", "hvg", "lpvg", "lphvg", "pnvg", "dvg", "bottom-nvg", "bottom-hvg", "dual-nvg" or "dual-hvg".

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.visibility_graph.html

# visibgraph.construct.visibility_graph

visibgraph.construct.visibility_graph(*y*, *t=None*, ***, *kind='nvg'*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/variants.html#visibility_graph)

Build a visibility graph of any kind by name.

Parameters:

**y, t**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

Series and optional time stamps.

**kind**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

`"nvg"`, `"hvg"`, `"lpvg"`, `"lphvg"`, `"pnvg"`, `"dvg"`, `"bottom-nvg"`, `"bottom-hvg"`, `"dual-nvg"` or `"dual-hvg"`.

****kw**

Passed to the builder (`rho`, `alpha`, `max_span`, `directed`, `labels`, …).

Examples

```
>>> import visibgraph as vg
>>> vg.visibility_graph([1, 3, 2, 4], kind="hvg")
VisibilityGraph(hvg, 4 nodes, 4 edges)

```
