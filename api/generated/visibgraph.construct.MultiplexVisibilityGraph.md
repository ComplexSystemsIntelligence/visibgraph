> Layers of visibility graphs on a common time axis. Graph of the edges present in at least one layer (on the first layer’s series). Degree matrix of shape (M, N).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.MultiplexVisibilityGraph.html

# visibgraph.construct.MultiplexVisibilityGraph

classvisibgraph.construct.MultiplexVisibilityGraph(*layers*, *names=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/multivariate.html#MultiplexVisibilityGraph)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Layers of visibility graphs on a common time axis.

Attributes:

**layers**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of``VisibilityGraph`

**names**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

aggregate()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/multivariate.html#MultiplexVisibilityGraph.aggregate)

Graph of the edges present in at least one layer (on the first layer’s series).

degrees()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/multivariate.html#MultiplexVisibilityGraph.degrees)

Degree matrix of shape (M, N).

edge_overlap()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/multivariate.html#MultiplexVisibilityGraph.edge_overlap)

Average edge overlap $\omega\in[1/M,1]$.

interlayer_mutual_information(*base=2.0*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/multivariate.html#MultiplexVisibilityGraph.interlayer_mutual_information)

Matrix of interlayer mutual information of the degree sequences (bits by default).

layer_graph(*base=2.0*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/multivariate.html#MultiplexVisibilityGraph.layer_graph)

Weighted NetworkX graph of the layers, edge weight = interlayer mutual information.

mean_mutual_information(*base=2.0*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/multivariate.html#MultiplexVisibilityGraph.mean_mutual_information)

Average $I_{\alpha\beta}$ over the pairs of distinct layers.

pairwise_overlap()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/multivariate.html#MultiplexVisibilityGraph.pairwise_overlap)

Jaccard overlap of the edge sets for every pair of layers.

window(*start*, *stop*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/multivariate.html#MultiplexVisibilityGraph.window)

The multiplex of a window of consecutive time points.
