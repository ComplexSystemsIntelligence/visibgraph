# visibgraph — design contract

This document is the single source of truth for notation, API conventions and
code organisation. Every module, docstring, example and book chapter follows it.
The visual identity and the book conventions are shared with the sister projects
`fuzzyclust`, `graphclust`, `nocad`, `hatvis` and `spmviz` (ComplexSystemsIntelligence).

## 1. Unified notation (docstrings, Sphinx and the book)

| Symbol | Meaning | Code name |
|---|---|---|
| $y_1,\dots,y_N$ | values of the series | `G.y` |
| $t_1<\dots<t_N$ | time stamps (index positions by default) | `G.t` |
| $\mathcal{G}=(\mathcal{V},\mathcal{E})$ | visibility graph, node $i$ for observation $(t_i,y_i)$ | `VisibilityGraph` |
| $(i,j)\in\mathcal{E}$, $i<j$ | edge (line of sight) | `G.edges` |
| $E=\lvert\mathcal{E}\rvert$ | number of edges | `G.n_edges` |
| $k_i$, $k^{\mathrm{in}}_i$, $k^{\mathrm{out}}_i$ | degree, links to the past, links to the future | `degree`, `in_degree`, `out_degree` |
| $P(k)$ | degree distribution | `degree_distribution` |
| $\lambda$, $\gamma$ | exponential tail exponent, power-law exponent | `exponential_fit`, `power_law_fit` |
| $\tau_{ij}=t_j-t_i$ | span of an edge | `G.spans()`, `G.weight("span")` |
| $h^{\leftarrow}_i$, $h^{\rightarrow}_i$ | visibility horizons to the past and to the future | `horizons` |
| $\rho$ | penetrable distance | `rho` |
| $\alpha$ | view angle of the parametric graph | `alpha` |
| $\mathcal{L}$, $\ell_i$ | label alphabet, label of node $i$ | `G.label_names`, `G.labels` |
| $\mu$, $\sigma$ | frozen Phase-I baseline of a control chart | `Baseline` |
| $m$ | window width | `width` |
| $Q$ | modularity | `modularity_segmentation` |

Conventions:
* Nodes are 0-indexed in code; the book writes $1,\dots,N$.
* All graphs are simple (no loops, no multiple edges); edges are stored once, as
  `(i, j)` with `i < j`, sorted lexicographically. A directed visibility graph
  orients every edge from the past to the future.
* Without explicit time stamps $t_i=i$. A pandas `DatetimeIndex` is converted to
  seconds since the first observation.
* SPC zone codes are 0 = LCL, 1 = A−, 2 = B−, 3 = C−, 4 = C+, 5 = B+, 6 = A+,
  7 = UCL, computed from a frozen Phase-I baseline (never from the monitored
  window itself, unless the user asks for it).

## 2. API contract

### Inputs
* Builders take a series `y` (array-like or pandas Series) and optional time
  stamps `t`; keyword arguments select the variant (`kind`, `directed`, `rho`,
  `alpha`, `max_span`, `labels`, `label_names`). `visibility_graph(y, kind=...)`
  dispatches to every builder.
* Analysis and plotting functions take a `VisibilityGraph` and never mutate it.

### Results
* `VisibilityGraph` is a thin container: values, time stamps, the edge array,
  optional labels with names, the kind and the parameters. Everything else is
  derived on demand (degrees, spans, weights, sparse matrices, tables).
  `G.window(a, b)` uses the hereditary property: the graph of a window is the
  induced subgraph of the graph of the series (natural and horizontal criteria).
* Exported graphs carry only plain Python scalars as attributes, so that every
  graph can be written to GraphML, GEXF, GML, Pajek, JSON or CSV without loss.
* Measures return floats, NumPy arrays, dictionaries or pandas tables; tests
  return small result objects with the statistic, the surrogate distribution and
  the rank p-value.
* Estimators follow the scikit-learn conventions: `VisibilityFeatures` is a
  transformer with `get_feature_names_out`, `WERuleClassifier` a classifier.

### Plotting
* Every `plot_*` function returns the matplotlib `Axes` (or `Figure` for
  multi-panel figures), accepts `ax=`, and uses the shared palette: Pannon blue
  `#285780` for structure, the Okabe–Ito colors for categories, a fixed
  zone palette for the SPC zones, gray for context.
* Interactive figures (`visibgraph.interactive`) return plotly figures or write
  self-contained HTML; plotly is an optional dependency.

### Algorithms
* natural visibility: divide and conquer (Lan et al., 2015), a scan with a
  running maximum slope, and a brute-force reference;
* horizontal visibility: a monotone stack, O(N);
* limited penetrable graphs: a bounded heap of the ρ largest intermediate values;
* contiguous modularity: an exact dynamic program over all segmentations into
  contiguous blocks, O(K N²) for K segments, with configuration, span and
  spatial null models and a surrogate stopping rule.
* Every builder is checked against the definition by brute force in the tests,
  and against `ts2vg` when it is installed.

## 3. Code organisation

| Module | Contents |
|---|---|
| `visibgraph.core` | `VisibilityGraph`, edge weights, `as_series` |
| `visibgraph.construct` | builders of the visibility graph family, windows, online HVG, multiplex and image graphs |
| `visibgraph.measures` | degree statistics and exact references, fits, Hurst exponent, irreversibility, motifs, features, horizons, distances |
| `visibgraph.symbolic` | baselines, SPC zones, thresholds, quantiles, SAX, ordinal patterns |
| `visibgraph.spc` | Western Electric and Nelson rules, reference classifier, run lengths, ARL |
| `visibgraph.labelled` | label-aware features, transition networks, aggregated graphs, visibility matrices, enrichment |
| `visibgraph.segment` | window features, divergence profiles, PELT, binary segmentation, contiguous modularity, scalograms, scores |
| `visibgraph.networks` | ordinal partition networks, quantile graphs, recurrence networks |
| `visibgraph.surrogates` | surrogate series and tests |
| `visibgraph.ml` | scikit-learn transformer and rule classifier |
| `visibgraph.viz` | static visualizations (matplotlib) |
| `visibgraph.interactive` | plotly figures |
| `visibgraph.io` | conversion to and from NetworkX, igraph, ts2vg; graph files |
| `visibgraph.accessor` | the `series.vg` pandas accessor |
| `visibgraph.datasets` | the six-sigma benchmark, bundled series, generators |
