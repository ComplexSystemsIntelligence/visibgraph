> Measures of visibility graphs and what they reveal about the series. The functions fall into five groups: degree statistics — degree distributions, the exact distributions of uncorrelated series, exponential and power-law fits…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/measures.html

# Measures

Measures of visibility graphs and what they reveal about the series.

The functions fall into five groups:

- **degree statistics** — degree distributions, the exact distributions of uncorrelated series, exponential and power-law fits, the Hurst exponent;

- **time irreversibility** — divergence of the in- and out-degree distributions of the directed graph (Lacasa et al., 2012);

- **motifs** — sequential visibility-graph motifs (Iacovacci and Lacasa, 2016) with their exact probabilities for uncorrelated series;

- **global and node features** — the network measures used by Ferenczi, Kummer and Abonyi (2026) and an extended set, node tables, visibility horizons and the cut (barrier) profile;

- **distances** — dissimilarities of series through their graphs.

Degree distributions and exact references, exponential and power-law fits, Hurst exponent, irreversibility, motifs, global and node features, horizons, distances.

## Functions

| [`degree_distribution`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.degree_distribution.html#visibgraph.measures.degree_distribution)(G[, which, kmax]) | Empirical degree distribution $P(k)$. |
|---|---|
| [`hvg_iid_distribution`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.hvg_iid_distribution.html#visibgraph.measures.hvg_iid_distribution)(k) | Exact degree distribution of the HVG of an i.i.d. |
| [`dhvg_iid_distribution`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.dhvg_iid_distribution.html#visibgraph.measures.dhvg_iid_distribution)(k) | In- and out-degree distribution of the directed HVG of an i.i.d. |
| [`lphvg_iid_distribution`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.lphvg_iid_distribution.html#visibgraph.measures.lphvg_iid_distribution)(k[, rho]) | Degree distribution of the LPHVG of an i.i.d. |
| [`periodic_mean_degree`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.periodic_mean_degree.html#visibgraph.measures.periodic_mean_degree)(period) | Mean degree of the HVG of an infinite periodic series of period $T$ without repeated values in a period, $\bar k=4(1-\frac{1}{2T})$ (Núñez et al., 2012). |
| [`exponential_fit`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.exponential_fit.html#visibgraph.measures.exponential_fit)(G[, kmin, which]) | Maximum-likelihood exponent $\lambda$ of an exponential (geometric) degree tail. |
| [`power_law_fit`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.power_law_fit.html#visibgraph.measures.power_law_fit)(G[, kmin, which]) | Exponent $\gamma$ of a power-law degree tail $P(k)\propto k^{-\gamma}$. |
| [`hurst_exponent`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.hurst_exponent.html#visibgraph.measures.hurst_exponent)(y[, process, kmin]) | Hurst exponent from the power-law tail of the natural visibility graph. |
| [`irreversibility`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.irreversibility.html#visibgraph.measures.irreversibility)(G_or_y[, kind, statistic]) | Time irreversibility from the directed visibility graph. |
| [`motif_profile`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.motif_profile.html#visibgraph.measures.motif_profile)(G[, size]) | Sequential visibility-graph motif profile. |
| [`iid_motif_profile`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.iid_motif_profile.html#visibgraph.measures.iid_motif_profile)([kind, size, n_samples, ...]) | Motif probabilities of an i.i.d. |
| [`motif_names`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.motif_names.html#visibgraph.measures.motif_names)([size]) | Names of the sequential motifs of `size` nodes: the extra (non-consecutive) edges present. |
| [`graph_features`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.graph_features.html#visibgraph.measures.graph_features)(G[, features, community, ...]) | Global structural features of a visibility graph. |
| [`node_features`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.node_features.html#visibgraph.measures.node_features)(G[, betweenness]) | Node table: value, degree, in/out degree, clustering, horizons, mean span, label. |
| [`horizons`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.horizons.html#visibgraph.measures.horizons)(G[, unit]) | Visibility horizons: distance to the farthest visible neighbor in the past and in the future. |
| [`cut_profile`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.cut_profile.html#visibgraph.measures.cut_profile)(G[, normalized]) | Number of lines of sight that cross each gap between consecutive observations. |
| [`degree_entropy`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.degree_entropy.html#visibgraph.measures.degree_entropy)(G[, which, base]) | Shannon entropy of the degree distribution (bits by default). |
| [`distribution_divergence`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.distribution_divergence.html#visibgraph.measures.distribution_divergence)(p, q[, statistic, base]) | Divergence of two discrete distributions on the same support. |
| [`graph_distance`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.graph_distance.html#visibgraph.measures.graph_distance)(G1, G2[, method]) | Dissimilarity of two series through their visibility graphs. |
| [`distance_matrix`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.distance_matrix.html#visibgraph.measures.distance_matrix)(series[, kind, method]) | Pairwise [`graph_distance()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.graph_distance.html#visibgraph.measures.graph_distance) of a collection of series (rows of an array or a list). |

## Constants

| [`PAPER_FEATURES`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.PAPER_FEATURES.html#visibgraph.measures.PAPER_FEATURES) | the structural measures of Ferenczi, Kummer and Abonyi (2026) |
|---|---|
| [`EXTENDED_FEATURES`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.EXTENDED_FEATURES.html#visibgraph.measures.EXTENDED_FEATURES) | further measures computed with `features="all"` |
