> Limited penetrable horizontal visibility graph (LPHVG). Nodes i<j are linked if at most ρ intermediate observations satisfy y_k≥min(y_i,y_j). Series and optional time stamps.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.limited_penetrable_hvg.html

# visibgraph.construct.limited_penetrable_hvg

visibgraph.construct.limited_penetrable_hvg(*y*, *t=None*, ***, *rho=1*, *max_span=None*, *directed=False*, *labels=None*, *label_names=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/penetrable.html#limited_penetrable_hvg)

Limited penetrable horizontal visibility graph (LPHVG).

Nodes $i<j$ are linked if at most $\rho$ intermediate observations satisfy $y_k\ge\min(y_i,y_j)$.

Parameters:

**y, t**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

Series and optional time stamps.

**rho**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Penetrable distance $\rho\ge0$; `rho=0` gives the HVG.

**max_span**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Maximum index distance $j-i$ of an edge (speeds up long series).

**directed, labels, label_names**`optional`

As for [`horizontal_visibility_graph()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.horizontal_visibility_graph.html#visibgraph.construct.horizontal_visibility_graph).

References

Zhou, T.-T., Jin, N.-D., Gao, Z.-K., Luo, Y.-B. (2012). Limited penetrable visibility graph for establishing complex network from time series. Acta Physica Sinica 61, 030506. Wang, M. et al. (2018). Exact results of the limited penetrable horizontal visibility graph associated to random time series and its application. Sci. Rep. 8, 5130.

Examples

```
>>> import visibgraph as vg
>>> vg.lphvg([3, 1, 2, 0, 4], rho=1).n_edges > vg.hvg([3, 1, 2, 0, 4]).n_edges
True

```
