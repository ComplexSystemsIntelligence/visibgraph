> Limited penetrable (natural) visibility graph (LPVG). Nodes i<j are linked if at most ρ intermediate observations lie on or above the line joining them.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.limited_penetrable_visibility_graph.html

# visibgraph.construct.limited_penetrable_visibility_graph

visibgraph.construct.limited_penetrable_visibility_graph(*y*, *t=None*, ***, *rho=1*, *max_span=None*, *directed=False*, *labels=None*, *label_names=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/penetrable.html#limited_penetrable_visibility_graph)

Limited penetrable (natural) visibility graph (LPVG).

Nodes $i<j$ are linked if at most $\rho$ intermediate observations lie on or above the line joining them. Seen from node $i$ this means that fewer than $\rho+1$ intermediate slopes are at least as large as the slope to $j$; the algorithm keeps the $\rho+1$ largest slopes in a heap, $O(N^2\log\rho)$.

Parameters:

**y, t**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

Series and optional time stamps.

**rho**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Penetrable distance; `rho=0` gives the natural visibility graph.

**max_span**[`float`](https://docs.python.org/3/builtins/functions.html#float), `optional`

Maximum time distance of an edge.

References

Zhou, T.-T., Jin, N.-D., Gao, Z.-K., Luo, Y.-B. (2012). Acta Physica Sinica 61, 030506. Gao, Z.-K., Cai, Q., Yang, Y.-X., Dang, W.-D., Zhang, S.-S. (2016). Multiscale limited penetrable horizontal visibility graph for analyzing nonlinear time series. Sci. Rep. 6, 35622.
