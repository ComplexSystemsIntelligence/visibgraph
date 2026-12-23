# B From the published scripts to visibgraph

> The data generator of the six-sigma study is published with the paper [ 55 ]. Table B.1 maps its functions and the concepts of the paper [ 2 ] to the package.

Source: https://complexsystemsintelligence.github.io/visibgraph/book/b-from-the-published-scripts-to.html

## Appendix B
From the published scripts to visibgraph

The data generator of the six-sigma study is published with the paper [[55]]. Table [B.1] maps its functions and the concepts of the paper [[2]] to the package. The generator is ported line by line: load_six_sigma_benchmark() draws from private generators (numpy.random.RandomState and random.Random seeded with 42) in the order of the original script, which used the global generators, and reproduces the published file generated_timeseries_WE.csv value for value. The reference detector detect_we reports the first violation in the priority order 4, 3, 2, 1 and, for each rule, the first triggering window from the left, testing the upward before the downward direction; classify_we implements exactly this behaviour, while western_electric reports all violations.

Table B.1. Functions of Data_Generation_Westrules.py and concepts of the paper, and their counterparts in visibgraph.

| Published script or concept | visibgraph |
|---|---|
| calculate_statistics(ts) | estimate_baseline(ts) (sample standard deviation, ddof=1); Baseline.limits(k) |
| sample_in_sigma_band, clamp_within_limit | internal helpers of datasets.benchmark |
| inject_rule0_control … inject_rule4 | datasets.inject_we_violation(ts, rule, mean, std, nr, pr) |
| generate_series_for_injection, generate_dataset | datasets.load_six_sigma_benchmark(n_per_class, length, seed) |
| save_dataset_to_csv | SixSigmaBenchmark.to_frame().to_csv(...) |
| detect_we(segment) | classify_we(y, baseline); all violations: western_electric(y, baseline) |
| quick_eval | WERuleClassifier with scikit-learn metrics |
| SPC zoning functionZ | spc_zones(y, baseline), SPC_ZONES |
| labelled HVGG=(V,E,D) | hvg(y, labels=..., label_names=...) |
| direction-aware WE rules | western_electric, rows with direction |
| sliding windows and structural metrics | window_features(..., features="paper", labels=...), graph_features, PAPER_FEATURES |
| state transition network | state_transition_network(labels, weighting=...) |
| zone-aggregated HVG | label_aggregated_graph, label_visibility_matrix |
| edge weight = span of visibility | G.weight("span"), G.spans() |
| mean span between labelled states and ARL | visibility_run_lengths (proposition [5.1](https://complexsystemsintelligence.github.io/visibgraph/book/05-labelled-visibility-graphs-and-statistical.html#x7-50001r1)) |
| decision tree on graph metrics and zone counts | ml.VisibilityFeatures in a scikit-learn pipeline |
