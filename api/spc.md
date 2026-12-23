> Run rules of statistical process control and their link to visibility. The Western Electric (WE) rules flag non-random patterns on a Shewhart chart.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/spc.html

# Run rules

Run rules of statistical process control and their link to visibility.

The Western Electric (WE) rules flag non-random patterns on a Shewhart chart. Ferenczi, Kummer and Abonyi (2026) split each of the four WE rules into an upward and a downward variant (eight checks) and read them against the structure of SPC-labelled horizontal visibility graphs. This module provides the direction-aware WE rules, the eight Nelson (1984) rules, the per-series classification used in the paper’s benchmark, and a result that ties the average run length (ARL) of a control limit to the spans of visibility edges ([`visibility_run_lengths()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.visibility_run_lengths.html#visibgraph.spc.visibility_run_lengths)).

Western Electric and Nelson rules, the reference classifier, run lengths and ARL.

## Functions

| [`western_electric`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.western_electric.html#visibgraph.spc.western_electric)(y[, baseline, mu, sigma, ...]) | Direction-aware Western Electric rules. |
|---|---|
| [`nelson_rules`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.nelson_rules.html#visibgraph.spc.nelson_rules)(y[, baseline, mu, sigma, ...]) | The eight Nelson rules (same output as [`western_electric()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.western_electric.html#visibgraph.spc.western_electric)). |
| [`classify_we`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.classify_we.html#visibgraph.spc.classify_we)(y[, baseline, mu, sigma]) | Class of a series under the WE rules with the priority 4 → 3 → 2 → 1 of the reference detector. |
| [`violation_mask`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.violation_mask.html#visibgraph.spc.violation_mask)(y[, baseline, mu, sigma, rules]) | Boolean mask of the points that belong to at least one triggering window. |
| [`run_lengths`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.run_lengths.html#visibgraph.spc.run_lengths)(y, level[, side]) | Times between consecutive exceedances of `level` (`y>=level` or `y<=level`). |
| [`visibility_run_lengths`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.visibility_run_lengths.html#visibgraph.spc.visibility_run_lengths)(G, level[, side, unit]) | Run lengths of a control limit read off the edges of a visibility graph. |
| [`arl_normal`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.arl_normal.html#visibgraph.spc.arl_normal)([k, two_sided]) | In-control ARL of a $k\sigma$ limit for independent normal data, $1/p$. |

## Constants

| [`WE_RULES`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.WE_RULES.html#visibgraph.spc.WE_RULES) | description of the four Western Electric rules (each with an up and a down variant) |
|---|---|
| [`NELSON_RULES`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.NELSON_RULES.html#visibgraph.spc.NELSON_RULES) | description of the eight Nelson rules |
