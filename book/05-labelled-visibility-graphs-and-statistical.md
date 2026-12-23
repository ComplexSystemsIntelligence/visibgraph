# 5 Labelled visibility graphs and statistical process control

> This chapter develops the six-sigma approach to visibility graphs of Ferenczi, Kummer and Abonyi [ 2 ].

Source: https://complexsystemsintelligence.github.io/visibgraph/book/05-labelled-visibility-graphs-and-statistical.html

## Chapter 5
Labelled visibility graphs and statistical process control

This chapter develops the six-sigma approach to visibility graphs of Ferenczi, Kummer and Abonyi [[2]]. It recalls control charts and run rules, defines SPC-labelled visibility graphs, and builds the two aggregate networks of the paper, which a new view, the zone ladder, draws side by side. Two new results follow: an enrichment analysis that separates what the graph adds to the labels from what the labels already imply, and a proposition that turns the spans of visibility edges into run lengths of a control limit. The second half regenerates the published benchmark value for value, shows how ambiguous whole-series classification is on it, evaluates the classification study under two protocols with repeated splits, and ends with a causal monitor that watches a stream.

### 5.1 Control charts and run rules

A Shewhart chart [[18], [19]] compares each new observation of a process with limits derived from an in-control reference period (Phase I). For an individuals chart the centre line is the Phase-I mean μ and the limits are μ±3σ, with σ the Phase-I standard deviation or the average moving range divided by d2=1.128. The band between the limits is divided into zones: C within 1σ of the centre line, B between 1σ and 2σ, A between 2σ and 3σ, on either side. Points beyond a limit are the classic signal; run rules add patterns of zones that are unlikely when the process is in control. The four rules of the Western Electric handbook [[20]] are: (1) one point beyond 3σ; (2) two of three consecutive points beyond 2σ on the same side; (3) four of five consecutive points beyond 1σ on the same side; (4) eight consecutive points on the same side of the centre line. Nelson [[21]] extended the set to eight tests, adding trends (six points steadily increasing or decreasing), alternation (fourteen points alternating up and down), stratification (fifteen points within 1σ) and mixtures (eight points on both sides with none within 1σ), and lengthened the run of rule 4 to nine points.

Ferenczi et al. [[2]] split each of the four WE rules into an upward and a downward check. western_electric and nelson_rules return one row per violation with the rule, the direction and the triggering window (fig. [5.1]).

![Figure 5.1](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_02_run_rules_1.png)

Figure 5.1. A chart with three special causes (a point beyond3σ, a run above the centre line, a trend) and the Nelson rules that fire; marker area is the HVG degree.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/04_spc/plot_02_run_rules.ipynb)[Example `plot_02_run_rules.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_02_run_rules.html)

Run rules buy sensitivity with false alarms, and the false alarms of several rules add up. Figure [5.2] simulates in-control normal series with a known baseline: the share of series in which at least one WE rule fires grows quickly with the length of the series. This simple fact will matter for the benchmark in section [5.6].

![Figure 5.2](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_02_run_rules_2.png)

Figure 5.2. Share of in-control normal series (known baseline, 2000 series per length) in which each WE rule, and any rule, fires at least once.

### 5.2 SPC-labelled visibility graphs

Definition 5.1 (Labelled visibility graph [[2]]). A labelled visibility graph is a triple 𝒢=(𝒱 ,E,L) in which every node carries a label ℓ(vk)∈L from a finite alphabet. In an SPC-labelled graph the label is the zone of the observation, ℓ(vk)=Z(yk), computed with a Phase-I baseline (μ,σ) that is estimated once and then frozen.

Table 5.1. The eight SPC zones of Ferenczi, Kummer and Abonyi [[2]] and their codes.

| Zone | Interval | Code |
|---|---|---|
| LCL | y<μ−3σ | 0 |
| A− | μ−3σ≤y<μ−2σ | 1 |
| B− | μ−2σ≤y<μ−σ | 2 |
| C− | μ−σ≤y≤μ | 3 |
| C+ | μ<y<μ+σ | 4 |
| B+ | μ+σ≤y<μ+2σ | 5 |
| A+ | μ+2σ≤y<μ+3σ | 6 |
| UCL | y≥μ+3σ | 7 |

Table [5.1] lists the zones. The intervals follow the paper; the paper writes C− as μ−σ<y≤μ, which leaves the point y=μ−σ without a zone, and spc_zonesassigns it to C−. For continuous data such boundary cases have probability zero; for discretized measurements the convention is documented with the function. Run rules are read inclusively in the same way: “beyond kσ” means |y−μ|≥kσ on the given side.

Figure [5.3] reproduces the case study of the paper: a window of ten points containing a rule-2 violation. The two A+ observations become the hubs of the HVG (degree 4, against 1–3 for the other nodes) and see each other over two steps; in the zone-aggregated graph this appears as a self-loop of zone A+ with mean span 2, the signature that the paper uses to separate clustered extremes from isolated outliers and from sustained runs.

![Figure 5.3](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_01_labelled_hvg_1.png)

Figure 5.3. Case study of a rule-2 violation (benchmark series 120, samples 10–19): control chart with marker area proportional to the degree, labelled HVG with the lines of sight of the two A+points, and the zone-aggregated HVG with the A+self-visibility.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/04_spc/plot_01_labelled_hvg.ipynb)[Example `plot_01_labelled_hvg.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_01_labelled_hvg.html)

