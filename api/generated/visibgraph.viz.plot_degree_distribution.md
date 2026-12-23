> Degree distributions on a semi-logarithmic scale, with the i.i.d. reference. graphs is a graph or a list of graphs (or a dict name → graph).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_degree_distribution.html

# visibgraph.viz.plot_degree_distribution

visibgraph.viz.plot_degree_distribution(*graphs*, *ax=None*, ***, *which='total'*, *reference='auto'*, *log=True*, *fit=False*, *labels=None*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/viz/distributions.html#plot_degree_distribution)

Degree distributions on a semi-logarithmic scale, with the i.i.d. reference.

`graphs` is a graph or a list of graphs (or a dict name → graph). The reference $P(k)=\frac13(\frac23)^{k-2}$ of the HVG of an uncorrelated series is drawn as a line (`reference="auto"` for horizontal graphs); straight lines on this scale are exponential tails, whose slope is $-\lambda$. With `fit=True` the fitted tail exponents are added to the legend.

## Examples using `visibgraph.viz.plot_degree_distribution`

!

[Exact results for uncorrelated and periodic series](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/01_basics/plot_03_exact_results.html)

Exact results for uncorrelated and periodic series

!

[Chaos, noise and correlation in the degree tail](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/03_measures/plot_01_chaos_vs_noise.html)

Chaos, noise and correlation in the degree tail
