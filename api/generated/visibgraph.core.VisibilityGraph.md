> Visibility graph of a (univariate) series. Node pairs; stored with i<j, unique and lexicographically sorted. Strictly increasing time stamps; 0, 1,..., N-1 by default.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.core.VisibilityGraph.html

# visibgraph.core.VisibilityGraph

classvisibgraph.core.VisibilityGraph(*y*, *edges*, *t=None*, ***, *kind='custom'*, *directed=False*, *labels=None*, *label_names=None*, *params=None*, *index=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Visibility graph of a (univariate) series.

Parameters:

**y**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of``shape` (N,)

Values of the series.

**edges**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of``shape` (`E`, 2)

Node pairs; stored with $i<j$, unique and lexicographically sorted.

**t**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of``shape` (N,), `optional`

Strictly increasing time stamps; `0,1,...,N-1` by default.

**kind**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Name of the visibility criterion (`"nvg"`, `"hvg"`, `"lphvg"`, …).

**directed**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

If True the edges are read in the direction of time, $i\to j$, and in- and out-degrees count links to the past and to the future.

**labels**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of``shape` (N,), `optional`

Node labels (symbols), for instance SPC zone codes.

**label_names**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Names of the integer labels.

**params**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), `optional`

Parameters of the builder (kept for reports and file export).

**index**[`pandas.Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index), `optional`

Index of the original [`pandas.Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series).

Attributes:

**y, t**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

The series and its time stamps.

**edges**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`E`, 2)

The edges, $i<j$.

Examples

```
>>> import visibgraph as vg
>>> G = vg.hvg([3, 1, 2, 4])
>>> G.edges.tolist()
[[0, 1], [0, 2], [0, 3], [1, 2], [2, 3]]
>>> G.degree().tolist()
[3, 2, 3, 2]

```

adjacency(*weight=None*, *dense=False*, *directed=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.adjacency)

Adjacency matrix (SciPy CSR by default, NumPy array with `dense=True`).

The matrix is symmetric unless the graph (or the `directed` argument) is directed, in which case $a_{ij}$ is set for $i<j$ only.

copy()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.copy)

A deep copy.

degree()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.degree)

Degrees $k_i$ (number of visible neighbors).

difference(*other*, *kind=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.difference)

Edges of this graph that are not in `other`.

edge_frame(*weights=('span','slope')*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.edge_frame)

Edge table: `source`, `target` and the requested weights.

filter_edges(*mask*, *kind=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.filter_edges)

Keep the edges where the boolean `mask` is True.

has_edge(*i*, *j*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.has_edge)

True if nodes `i` and `j` see each other.

in_degree()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.in_degree)

Number of visible neighbors in the past, $k^{\leftarrow}_i=|\{j<i:(j,i)\in E\}|$.

intersection(*other*, *kind=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.intersection)

Edges common to both graphs.

label_of(*i*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.label_of)

Label (name if available) of node `i`.

laplacian(*normalized=False*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.laplacian)

Graph Laplacian $\mathbf{L}=\mathbf{D}-\mathbf{A}$ (dense).

propertyn_edges

Number of edges $E$.

propertyn_nodes

Number of nodes $N$.

neighbors(*i*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.neighbors)

Sorted indices of the nodes visible from node `i`.

node_frame()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.node_frame)

Node table: time, value, degree, in- and out-degree and label.

out_degree()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.out_degree)

Number of visible neighbors in the future, $k^{\rightarrow}_i=|\{j>i:(i,j)\in E\}|$.

reverse()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.reverse)

Graph of the time-reversed series (the same edges, renumbered $i\mapsto N-1-i$).

set_labels(*labels*, *label_names=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.set_labels)

Attach node labels (in place) and return the graph.

Labels are stored as integer codes; non-integer labels (strings) are encoded in order of first appearance and their names kept in `label_names`.

spans(*unit='time'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.spans)

Temporal length of the edges, $t_j-t_i$ (`unit="time"`) or $j-i$ (`"index"`).

strength(*weight='span'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.strength)

Weighted degree: the sum of the weights of the incident edges.

to_networkx(*weights=('span',)*, *node_attributes=True*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.to_networkx)

The graph as a [`networkx.Graph`](https://networkx.org/documentation/stable/reference/classes/graph.html#networkx.Graph) (or `DiGraph` if directed).

Nodes are the integers `0..N-1` with attributes `time`, `value`, `degree` and, if present, `label`; edges carry the requested weights (see [`weight()`]). All attributes are plain Python scalars, so the graph can be written to GraphML, GEXF or JSON without loss.

union(*other*, *kind=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.union)

Edges of either graph (the graphs must be built on the same series).

weight(*name='span'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.weight)

Edge weights derived from the geometry of the edges.

`name` is one of [`EDGE_WEIGHTS`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.core.EDGE_WEIGHTS.html#visibgraph.core.EDGE_WEIGHTS):

- `"span"`: $t_j-t_i$, the time over which the two observations see each other (the edge weight of Ferenczi, Kummer and Abonyi, 2026);

- `"index_span"`: $j-i$;

- `"distance"`: Euclidean length $\sqrt{(t_j-t_i)^2+(y_j-y_i)^2}$;

- `"slope"`: $(y_j-y_i)/(t_j-t_i)$;

- `"angle"`: $\arctan$ of the slope, in $(-\pi/2,\pi/2)$;

- `"abs_angle"`: its absolute value (weighted visibility graphs of EEG studies);

- `"view_angle"`: $\pi/2+\arctan$ slope, the angle to the downward vertical used by the parametric visibility graph;

- `"abs_diff"`: $|y_j-y_i|$.

An array of length $E$ is returned unchanged; `None` gives ones.

window(*start*, *stop*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#VisibilityGraph.window)

Graph of the consecutive nodes `start,...,stop-1`, renumbered from 0.

Every visibility criterion of the package is *hereditary*: whether two nodes see each other depends only on the observations between them. The induced subgraph of a run of consecutive nodes is therefore exactly the visibility graph of the corresponding piece of the series, and sliding-window graphs can be cut out of one global graph.