### 5.3 Aggregate networks and the zone ladder

Two networks on the alphabet summarize a labelled series [[2]].

The state transition networkGstate=(L,Estate) has an edge a→b for every pair of consecutive observations in zones a and b. With frequency weighting the weight is the number of transitions; self-loops measure persistence, the signature of runs. The paper also mentions a weighting by the hierarchical distance between zones without giving a formula; state_transition_network implements it as the frequency multiplied by |a−b|, the number of zone boundaries crossed, so that large jumps dominate and persistence gets zero weight; the third option is the transition probability of a first-order Markov chain.

The zone-aggregated visibility graph sums the visibility edges over the pairs of zones: the weight of the edge {a,b} is the number of edges (i,j) with {ℓi,ℓj}={a,b}, and the edge carries the mean, minimum and maximum span. Self-loops record self-visibility: observations of the same zone that see each other.

The zone ladder (fig. [5.4]) draws both networks in one frame of reference: the zones form a vertical ladder from LCL to UCL with node area proportional to occupancy; transitions are arcs on the left, visibility arcs on the right, coloured by mean span. Each rule leaves a recognizable trace. A rule-4 window has a heavy self-loop of C+ on the transition side; a rule-1 window has an occupied limit zone with long lines of sight to everything; rule 2 shows A+ self-visibility; rule 3 a dense B+ block.

![Figure 5.4](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_03_zone_ladders_1.png)

Figure 5.4. Zone ladders of 25-point windows: a control series and upward violations of the four WE rules. Left of each ladder: transitions (loops: persistence); right: zone-aggregated visibility (loops: number of edges and mean span).

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/04_spc/plot_03_zone_ladders.ipynb)[Example `plot_03_zone_ladders.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_03_zone_ladders.html)

### 5.4 What the graph adds: visibility enrichment

Labels and graph are functions of the same values. Part of their agreement is therefore built in: zones that are frequent in a window are linked often simply because they are frequent, and an extreme value is a hub because it is extreme. To see what the graph adds, the observed counts must be compared with what the labels alone imply. Consider the null model in which the labels are permuted at random over the nodes of the fixed graph. With na nodes of class a among N and E edges, an edge joins classes a≠b with probability 2nanb∕(N(N−1)) and two nodes of class a with probability na(na−1)∕(N(N−1)), so

| 𝔼[Cab]=E2nanbN(N−1)(a≠b),𝔼[Caa]=Ena(na−1)N(N−1), | (5.1) |
|---|---|

where Cab is the number of edges between the classes. label_enrichment reports the observed counts, the expectations eq. ([5.1]), the ratio log⁡2((Cab+12)∕(𝔼[Cab]+12)) and, on request, permutation z-scores. A positive value means that two zones see each other more often than their frequencies explain.

Figure [5.5] averages the enrichment over 300 benchmark windows per class. Rule-2 windows show strong A+–A+ over-visibility; rule-3 windows an over-visible B+ block; rule-4 windows a positive C+ block; control windows are nearly neutral. In the single rule-2 window of the parameter study, the permutation z-scores rank A+–A+ (z=2.10) and B+–A+ (z=2.03) first. The enrichment is thus a direct, quantitative form of the paper’s observation that rule violations leave signatures in the labelled graph, freed from the trivial part of the correspondence.

![Figure 5.5](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_04_label_enrichment_1.png)

Figure 5.5. Mean log⁡2enrichment of visibility between zones (C−to A+shown) in 20-point event windows, 300 windows per class.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/04_spc/plot_04_label_enrichment.ipynb)[Example `plot_04_label_enrichment.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_04_label_enrichment.html)

