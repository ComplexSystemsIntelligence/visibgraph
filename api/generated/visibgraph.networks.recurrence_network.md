> Epsilon-recurrence network of the delay-embedded series. Nodes are the embedding vectors (time points); two are linked if their Euclidean distance is below ε.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.networks.recurrence_network.html

# visibgraph.networks.recurrence_network

visibgraph.networks.recurrence_network(*y*, ***, *dim=2*, *delay=1*, *epsilon=None*, *recurrence_rate=0.05*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/networks.html#recurrence_network)

Epsilon-recurrence network of the delay-embedded series.

Nodes are the embedding vectors (time points); two are linked if their Euclidean distance is below $\varepsilon$. Without `epsilon` the threshold is set so that a fraction `recurrence_rate` of the pairs is linked. $O(N^2)$ memory.

References

Marwan, N., Donges, J. F., Zou, Y., Donner, R. V., Kurths, J. (2009). Complex network approach for recurrence analysis of time series. Phys. Lett. A 373, 4246–4254.

## Examples using `visibgraph.networks.recurrence_network`

!

[Other routes from series to networks](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_07_other_networks.html)

Other routes from series to networks
