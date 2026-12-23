<p align="center"><img src="https://raw.githubusercontent.com/ComplexSystemsIntelligence/visibgraph/main/docs/_static/banner.png" alt="visibgraph: visibility graphs of time series in Python"></p>

# visibgraph: visibility graphs of time series in Python

[![tests](https://github.com/ComplexSystemsIntelligence/visibgraph/actions/workflows/ci.yml/badge.svg)](https://github.com/ComplexSystemsIntelligence/visibgraph/actions/workflows/ci.yml)
[![docs](https://img.shields.io/badge/docs-gallery%20%2B%20API-285780)](https://complexsystemsintelligence.github.io/visibgraph)
[![book](https://img.shields.io/badge/book-PDF%20%C2%B7%20EPUB%20%C2%B7%20web-D55E00)](https://complexsystemsintelligence.github.io/visibgraph/book.html)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24645791.svg)](https://doi.org/10.5281/zenodo.24645791)
[![PyPI](https://img.shields.io/pypi/v/visibgraph.svg)](https://pypi.org/project/visibgraph/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/ComplexSystemsIntelligence/visibgraph/blob/main/LICENSE)

**visibgraph** turns time series into networks and reads the dynamics off them. A
visibility graph links two observations when the straight line between them
passes above everything in between (Lacasa et al., PNAS 2008); its degrees,
motifs, spans and communities then describe the series. The package builds the
whole visibility graph family, compares the graphs with exact reference results,
labels them with the zones of statistical process control as proposed by
Ferenczi, Kummer and Abonyi
([Scientific Reports 16: 17774, 2026](https://doi.org/10.1038/s41598-026-48718-6)),
segments series through them and draws them. Several methods are new: the exact
contiguous-modularity segmentation with a surrogate stopping rule, visibility
enrichment of labelled graphs, the zone ladder, the visibility scalogram, and the
link between visibility spans and the average run length of control charts.

How does visibgraph compare with other packages for visibility graphs of time series? See [choosing a package](https://complexsystemsintelligence.github.io/visibgraph/choosing.html).

| Module | Contents |
|---|---|
| `visibgraph.core` | `VisibilityGraph`: degrees (past and future), spans, edge weights, windows (hereditary property), set operations, Laplacian, node and edge tables |
| `visibgraph.construct` | natural (divide and conquer, O(N log N) on average), horizontal (O(N) stack), directed, weighted, limited penetrable (LPVG, LPHVG), parametric, difference, bottom and dual-perspective, sliding-window, online, multiplex and image visibility graphs |
| `visibgraph.measures` | exact iid references (HVG, DHVG, LPHVG, periodic), exponential and power-law fits with safe defaults, Hurst exponent, irreversibility, sequential motifs, global and node features, horizons, cut profiles, graph distances |
| `visibgraph.symbolic`, `visibgraph.spc`, `visibgraph.labelled` | frozen Phase-I baselines, eight SPC zones, SAX, ordinal patterns; Western Electric and Nelson rules, the reference classifier, ARL; zone-to-zone visibility, state transition networks, label-aggregated graphs, label enrichment |
| `visibgraph.segment` | window features with PELT and binary segmentation, divergence profiles, exact contiguous modularity (configuration, span and spatial null models), community segmentation, visibility scalograms, segmentation scores |
| `visibgraph.networks`, `visibgraph.surrogates` | ordinal partition networks, quantile graphs, recurrence networks; shuffle, phase, IAAFT and block surrogates with rank tests |
| `visibgraph.viz`, `visibgraph.interactive` | sight lines, arc diagrams, adjacency and label matrices, horizon and barrier profiles, control charts, zone ladders, networks, degree distributions, motif profiles, feature timelines, divergence and modularity profiles, scalograms, multiplex views, dashboards; plotly twins |
| `visibgraph.ml`, `visibgraph.io`, `visibgraph.accessor` | scikit-learn transformer and rule classifier; NetworkX, igraph, ts2vg, GraphML, GEXF, GML, Pajek, JSON, CSV; the `series.vg` pandas accessor |
| `visibgraph.datasets` | the six-sigma benchmark of the paper (bit-exact port), Tennessee Eastman, Nile, lynx, sunspots; generators of maps, flows, AR, fractional Gaussian noise and motion, periodic, regime-switching and control-chart series |

## Installation

```bash
pip install visibgraph
```

Python ≥ 3.10; depends on numpy, scipy, networkx, pandas and matplotlib.
`pip install "visibgraph[all]"` adds plotly, igraph, ts2vg, ruptures and scikit-learn.

## Quick start

```python
import visibgraph as vg
from visibgraph.viz import plot_visibility, plot_zone_ladder

y = vg.datasets.ar1(500, phi=0.6, random_state=1)
G = vg.hvg(y)                                     # horizontal visibility graph in O(N)
vg.exponential_fit(G.degree())                    # lambda against ln(3/2) of iid noise
vg.irreversibility(G)                             # time asymmetry of the series

bench = vg.datasets.load_six_sigma_benchmark()    # the benchmark of the paper
y, base = bench.X[1500], bench.baseline(1500)     # frozen Phase-I baseline
G = vg.nvg(y, labels=vg.spc_zones(y, base))       # zone-labelled natural visibility graph
vg.western_electric(y, base)                      # rule, direction, start, end
plot_visibility(G); plot_zone_ladder(G)           # sight lines; visibility between zones

y, truth = vg.datasets.regime_switching(random_state=0)
vg.modularity_segmentation(vg.nvg(y)).boundaries  # exact contiguous-modularity segmentation
```

## Documentation and book

* Documentation, gallery of 41 runnable examples and API reference:
  <https://complexsystemsintelligence.github.io/visibgraph>
* The companion book, *Visibility Graphs of Time Series in Python: The visibgraph
  toolbox* (CC BY 4.0): [PDF](https://complexsystemsintelligence.github.io/visibgraph/visibgraph-book.pdf),
  [EPUB](https://complexsystemsintelligence.github.io/visibgraph/visibgraph-book.epub),
  [web edition](https://complexsystemsintelligence.github.io/visibgraph/book/index.html)

## Citing

Please cite the toolbox and the original paper (see `CITATION.cff`):

> J. Abonyi, M. Ferenczi, A. Kummer, *visibgraph: visibility graphs of time series in Python*, version 1.0.1, 2026, doi:[10.5281/zenodo.24645791](https://doi.org/10.5281/zenodo.24645791).
>
> M. Ferenczi, A. Kummer, J. Abonyi, Six-sigma approach-based visibility graphs, *Scientific Reports* 16 (2026) 17774, doi:10.1038/s41598-026-48718-6.

## Acknowledgments

Developed at the University of Pannonia, Veszprém, by the
[Complex Systems Intelligence](https://complexsystemsintelligence.github.io) group
([abonyilab.com](https://www.abonyilab.com)). The research was supported by the
National Research, Development and Innovation Office of Hungary (NKFIH) through the
OTKA 143482 project.

## License

MIT for the software; CC BY 4.0 for the book.
