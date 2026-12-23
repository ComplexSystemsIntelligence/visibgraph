> Quantile graph: Markov transition network between the q quantile bins. Nodes 0..q-1 with low / high bin bounds; edges with count and weight (transition probability over lag steps).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.networks.quantile_graph.html

# visibgraph.networks.quantile_graph

visibgraph.networks.quantile_graph(*y*, *q=10*, ***, *lag=1*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/networks.html#quantile_graph)

Quantile graph: Markov transition network between the `q` quantile bins.

Returns:

[`networkx.DiGraph`](https://networkx.org/documentation/stable/reference/classes/digraph.html#networkx.DiGraph)

Nodes `0..q-1` with `low`/`high` bin bounds; edges with `count` and `weight` (transition probability over `lag` steps).

References

Campanharo, A. S. L. O., Sirer, M. I., Malmgren, R. D., Ramos, F. M., Amaral, L. A. N. (2011). Duality between time series and networks. PLoS ONE 6, e23378.

## Examples using `visibgraph.networks.quantile_graph`

!

[Other routes from series to networks](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_07_other_networks.html)

Other routes from series to networks
