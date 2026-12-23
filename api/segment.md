> Segmentation and change detection through visibility graphs. Four complementary approaches are provided: window features (window_features()) — the sliding-window pipeline of Ferenczi, Kummer and Abonyi (2026): one graph per…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/segment.html

# Segmentation

Segmentation and change detection through visibility graphs.

Four complementary approaches are provided:

- **window features** ([`window_features()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.window_features.html#visibgraph.segment.window_features)) — the sliding-window pipeline of Ferenczi, Kummer and Abonyi (2026): one graph per window, structural measures and label occupancies as a multivariate feature series, which any change-point method can segment ([`pelt()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.pelt.html#visibgraph.segment.pelt), [`binary_segmentation()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.binary_segmentation.html#visibgraph.segment.binary_segmentation));

- **divergence profile** ([`divergence_profile()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.divergence_profile.html#visibgraph.segment.divergence_profile)) — the Jensen–Shannon divergence of the degree (or motif) distributions of the graphs just before and just after every time point; peaks mark changes of the dynamics;

- **optimal contiguous modularity** ([`modularity_segmentation()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.modularity_segmentation.html#visibgraph.segment.modularity_segmentation)) — an exact dynamic program that cuts the series into the $K$ contiguous segments that maximize the modularity of the visibility graph, for every $K$ at once; unlike community detection followed by post-processing it yields contiguous segments and a certificate of optimality;

- **multiscale view** ([`scalogram()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.scalogram.html#visibgraph.segment.scalogram)) — a window statistic over all window widths and positions, the *visibility scalogram*.

[`segmentation_scores()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.segmentation_scores.html#visibgraph.segment.segmentation_scores) evaluates a segmentation against known change points.

Window features, divergence profiles, PELT, binary segmentation, exact contiguous modularity, scalograms, scores.

## Classes

| [`ModularitySegmentation`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.ModularitySegmentation.html#visibgraph.segment.ModularitySegmentation)(boundaries, ...) | Result of [`modularity_segmentation()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.modularity_segmentation.html#visibgraph.segment.modularity_segmentation). |
|---|---|

## Functions

| [`window_features`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.window_features.html#visibgraph.segment.window_features)(y[, t, step, kind, ...]) | Structural features and label occupancies of sliding-window visibility graphs. |
|---|---|
| [`divergence_profile`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.divergence_profile.html#visibgraph.segment.divergence_profile)(y[, t, kind, ...]) | Divergence of the visibility structure before and after every time point. |
| [`pelt`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.pelt.html#visibgraph.segment.pelt)(signal[, penalty, min_size, standardize]) | Optimal segmentation with a linear penalty by PELT (Killick et al., 2012). |
| [`binary_segmentation`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.binary_segmentation.html#visibgraph.segment.binary_segmentation)(signal[, n_bkps, ...]) | Greedy binary segmentation with the squared-error cost. |
| [`modularity_segmentation`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.modularity_segmentation.html#visibgraph.segment.modularity_segmentation)(G[, n_segments, ...]) | Exact contiguous segmentation of a visibility graph by modularity. |
| [`community_segmentation`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.community_segmentation.html#visibgraph.segment.community_segmentation)(G[, method, ...]) | Segmentation by community detection, the approach of earlier VG segmentation studies. |
| [`scalogram`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.scalogram.html#visibgraph.segment.scalogram)(y[, t, widths, kind, statistic, ...]) | Visibility scalogram: a window statistic over all widths and positions. |
| [`segmentation_scores`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.segmentation_scores.html#visibgraph.segment.segmentation_scores)(true, pred, n[, margin]) | Agreement of predicted and true change points. |
| [`boundaries_to_labels`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.boundaries_to_labels.html#visibgraph.segment.boundaries_to_labels)(boundaries, n) | Segment index of each of `n` points for the given change points. |
