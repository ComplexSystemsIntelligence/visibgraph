> Node labels: SPC zones and other symbolizations of a series. A labelled visibility graph G=(V,E,L) attaches a symbol ell(v_k)inL to every node.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/symbolic.html

# Symbolization

Node labels: SPC zones and other symbolizations of a series.

A *labelled* visibility graph $\mathcal{G}=(\mathcal{V},\mathcal{E},\mathcal{L})$ attaches a symbol $\ell(v_k)\in\mathcal{L}$ to every node. Ferenczi, Kummer and Abonyi (2026) use the zones of a Shewhart control chart, so that the structure of the graph can be read against the run rules of statistical process control. The same machinery works with any finite alphabet: quantile bins, SAX symbols or ordinal patterns.

Baselines, SPC zones, thresholds, quantiles, SAX and ordinal patterns.

## Classes

| [`Baseline`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.Baseline.html#visibgraph.symbolic.Baseline)(mu, sigma[, method]) | Phase-I statistics of a control chart: centre line $\mu$and standard deviation $\sigma$. |
|---|---|
| [`ZoneScheme`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.ZoneScheme.html#visibgraph.symbolic.ZoneScheme)(cuts, names) | Zones of a control chart in units of $\sigma$ around $\mu$. |

## Functions

| [`estimate_baseline`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.estimate_baseline.html#visibgraph.symbolic.estimate_baseline)(y[, method, ddof]) | Estimate the Phase-I baseline $(\mu,\sigma)$of an individuals chart. |
|---|---|
| [`spc_zones`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.spc_zones.html#visibgraph.symbolic.spc_zones)(y[, baseline, mu, sigma, scheme, ...]) | SPC zone labels $\ell(v_k)=Z(y_k)$ of a series. |
| [`zone_names`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.zone_names.html#visibgraph.symbolic.zone_names)([scheme]) | Names of the zones of a scheme (`["LCL","A-",...,"UCL"]` by default). |
| [`quantile_labels`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.quantile_labels.html#visibgraph.symbolic.quantile_labels)(y[, q]) | Equiprobable labels: the empirical `q`-quantile bin of every value (codes `0..q-1`). |
| [`sax`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.sax.html#visibgraph.symbolic.sax)(y[, alphabet_size, n_segments]) | Symbolic aggregate approximation (SAX) of a series. |
| [`ordinal_patterns`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.ordinal_patterns.html#visibgraph.symbolic.ordinal_patterns)(y[, order, delay]) | Ordinal (Bandt–Pompe) pattern code of every embedding vector. |
| [`threshold_labels`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.threshold_labels.html#visibgraph.symbolic.threshold_labels)(y, thresholds) | Codes $0..m$ of the intervals cut by increasing `thresholds` (right-open). |

## Constants

| [`SPC_ZONES`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.SPC_ZONES.html#visibgraph.symbolic.SPC_ZONES) | the eight zones of Ferenczi, Kummer and Abonyi (2026), codes 0–7 |
|---|---|
