> Ordinal partition (transition) network. Returns a weighted networkx.DiGraph whose nodes are the observed ordinal patterns (attribute count) and whose edge weights are the numbers of transitions between consecutive patterns.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.networks.ordinal_partition_network.html

# visibgraph.networks.ordinal_partition_network

visibgraph.networks.ordinal_partition_network(*y*, *order=3*, *delay=1*, ***, *self_loops=False*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/networks.html#ordinal_partition_network)

Ordinal partition (transition) network.

Returns a weighted [`networkx.DiGraph`](https://networkx.org/documentation/stable/reference/classes/digraph.html#networkx.DiGraph) whose nodes are the observed ordinal patterns (attribute `count`) and whose edge weights are the numbers of transitions between consecutive patterns.

References

Small, M. (2013). Complex networks from time series: capturing dynamics. IEEE International Symposium on Circuits and Systems, 2509–2512. McCullough, M., Small, M., Stemler, T., Iu, H. H.-C. (2015). Time lagged ordinal partition networks for capturing dynamics of continuous dynamical systems. Chaos 25, 053101.

## Examples using `visibgraph.networks.ordinal_partition_network`

!

[Other routes from series to networks](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_07_other_networks.html)

Other routes from series to networks
