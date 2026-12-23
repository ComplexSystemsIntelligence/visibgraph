# A API reference

> This appendix lists every public class and function of visibgraph, module by module, with the first sentence of its docstring.

Source: https://complexsystemsintelligence.github.io/visibgraph/book/a-api-reference.html

## Appendix A
API reference

This appendix lists every public class and function of visibgraph, module by module, with the first sentence of its docstring. The lists are generated from the __all__ attribute of each module by book/build_api_appendix.py, so they are complete by construction; the full signatures, parameters, and attributes are in the online documentation and in the docstrings (help(visibgraph.modularity_segmentation)). The conventions of the API are described in section [2.6](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#using-it-in-visibgraph), the notation of the docstrings in table [2.1](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#notation-used-in-the-book-the-docstrings-and-the-code).

### A.1 visibgraph: Top-level functions and classes



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| EDGE_WEIGHTS | constant | Names of the geometric edge weights |
| SPC_ZONES | constant | The eight SPC zones of Ferenczi, Kummer and Abonyi (2026) |
| Baseline | class | Phase-I statistics of a control chart: centre lineμand standard deviationσ |
| FieldVisibilityGraph | class | Visibility graph of a 2-D field; nodes are pixels in row-major order |
| MultiplexVisibilityGraph | class | Layers of visibility graphs on a common time axis |
| OnlineHVG | class | Horizontal visibility graph grown one observation at a time |
| VisibilityGraph | class | Visibility graph of a (univariate) series |
| __version__ | constant | Version of the package |
| bottom_visibility_graph | function | Visibility graph seen from below: the graph of−ydrawn ony |
| classify_we | function | Class of a series under the WE rules with the priority 4→3→2→1 of the reference detector |
| cut_profile | function | Number of lines of sight that cross each gap between consecutive observations |
| degree_distribution | function | Empirical degree distributionP(k) |
| difference_visibility_graph | function | Difference visibility graph: edges of the NVG that are not in the HVG |
| divergence_profile | function | Divergence of the visibility structure before and after every time point |
| dual_perspective_visibility_graph | function | Union of the top and bottom visibility graphs |
| estimate_baseline | function | Estimate the Phase-I baseline(μ,σ)of an individuals chart |
| exponential_fit | function | Maximum-likelihood exponentλof an exponential (geometric) degree tail |
| graph_features | function | Global structural features of a visibility graph |
| horizons | function | Visibility horizons: distance to the farthest visible neighbor in the past and in the future |
| horizontal_visibility_graph | function | Horizontal visibility graph (HVG) of a series |
| hurst_exponent | function | Hurst exponent from the power-law tail of the natural visibility graph |
| hvg | function | Horizontal visibility graph (HVG) of a series |
| image_visibility_graph | function | Visibility graph of a two-dimensional field or gray-scale image |
| irreversibility | function | Time irreversibility from the directed visibility graph |
| label_aggregated_graph | function | Aggregate the visibility edges over label classes (zone-aggregated graph) |
| label_enrichment | function | Over- and under-representation of visibility between label classes |
| label_visibility_matrix | function | Matrix of visibility statistics between label classes |
| limited_penetrable_hvg | function | Limited penetrable horizontal visibility graph (LPHVG) |
| limited_penetrable_visibility_graph | function | Limited penetrable (natural) visibility graph (LPVG) |
| lphvg | function | Limited penetrable horizontal visibility graph (LPHVG) |
| lpvg | function | Limited penetrable (natural) visibility graph (LPVG) |
| modularity_segmentation | function | Exact contiguous segmentation of a visibility graph by modularity |
| motif_profile | function | Sequential visibility-graph motif profile |
| multiplex_visibility_graph | function | Multiplex visibility graph of a multivariate series |
| natural_visibility_graph | function | Natural visibility graph (NVG) of a series |
| nelson_rules | function | The eight Nelson rules (same output as western_electric) |
| node_features | function | Node table: value, degree, in/out degree, clustering, horizons, mean span, label |
| nvg | function | Natural visibility graph (NVG) of a series |
| parametric_visibility_graph | function | Parametric natural visibility graph PNVG(α) |
| pelt | function | Optimal segmentation with a linear penalty by PELT (Killick et al., 2012) |
| pnvg | function | Parametric natural visibility graph PNVG(α) |
| power_law_fit | function | Exponentγof a power-law degree tailP(k)∝k−γ |
| scalogram | function | Visibility scalogram: a window statistic over all widths and positions |
| segmentation_scores | function | Agreement of predicted and true change points |
| sliding_windows | function | Start and stop indices of windows of width observations, moved by step |
| spc_zones | function | SPC zone labelsℓ(vk)=Z(yk)of a series |
| state_transition_network | function | State transition network of a label sequence |
| surrogate_test | function | Rank test of a statistic against surrogate data |
| visibility_graph | function | Build a visibility graph of any kind by name |
| visibility_run_lengths | function | Run lengths of a control limit read off the edges of a visibility graph |
| western_electric | function | Direction-aware Western Electric rules |
| window_features | function | Structural features and label occupancies of sliding-window visibility graphs |
| window_graphs | function | Yield (start, stop, G_window) for sliding windows of the series |
|  |

### A.2 visibgraph.construct: Builders of visibility graphs



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| KINDS | constant | Builders accepted by visibility_graph, by name |
| FieldVisibilityGraph | class | Visibility graph of a 2-D field; nodes are pixels in row-major order |
| MultiplexVisibilityGraph | class | Layers of visibility graphs on a common time axis |
| OnlineHVG | class | Horizontal visibility graph grown one observation at a time |
| bottom_visibility_graph | function | Visibility graph seen from below: the graph of−ydrawn ony |
| difference_visibility_graph | function | Difference visibility graph: edges of the NVG that are not in the HVG |
| dual_perspective_visibility_graph | function | Union of the top and bottom visibility graphs |
| horizontal_visibility_graph | function | Horizontal visibility graph (HVG) of a series |
| hvg | function | Horizontal visibility graph (HVG) of a series |
| hvg_edges | function | Edges of the HVG of y ((E, 2) array,i<j) by the stack algorithm |
| image_visibility_graph | function | Visibility graph of a two-dimensional field or gray-scale image |
| limited_penetrable_hvg | function | Limited penetrable horizontal visibility graph (LPHVG) |
| limited_penetrable_visibility_graph | function | Limited penetrable (natural) visibility graph (LPVG) |
| lphvg | function | Limited penetrable horizontal visibility graph (LPHVG) |
| lpvg | function | Limited penetrable (natural) visibility graph (LPVG) |
| multiplex_visibility_graph | function | Multiplex visibility graph of a multivariate series |
| natural_visibility_graph | function | Natural visibility graph (NVG) of a series |
| nvg | function | Natural visibility graph (NVG) of a series |
| parametric_visibility_graph | function | Parametric natural visibility graph PNVG(α) |
| pnvg | function | Parametric natural visibility graph PNVG(α) |
| sliding_windows | function | Start and stop indices of windows of width observations, moved by step |
| visibility_graph | function | Build a visibility graph of any kind by name |
| window_graphs | function | Yield (start, stop, G_window) for sliding windows of the series |
|  |

### A.3 visibgraph.measures: Measures



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| degree_distribution | function | Empirical degree distributionP(k) |
| hvg_iid_distribution | function | Exact degree distribution of the HVG of an i.i.d |
| dhvg_iid_distribution | function | In- and out-degree distribution of the directed HVG of an i.i.d |
| lphvg_iid_distribution | function | Degree distribution of the LPHVG of an i.i.d |
| periodic_mean_degree | function | Mean degree of the HVG of an infinite periodic series of periodTwithout repeated values in a period,k¯=4(1−12T)(Núñez et |
| exponential_fit | function | Maximum-likelihood exponentλof an exponential (geometric) degree tail |
| power_law_fit | function | Exponentγof a power-law degree tailP(k)∝k−γ |
| hurst_exponent | function | Hurst exponent from the power-law tail of the natural visibility graph |
| irreversibility | function | Time irreversibility from the directed visibility graph |
| motif_profile | function | Sequential visibility-graph motif profile |
| iid_motif_profile | function | Motif probabilities of an i.i.d |
| motif_names | function | Names of the sequential motifs of size nodes: the extra (non-consecutive) edges present |
| graph_features | function | Global structural features of a visibility graph |
| PAPER_FEATURES | constant | The eight structural features of Ferenczi, Kummer and Abonyi (2026) |
| EXTENDED_FEATURES | constant | Further structural features |
| node_features | function | Node table: value, degree, in/out degree, clustering, horizons, mean span, label |
| horizons | function | Visibility horizons: distance to the farthest visible neighbor in the past and in the future |
| cut_profile | function | Number of lines of sight that cross each gap between consecutive observations |
| degree_entropy | function | Shannon entropy of the degree distribution (bits by default) |
| distribution_divergence | function | Divergence of two discrete distributions on the same support |
| graph_distance | function | Dissimilarity of two series through their visibility graphs |
| distance_matrix | function | Pairwise graph_distance of a collection of series (rows of an array or a list) |
|  |

### A.4 visibgraph.symbolic: Labels, baselines and SPC zones



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| Baseline | class | Phase-I statistics of a control chart: centre lineμand standard deviationσ |
| estimate_baseline | function | Estimate the Phase-I baseline(μ,σ)of an individuals chart |
| ZoneScheme | class | Zones of a control chart in units ofσaroundμ |
| SPC_ZONES | constant | The eight SPC zones of Ferenczi, Kummer and Abonyi (2026) |
| spc_zones | function | SPC zone labelsℓ(vk)=Z(yk)of a series |
| zone_names | function | Names of the zones of a scheme (["LCL", "A-", ..., "UCL"] by default) |
| quantile_labels | function | Equiprobable labels: the empirical q-quantile bin of every value (codes 0..q-1) |
| sax | function | Symbolic aggregate approximation (SAX) of a series |
| ordinal_patterns | function | Ordinal (Bandt–Pompe) pattern code of every embedding vector |
| threshold_labels | function | Codes0..mof the intervals cut by increasing thresholds (right-open) |
|  |

### A.5 visibgraph.spc: Run rules and run lengths



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| WE_RULES | constant | Descriptions of the four Western Electric rules |
| NELSON_RULES | constant | Descriptions of the eight Nelson rules |
| western_electric | function | Direction-aware Western Electric rules |
| nelson_rules | function | The eight Nelson rules (same output as western_electric) |
| classify_we | function | Class of a series under the WE rules with the priority 4→3→2→1 of the reference detector |
| violation_mask | function | Boolean mask of the points that belong to at least one triggering window |
| run_lengths | function | Times between consecutive exceedances of level (y >= level or y <= level) |
| visibility_run_lengths | function | Run lengths of a control limit read off the edges of a visibility graph |
| arl_normal | function | In-control ARL of akσlimit for independent normal data,1∕p |
|  |

### A.6 visibgraph.labelled: Labelled graphs



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| label_features | function | Label-aware features of a labelled visibility graph |
| state_transition_network | function | State transition network of a label sequence |
| transition_matrix | function | Counts (or row-normalized probabilities) of transitions between consecutive labels |
| label_aggregated_graph | function | Aggregate the visibility edges over label classes (zone-aggregated graph) |
| label_visibility_matrix | function | Matrix of visibility statistics between label classes |
| label_enrichment | function | Over- and under-representation of visibility between label classes |
|  |

### A.7 visibgraph.segment: Segmentation and change detection



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| window_features | function | Structural features and label occupancies of sliding-window visibility graphs |
| divergence_profile | function | Divergence of the visibility structure before and after every time point |
| pelt | function | Optimal segmentation with a linear penalty by PELT (Killick et al., 2012) |
| binary_segmentation | function | Greedy binary segmentation with the squared-error cost |
| modularity_segmentation | function | Exact contiguous segmentation of a visibility graph by modularity |
| ModularitySegmentation | class | Result of modularity_segmentation |
| community_segmentation | function | Segmentation by community detection, the approach of earlier VG segmentation studies |
| scalogram | function | Visibility scalogram: a window statistic over all widths and positions |
| segmentation_scores | function | Agreement of predicted and true change points |
| boundaries_to_labels | function | Segment index of each of n points for the given change points |
|  |

### A.8 visibgraph.surrogates: Surrogate data and tests



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| surrogate | function | One surrogate series of the given method |
| shuffle_surrogate | function | Random permutation of the values |
| phase_surrogate | function | Fourier surrogate: the amplitudes of the spectrum kept, the phases randomized |
| iaaft_surrogate | function | Iterative amplitude-adjusted Fourier transform surrogate (Schreiber and Schmitz, 1996) |
| block_surrogate | function | Concatenation of randomly chosen blocks (moving block bootstrap), same length |
| surrogate_test | function | Rank test of a statistic against surrogate data |
| SurrogateTest | class | Result of surrogate_test |
|  |

### A.9 visibgraph.networks: Other series-to-network mappings



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| ordinal_partition_network | function | Ordinal partition (transition) network |
| quantile_graph | function | Quantile graph: Markov transition network between the q quantile bins |
| quantile_graph_walk | function | Inverse map: a series generated by a random walk on a quantile graph |
| recurrence_network | function | Epsilon-recurrence network of the delay-embedded series |
| delay_embedding | function | Delay vectors(yt,yt+τ,…,yt+(m−1)τ), shape(N−(m−1)τ,m) |
|  |

### A.10 visibgraph.ml: scikit-learn transformers



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| VisibilityFeatures | class | Visibility-graph features of a collection of series (scikit-learn transformer) |
| WERuleClassifier | class | Western Electric rule engine as a scikit-learn classifier |
| rule_label | function | Class label of a WE rule violation: "0" for control, else e.g. "2up" |
|  |

### A.11 visibgraph.viz: Static visualizations



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| BRAND | constant | Pannon blue of the figures (#285780) |
| CATEGORICAL | constant | Categorical palette of the figures |
| OKABE_ITO | constant | The Okabe–Ito color-blind-safe palette |
| ZONE_COLORS | constant | Colors of the eight SPC zones |
| plot_adjacency | function | Visibility matrix: a dot at(ti,tj)and(tj,ti)for every edge |
| plot_arcs | function | Arc diagram: nodes on the time axis, every edge an arc whose height grows with its span |
| plot_barriers | function | Series and its visibility barrier profile (lines of sight crossing every gap) |
| plot_control_chart | function | Shewhart individuals chart with SPC zones, zone-coloured points and rule violations |
| plot_dashboard | function | Six-panel summary: sight lines, arcs, visibility matrix, degree distribution, motifs, horizons |
| plot_degree_distribution | function | Degree distributions on a semi-logarithmic scale, with the i.i.d |
| plot_degree_image | function | A field and its degree image side by side |
| plot_divergence | function | Divergence profile with detected (vermilion) and true (dashed) change points |
| plot_feature_timeline | function | Heatmap of standardized window features over time (rows = features) |
| plot_graph | function | Draw the visibility graph as a network |
| plot_horizon | function | Visibility horizon chart: how far every observation sees |
| plot_label_matrix | function | Heatmap of visibility between label classes |
| plot_modularity_profile | function | Best contiguous modularityQK∗against the number of segmentsK |
| plot_motif_profile | function | Sequential motif profiles as grouped bars, with the exact i.i.d |
| plot_multiplex | function | Stacked arc diagrams of the layers and the interlayer mutual information matrix |
| plot_network | function | Draw a small weighted NetworkX graph (layer graph, transition network, ordinal partition network) |
| plot_scalogram | function | Visibility scalogram (scalogram): widths on a log axis, time horizontal |
| plot_segmentation | function | Series with the segments shaded in alternating colours; true change points dashed |
| plot_visibility | function | The series with its lines of sight |
| plot_zone_ladder | function | Zone ladder: label classes stacked in their natural order, visibility and transitions as arcs |
|  |

### A.12 visibgraph.interactive: Interactive figures



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| plotly_visibility | function | Series with lines of sight; hovering a point shows its degree, label and horizons |
| plotly_arcs | function | Interactive arc diagram (arcs above the time axis, height ~ square root of the span) |
| write_html | function | Write a plotly figure as a self-contained HTML file; returns the path |
|  |

### A.13 visibgraph.io: Import and export



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| to_networkx | function | NetworkX graph of a visibility graph (see to_networkx) |
| from_networkx | function | Rebuild a VisibilityGraph from a NetworkX graph written by to_networkx |
| to_igraph | function | igraph Graph with vertex attributes time, value (and label) and edge weights |
| from_igraph | function | Rebuild a VisibilityGraph from an igraph graph made by to_igraph |
| from_ts2vg | function | Convert a graph built with the ts2vg package (NaturalVG, HorizontalVG) |
| to_frames | function | Node and edge tables (see node_frame, edge_frame) |
| write_graph | function | Write a graph; the format follows the extension (or fmt) |
| read_graph | function | Read a graph written by write_graph |
|  |

### A.14 visibgraph.datasets: Data sets



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| TEP_FAULTS | constant | Tennessee Eastman faults shipped with the package |
| SixSigmaBenchmark | class | Container of the benchmark |
| ar1 | function | First-order autoregressive processyt=ϕyt−1+𝜀t |
| control_chart_patterns | function | Six classic control chart patterns: normal, cyclic, increasing and decreasing trend, upward and downward shift |
| fbm | function | Fractional Brownian motion: cumulative sum of fgn (starting at 0) |
| fgn | function | Fractional Gaussian noise with Hurst exponentH, exact by circulant embedding (Davies–Harte) |
| henon_map | function | xcomponent of the Hénon mapxt+1=1−axt2+yt,yt+1=bxt |
| inject_shift | function | Add a step of size from start (for length samples, or to the end) |
| inject_we_violation | function | Inject one Western Electric violation as in the published generator |
| load_lynx | function | Annual Canadian lynx trappings, 1821–1934 (Campbell and Walker, 1977; R datasets) |
| load_nile | function | Annual flow of the Nile at Aswan, 1871–1970 (10^8 m^3), with a change point near 1898 |
| load_six_sigma_benchmark | function | Regenerate the benchmark of Ferenczi, Kummer and Abonyi (2026) |
| load_sunspots | function | Yearly sunspot numbers, 1700–1988 (Tong, 1996; R datasets) |
| load_tep | function | Tennessee Eastman process data (Downs and Vogel, 1993; Braatz data sets) |
| logistic_map | function | Logistic mapxt+1=rxt(1−xt)(fully chaotic atr=4) |
| lorenz | function | One component of the Lorenz system integrated by fourth-order Runge–Kutta with step dt |
| periodic | function | A random pattern of period distinct values repeated, plus optional Gaussian noise |
| regime_switching | function | Concatenation of segments with different dynamics; returns the series and the true change points |
| white_noise | function | Independent, identically distributed values: "normal", "uniform", "exponential" or "cauchy" |
|  |