### 5.5 Visibility and the average run length

The paper interprets the mean span of the visibility edges between labelled states as an estimate of the average run length (ARL). The following proposition makes the statement precise for a control limit.

Proposition 5.1 (Run lengths from visibility spans). Let u be a level and let i<j be consecutive exceedances, yi≥u, yj≥u and yk<u for i<k<j. Then i and j are adjacent in the HVG and in the NVG. Consequently the times between successive alarms of the limit u are exactly the spans of the visibility edges that join consecutive exceedances, and their mean is the empirical ARL of the limit.

Proof.For i<k<j, yk<u≤min(yi,yj), which is the horizontal criterion eq. ([2.2](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#x4-14006r2)). The HVG is a subgraph of the NVG (proposition [2.1](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#x4-15001r1)). □

For a lower limit the same holds in the bottom graph. visibility_run_lengths reads the run lengths off the edges, and the test suite checks that they coincide with those computed directly from the series. For in-control normal data the one-sided ARL of the 3σ limit is 1∕(1−Φ(3))=740.8 (370.4 for both limits together [[19]]); fig. [5.6] reproduces it from the HVG of 5⋅105 observations, together with the geometric distribution of the run lengths and the ARL of lower limits.

![Figure 5.6](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_05_run_lengths_1.png)

Figure 5.6. Left: run lengths of the upper3σlimit read off the HVG of5⋅105normal values, against the geometric law. Right: one-sided ARL against the limit, mean HVG span (dots) and1∕(1−Φ(k))(line).

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/04_spc/plot_05_run_lengths.ipynb)[Example `plot_05_run_lengths.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_05_run_lengths.html)

### 5.6 The six-sigma benchmark

The benchmark of the paper [[2], [55]] consists of 5000 series of 100 standard normal values. For every series the Phase-I statistics (mean, sample standard deviation) are computed and frozen; then either nothing is injected (control, 1000 series) or exactly one WE violation of rule 1–4, upward or downward with equal probability (1000 series per rule). A rule-1 point is pushed 0.05–0.8σ beyond a limit; for rules 2–4 the injected values are kept below 2.9σ so that they do not also trigger rule 1. The ground truth is the injector, not a detector. load_six_sigma_benchmark ports the published generator line by line and draws from private NumPy and Python generators in the order of the original, so that with the default arguments it reproduces the published file value for value (the test suite compares it with reference values).

![Figure 5.7](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_06_benchmark_1.png)

Figure 5.7. One series of every class of the benchmark on its frozen zones; injected points in vermilion.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/04_spc/plot_06_benchmark.ipynb)[Example `plot_06_benchmark.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_06_benchmark.html)

A series of 100 in-control points, however, contains run-rule violations by chance (fig. [5.2]). The deterministic rule engine of the reference code, which reports the first violation in the priority order 4, 3, 2, 1, assigns only 373 of the 1000 control series to the control class: 627 contain at least one WE violation that nobody injected. Conversely, many injected series also contain a natural violation of a higher-priority rule. Figure [5.8] shows the result: the engine agrees with the injected class in 54.6% of the series. The whole-series task is intrinsically ambiguous, and no detector can resolve the ambiguity, because the competing violations are real.

![Figure 5.8](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_06_benchmark_2.png)

Figure 5.8. Classes assigned by the WE rule engine (frozen baselines) against the injected classes.

### 5.7 The classification study revisited

The paper trains a decision tree [[56]] on the eight structural measures of labelled HVGs (section [4.4](https://complexsystemsintelligence.github.io/visibgraph/book/04-measuring-visibility-graphs.html#global-and-node-features)) and the zone counts, and reports an overall accuracy of about 85%, with rule 1 the easiest class and confusions between rules 2–3 and 3–4. The split ratio, the tree depth and the definition of the windows (features from the current window, labels from a future horizon) are not specified in enough detail to repeat the experiment exactly. We therefore evaluate two protocols that bracket the possibilities, on five classes (rules 0–4, directions pooled), with stratified 70/30 splits repeated with five seeds, a decision tree with default settings and a random forest [[57]] of 200 trees:

- whole series: the HVG of all 100 points of every series;
- event windows: one window of 10 points per series that contains the injected pattern (a random window for control series), as in the case study.

Six feature sets are compared: the structural measures alone, the zone counts alone, both (the set of the paper), and the label-aware representations of label_features — counts plus zone-aggregated visibility counts (36 zone pairs), counts plus transition counts (64 ordered pairs), and all together.

Table 5.2. Test accuracy (mean±standard deviation over five splits) on the regenerated benchmark, five classes. Chance level is 0.20; the WE rule engine reaches 0.546 on whole series.

|  | whole series | event windows (10 points) |
|---|---|---|
| Feature set | tree | forest | tree | forest |
| structure (paper) | 0.205±0.012 | 0.209±0.008 | 0.226±0.012 | 0.233±0.013 |
| zone counts | 0.451±0.015 | 0.531±0.007 | 0.786±0.007 | 0.800±0.006 |
| structure + counts (paper) | 0.407±0.008 | 0.505±0.010 | 0.754±0.008 | 0.817±0.007 |
| counts + zone visibility | 0.425±0.004 | 0.557±0.012 | 0.802±0.006 | 0.850±0.008 |
| counts + transitions | 0.433±0.021 | 0.554±0.010 | 0.776±0.009 | 0.858±0.006 |
| all | 0.445±0.019 | 0.566±0.017 | 0.794±0.012 | 0.866±0.007 |

Table [5.2] and fig. [5.9] summarize the results; four conclusions follow.

1.
The unlabelled structure carries almost no information about the rule class. The eight structural measures alone stay at chance level under both protocols. This is expected: the injections preserve the order structure of the window to a large extent, and the HVG sees only order.

2.
The labels carry most of the information. Zone counts alone reach 0.80 in event windows; adding the structural measures helps the forest slightly (0.82) and hurts the single tree.

3.
Label-aware graph representations add real information. Counting visibility edges between zones — the zone-aggregated HVG of the paper — raises the forest from 0.80 to 0.85, transitions to 0.86, both to 0.87. In this sense the visibility structure does encode SPC information beyond the labels, but in its labelled, aggregated form rather than through global network measures.

4.
The protocol dominates. The accuracy of about 85% reported in the paper is reached only with short event windows; on whole series, where natural violations compete with the injected one, every method stays between 0.4 and 0.57, close to the rule engine. The window width study confirms the trend: with label-aware features and a forest the accuracy falls from 0.91 at 8 points to 0.86 at 10, 0.79 at 15, 0.75 at 20 and 0.68 at 30 points.

![Figure 5.9](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_07_reproduction_1.png)

Figure 5.9. Test accuracy of decision trees and random forests for six feature sets under the two protocols (mean and standard deviation over five splits); dashed: WE rule engine on whole series; dotted: chance.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/04_spc/plot_07_reproduction.ipynb)[Example `plot_07_reproduction.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_07_reproduction.html)

![Figure 5.10](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_07_reproduction_2.png)

Figure 5.10. Event windows, all features, random forest: confusion matrix on a test split and the twelve most important features.

The confusion matrix of the best model (fig. [5.10]) agrees with the paper’s qualitative findings: rule 1 is recognized almost perfectly, the remaining confusions are between neighbouring rules and with the control class. The most important features are the occupancies of the limit and A zones and visibility counts such as A+–A+ and C−–C−, the signatures of rules 2 and 4.

### 5.8 Monitoring a stream

A classifier trained on labelled windows can watch a stream causally. In fig. [5.11] a random forest learns the label-aware features of 10-point event windows (600 series per class) and scans a new in-control stream of 2000 points into which eight violations were injected with the benchmark’s own injector. The HVG of the stream is built once and every window graph is cut out of it (proposition [2.2](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#x4-15009r2)). With an alarm threshold of 0.5 on the probability of “any rule” all eight violations are flagged, at the price of 315 alarming windows outside the injected stretches (of 1894); a threshold of 0.9 flags seven of eight with 117 such windows. The WE rule engine raises 34 alarm episodes on the same stream and hits all eight injections. Neither the rule engine nor the learned monitor can avoid the alarms caused by natural violations; the learned monitor ranks windows by a probability and thereby offers a tunable trade-off.

![Figure 5.11](https://complexsystemsintelligence.github.io/visibgraph/book/figures/04_spc/plot_08_monitoring_1.png)

Figure 5.11. A stream with eight injected violations (vermilion), the alarms of the WE rule engine (black bars) and the probability of “any rule” estimated from 10-point labelled HVG windows.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/04_spc/plot_08_monitoring.ipynb)[Example `plot_08_monitoring.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_08_monitoring.html)

In a nutshell: Labelled visibility graphs and SPC

- Labelled HVG: nodes carry SPC zones from a frozen Phase-I baseline; direction-aware WE and Nelson rules.
- Aggregates: state transition network and zone-aggregated HVG, drawn together as a zone ladder.
- Enrichment: observed versus exactly expected visibility between zones under relabelling — what the graph adds.
- Run lengths: consecutive exceedances always see each other; edge spans give the ARL of a limit.
- Benchmark: regenerated value for value; 627 of 1000 control series contain natural violations.
- Classification: structure alone is at chance; labels and label-aware visibility reach 0.87 in event windows; whole series stay below 0.57.

### 5.9 Using it in visibgraph

Baselines are Baseline objects (estimate_baseline with the sample standard deviation, the moving range or a robust estimate); spc_zones returns the codes of table [5.1], and every builder accepts labels and label_names. The labelled analyses are in visibgraph.labelled, the rules and run lengths in visibgraph.spc, the benchmark in visibgraph.datasets, and the transformer VisibilityFeatures(labels="spc", label_features=...) and the classifier WERuleClassifier in visibgraph.ml.

```
bench = vg.datasets.load_six_sigma_benchmark(n_per_class=60)
i, (s, e) = 120, (10, 20)                         # rule 2 upward, injected at sample 14
base = bench.baseline(i)                          # frozen Phase-I statistics of the series
y = bench.X[i, s:e]
zones = vg.spc_zones(y, base)
G = vg.hvg(y, labels=zones, label_names=vg.SPC_ZONES.names)
print([G.label_of(k) for k in range(G.n_nodes)])
print("degrees:", G.degree())
print(vg.label_visibility_matrix(G, statistic="count").loc[["C+", "B+", "A+"], ["C+", "B+", "A+"]])
print(vg.label_visibility_matrix(G, statistic="mean_span").loc["A+", "A+"], "= span of the A+ self-visibility")

```

```
bench = vg.datasets.load_six_sigma_benchmark()
Z = bench.zones()
Xw, Zw, _ = bench.windows(width=10, random_state=0)
names = list(vg.SPC_ZONES.names)


def features(X, Z):
    rows = 
    for x, z in zip(X, Z):
        G = vg.hvg(x, labels=z, label_names=names)
        rows.append({**vg.graph_features(G, "paper"), **vg.labelled.label_features(G)})
    return pd.DataFrame(rows).fillna(0.0)


data = {"whole series": features(bench.X, Z), "event windows": features(Xw, Zw)}
y = bench.rule.astype(str)

```
