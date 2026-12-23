> Visibility graphs of time series: construction of the whole visibility graph family, exact reference results, measures, SPC-labelled graphs (Western Electric and Nelson rules), segmentation (including exact contiguous modularity), and visualization, with interoperability to networkx, igraph, pandas and scikit-learn.

Source: https://complexsystemsintelligence.github.io/visibgraph/

# visibgraph: visibility graphs of time series

![visibgraph](https://complexsystemsintelligence.github.io/visibgraph/_images/banner.png)

**visibgraph** turns time series into networks and reads the dynamics off them. A visibility graph links two observations when the straight line between them passes above everything in between; its degrees, motifs, spans and communities then describe the series. The package builds the whole visibility graph family, compares the graphs with exact reference results, labels them with the zones of statistical process control as proposed by Ferenczi, Kummer and Abonyi (*Scientific Reports*, 2026), segments series through them and draws them. Graphs convert to NetworkX, igraph, pandas and scikit-learn.

Construction

Natural (divide and conquer), horizontal (O(N)), directed, weighted, limited penetrable, parametric, difference, bottom and dual-perspective, sliding-window, online, multiplex and image visibility graphs.

[Construction](https://complexsystemsintelligence.github.io/visibgraph/api/construct.html)

Measures

Exact reference distributions, exponential and power-law fits, Hurst exponent, irreversibility, motif profiles, global and node features, surrogate tests.

[Measures](https://complexsystemsintelligence.github.io/visibgraph/api/measures.html)

SPC-labelled graphs

Eight SPC zones with a frozen baseline, Western Electric and Nelson rules, zone-to-zone visibility, state transition networks, label enrichment, run lengths.

[Run rules](https://complexsystemsintelligence.github.io/visibgraph/api/spc.html)

Segmentation

Window features with PELT, divergence profiles, the exact contiguous-modularity dynamic program with a surrogate stopping rule, visibility scalograms, scores.

[Segmentation](https://complexsystemsintelligence.github.io/visibgraph/api/segment.html)

Visualization

Sight lines, arc diagrams, visibility matrices, horizon and barrier profiles, zone ladders, scalograms, multiplex views and dashboards; plotly twins.

[Visualization](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/index.html)

Other series networks

Ordinal partition networks, quantile graphs and recurrence networks, for comparison with visibility graphs.

[Other series networks](https://complexsystemsintelligence.github.io/visibgraph/api/networks.html)

Import and export

pandas Series and the `series.vg` accessor; NetworkX, igraph, ts2vg; GraphML, GEXF (Gephi), GML, Pajek, JSON, CSV; scikit-learn; ruptures.

[Interoperability](https://complexsystemsintelligence.github.io/visibgraph/interoperability.html)

Data sets

The six-sigma benchmark of the paper (bit-exact), Tennessee Eastman, Nile, lynx, sunspots, and generators of maps, flows, fractional noise and regimes.

[Data sets](https://complexsystemsintelligence.github.io/visibgraph/api/datasets.html)

The book

*Visibility Graphs of Time Series in Python*: methods, exact results, algorithms and every example of the gallery.

[The book](https://complexsystemsintelligence.github.io/visibgraph/book.html)

## Quick start

```python
import visibgraph as vg

y = vg.datasets.ar1(500, phi=0.6, random_state=1)
G = vg.hvg(y)                                    # horizontal visibility graph in O(N)
vg.exponential_fit(G.degree())                   # lambda against ln(3/2) of iid noise
vg.irreversibility(G)                            # time asymmetry

bench = vg.datasets.load_six_sigma_benchmark()   # the benchmark of the paper
y, base = bench.X[1500], bench.baseline(1500)
G = vg.nvg(y, labels=vg.spc_zones(y, base))      # zone-labelled natural VG
vg.western_electric(y, base)                     # rule, direction, start, end

vg.viz.plot_visibility(G)                        # the series and its sight lines
vg.viz.plot_zone_ladder(G)                       # visibility between SPC zones

```
