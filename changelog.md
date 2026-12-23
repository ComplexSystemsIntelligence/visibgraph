> Release history of visibgraph: new methods, changes and fixes in every version.

Source: https://complexsystemsintelligence.github.io/visibgraph/changelog.html

# Changelog

## Changelog

### 1.0.1 (2026-12-23)

- Fixed: collinear points of decimal data. A point on the line of sight blocks the view, but rounding made `nvg([0.2,0.3,0.4])` differ from `nvg([2,3,4])`. Slopes whose rounding intervals overlap now count as equal, in all three methods of `nvg` and in `lpvg`; the edges equal those of exact rational arithmetic on the decimal values.

- Results that may change: NVG and LPVG, and the graphs derived from them (parametric, difference, bottom, dual-perspective, multiplex), of series rounded to a few decimals. Horizontal graphs and continuous data are not affected; the numbers of the book and the gallery are unchanged.

- The builders are slower by a factor of about 1.5 to 1.7 (100 000 samples: 2.0 s instead of 1.2 s).

### 1.0 (2026-11-29) — first release

- The SPC-labelled visibility graphs of Ferenczi, Kummer and Abonyi (Scientific Reports 16: 17774, 2026): eight SPC zones with a frozen Phase-I baseline, direction-aware Western Electric rules and the reference detector of the paper, zone-labelled natural and horizontal visibility graphs, state transition networks, zone-aggregated graphs and the structural features of the study. The data generator of the paper is ported line by line (`load_six_sigma_benchmark`) and reproduces the published data set value for value.

- The visibility graph family: natural (divide and conquer, with a scan and a brute-force reference), horizontal (O(N) stack), directed and weighted graphs with ten edge weights, limited penetrable graphs (LPVG, LPHVG), parametric graphs, difference graphs, bottom and dual-perspective graphs, sliding-window graphs and an online horizontal visibility graph, multiplex graphs of multivariate series and image visibility graphs (IHVG4/8). All builders are checked against the definitions by brute force and against `ts2vg`.

- Measures: exact iid references (HVG, DHVG, LPHVG, periodic mean degree), exponential fits with a safe lower cut-off (a cut-off of 2 returns ln(3/2) for every aperiodic series — proved in the book), discrete power-law fits, the Hurst exponent, time irreversibility, sequential motifs with their iid probabilities, global and node features, horizons, cut profiles, graph distances; shuffle, phase, IAAFT and block surrogates with rank tests.

- New for labelled graphs: zone-to-zone visibility and transition features, visibility enrichment against the exact permutation expectation, the zone ladder view, the Nelson rules, and the link between visibility spans and the run lengths and ARL of control charts.

- Segmentation: window features with PELT and binary segmentation, divergence profiles, an exact dynamic program for optimal contiguous modularity with configuration, span and spatial null models and a surrogate stopping rule, community segmentation, the visibility scalogram and segmentation scores.

- Other series networks for comparison: ordinal partition networks, quantile graphs, recurrence networks.

- Static views (`visibgraph.viz`): sight lines, arc diagrams, adjacency and label matrices, horizon and barrier profiles, control charts, zone ladders, graph and network layouts, degree distributions, motif profiles, feature timelines, divergence and modularity profiles, segmentations, scalograms, multiplex views, degree images and a dashboard; plotly twins (`visibgraph.interactive`).

- Interoperability: pandas Series input and the `series.vg` accessor; NetworkX, igraph and ts2vg; GraphML, GEXF, GML, Pajek, node-link JSON and CSV; the `VisibilityFeatures` scikit-learn transformer and the `WERuleClassifier`; tables ready for `ruptures`.

- Data sets: the six-sigma benchmark, the Tennessee Eastman process (faults 0, 1, 4, 5, 6, 11), the Nile, lynx and sunspot series; generators of white noise, AR(1), logistic and Hénon maps, the Lorenz flow, fractional Gaussian noise and motion, periodic, regime-switching and control-chart pattern series.

- 41 gallery examples, Sphinx documentation and the companion book (PDF, EPUB and web edition) *Visibility Graphs of Time Series in Python*.
