# 4 Measuring visibility graphs

> A visibility graph becomes useful through the numbers computed from it. This chapter collects the measures implemented in visibgraph and states what each one reveals about the series: the degree distribution and its exponents…

Source: https://complexsystemsintelligence.github.io/visibgraph/book/04-measuring-visibility-graphs.html

## Chapter 4
Measuring visibility graphs

A visibility graph becomes useful through the numbers computed from it. This chapter collects the measures implemented in visibgraph and states what each one reveals about the series: the degree distribution and its exponents, including a pitfall in the estimation of the tail exponent; the Hurst exponent from the natural graph; time irreversibility; sequential motifs with their exact probabilities; the global and node features used in the six-sigma study and beyond; visibility horizons and the barrier profile; distances between series. The last section turns the measures into statistical tests with surrogate data.

### 4.1 Degree statistics

The degree ki of a node is the number of observations visible from it. Its distribution P(k) is the most studied property of visibility graphs. For the HVG of uncorrelated data it is the geometric law eq. ([2.4](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#x4-16003r4)), a straight line of slope −ln⁡(3∕2) on a semi-logarithmic plot. Luque et al. [[9]] and Lacasa and Toral [[11]] observed that the HVGs of other processes also have exponential tails, P(k)∝e−λk, and that the exponent orders them: correlated stochastic processes have λ>ln⁡(3∕2) — their large values come in clusters that block each other — while low-dimensional chaotic processes have λ<ln⁡(3∕2).

Estimating the tail exponent. For a geometric tail on k≥kmin the maximum-likelihood estimate is

| λ^=ln⁡(1+1k¯≥kmin−kmin),se(λ^)≈1−qqntail ,q=e−λ^, | (4.1) |
|---|---|

where k¯≥kmin is the mean of the ntail degrees in the tail; the standard error treats the degrees as independent and is therefore optimistic. The choice of kmin is not a detail.

Proposition 4.1 (A pitfall). For the HVG of any aperiodic series the geometric fit of the whole distribution, kmin=2, converges to λ^=ln⁡(3∕2), whatever the dynamics.

Proof.With kmin=2, eq. ([4.1]) depends on the data only through the mean degree, λ^=ln⁡(1+1∕(k¯−2)), and k¯→4 for every aperiodic series (section [2.4](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#exact-results)). □

The tail has to be fitted above the bulk of the distribution. exponential_fit uses by default the degrees above the median; fig. [4.1] shows the estimates of five processes against kmin. All curves meet at ln⁡(3∕2) for kmin=2 and separate above: with the default cut-off the estimates are 0.404 for white noise, 0.546 for an AR(1) process with coefficient 0.8, 0.436 for fractional Gaussian noise with H=0.8, and 0.288 and 0.342 for the logistic and Hénon maps [[42], [43]]. Anti-correlated processes can also give values below ln⁡(3∕2) at small kmin, so a low exponent alone is no proof of chaos; the surrogate tests of section [4.6] are the safeguard.

![Figure 4.1](https://complexsystemsintelligence.github.io/visibgraph/book/figures/03_measures/plot_01_chaos_vs_noise_1.png)

Figure 4.1. Left: HVG degree distributions of five processes (5⋅104values each) with the fitted tail exponents. Right: the estimate against the start of the fitted tail; atkmin=2all estimates coincide with ln⁡(3∕2)(proposition [4.1]).

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/03_measures/plot_01_chaos_vs_noise.ipynb)[Example `plot_01_chaos_vs_noise.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/03_measures/plot_01_chaos_vs_noise.html)

Power-law tails and the Hurst exponent. Fractional Brownian motion [[44]] maps to a scale-free natural visibility graph. Lacasa et al. [[12]] found the linear relation γ=3−2H between the exponent of P(k)∝k−γ and the Hurst exponent (and γ=5−2H for fractional Gaussian noise). power_law_fit estimates γ by the discrete maximum-likelihood approximation γ^=1+n[∑iln⁡(ki∕(kmin−12))]−1 with kmin fixed or chosen by the Kolmogorov–Smirnov criterion [[45]]; hurst_exponent inverts the relation. The calibration in fig. [4.2], on series of 104 points simulated exactly by circulant embedding [[46]], shows that the estimate orders the series correctly but is biased downwards — from 0.45 at H=0.5 to 0.80 at H=0.9 with kmin=10 — and depends on the cut-off. It is a comparative rather than an absolute estimator.

![Figure 4.2](https://complexsystemsintelligence.github.io/visibgraph/book/figures/03_measures/plot_02_hurst_1.png)

Figure 4.2. Calibration of the NVG Hurst estimate on simulated fractional Brownian motion (N=104, five series per value, tail from k=10); dashed: identity.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/03_measures/plot_02_hurst.ipynb)[Example `plot_02_hurst.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/03_measures/plot_02_hurst.html)

### 4.2 Time irreversibility

A stationary process is reversible if the joint distributions of (yt,…,yt+n) and (yt+n,…,yt) coincide for all n; Gaussian linear processes are reversible, dissipative chaos is not. Lacasa et al. [[13]] proposed the Kullback–Leibler divergence between the out-degree and in-degree distributions of the directed HVG,

| D=∑kPout(k)log⁡Pout(k)Pin(k), | (4.2) |
|---|---|

which vanishes for reversible processes. irreversibility computes eq. ([4.2]) over the common support of the two empirical distributions, or the Jensen–Shannon divergence, which is always finite and symmetric. In fig. [4.3] the logistic and Hénon maps have divergences two orders of magnitude above those of IAAFT surrogates and are significant at the smallest attainable level (p=0.025 with 39 surrogates); white noise, AR(1) and fractional Gaussian noise are not. The Lorenz x component sampled with step 0.05 is not significantly irreversible at this length — the directed HVG measures the asymmetry of the sampled series, which depends on the sampling. Refinements of the measure, such as the degree-vector method of Mori, Liu and Chen [[47]], address classes of irreversible series that the degree distributions miss.

![Figure 4.3](https://complexsystemsintelligence.github.io/visibgraph/book/figures/03_measures/plot_03_irreversibility_1.png)

Figure 4.3. Irreversibility eq. ([4.2]) of six processes (4000 values) against 39 IAAFT surrogates each; vermilion: significant at the 5% level.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/03_measures/plot_03_irreversibility.ipynb)[Example `plot_03_irreversibility.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/03_measures/plot_03_irreversibility.html)

### 4.3 Sequential motifs

Iacovacci and Lacasa [[14]] decomposed a visibility graph into the small subgraphs induced by n consecutive nodes. Each such subgraph contains the path of consecutive nodes; the motif is the set of the remaining edges among the (n−12) non-consecutive pairs, and the motif profile is the relative frequency of every motif along the series. Because of the hereditary property, the motif of a window depends only on the window.

Proposition 4.2 (Exact HVG motif probabilities). For an i.i.d. continuous series the probability of an HVG motif of size n is the fraction of the n! orderings of n distinct values whose HVG contains exactly the edges of the motif. For n=4 the five admissible motifs — no extra edge, {1,3}, {2,4}, {1,3},{1,4} and {1,4},{2,4} in the numbering 1..4 — have probabilities 13,14,14,112,112; the motif with both {1,3} and {2,4} is forbidden, since it would require y2<y3 and y3<y2.

iid_motif_profile("hvg", n) computes these probabilities by enumeration (14 admissible motifs of 64 edge patterns for n=5); the profiles of chaotic, correlated and periodic series deviate from them in characteristic ways (fig. [4.4]). The natural graph is not order-invariant, so its i.i.d. profile depends on the distribution of the values; it is estimated by simulation. Exact theories for the NVG profiles of deterministic and stochastic processes were developed by Iacovacci and Lacasa [[48]].

![Figure 4.4](https://complexsystemsintelligence.github.io/visibgraph/book/figures/03_measures/plot_04_motifs_1.png)

Figure 4.4. Left: HVG motif profiles (size 4) of the logistic map, an AR(1) process and a noisy period-5 signal against the exact i.i.d. profile. Right: NVG motif profiles.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/03_measures/plot_04_motifs.ipynb)[Example `plot_04_motifs.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/03_measures/plot_04_motifs.html)

### 4.4 Global and node features

Ferenczi, Kummer and Abonyi [[2]] describe a (window) graph by eight structural measures, which graph_features(G, "paper") computes:

- density 2E∕(N(N−1)) and average degree 2E∕N;
- diameter, the largest shortest-path distance (the graph is connected);
- the number of communities and the modularity Q of the partition found by modularity maximization [[49], [50]] — greedy agglomeration [[51]] by default, Louvain [[52]] on request;
- average clustering, the mean over nodes of the fraction of pairs of neighbours that are linked, and transitivity, three times the number of triangles divided by the number of connected triples;
- degree assortativity, the Pearson correlation of the degrees at the two ends of an edge.

graph_features(G, "all") adds the maximum and spread of the degrees, the degree entropy, the tail exponent, the mean and maximum span, the average path length, the number of articulation points, the irreversibility, the mean horizon and the algebraic connectivity. Figure [4.5] compares six processes: the features separate them, but they are strongly correlated with each other, and their values depend on the window length; comparisons are meaningful only between graphs of equal size.

![Figure 4.5](https://complexsystemsintelligence.github.io/visibgraph/book/figures/03_measures/plot_05_features_1.png)

Figure 4.5. Standardized HVG features of six processes (mean of five series of 400 values); each row is a fingerprint.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/03_measures/plot_05_features.ipynb)[Example `plot_05_features.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/03_measures/plot_05_features.html)

Node features, horizons and barriers.node_features returns a table with one row per observation: value, degree, in- and out-degree, clustering, horizons and mean span (and betweenness on request). The visibility horizonsh←i=i−min{j:(j,i)∈E} and h→i=max{j:(i,j)∈E}−i measure how far an observation sees into the past and the future. The barrier profile

| ct=\|{(i,j)∈E:i≤t<j}\|,t=1,…,N−1, | (4.3) |
|---|---|

counts the lines of sight that cross the gap between observations t and t+1; it is computed in O(E) by a difference array. A dominant peak blocks most lines across it, so the profile dips at peaks; in the bottom graph it dips at deep troughs. Both quantities are the basis of the horizon and barrier charts of chapter [7](https://complexsystemsintelligence.github.io/visibgraph/book/07-visualization.html#visualization).

### 4.5 Distances between series

Two series can be compared through their graphs regardless of their length, level and scale: graph_distance uses the Jensen–Shannon divergence of the degree distributions, of the motif profiles, or the mean of the two, and distance_matrix computes all pairs. Figure [4.6] applies the distance to the six classic control chart patterns. The unlabelled graphs separate cyclic series from the others but hardly distinguish trends from shifts: these patterns change the level, which the HVG does not see at all and the NVG sees only weakly; the leave-one-out 1-nearest-neighbour accuracy stays below 50%. Section [9.3](https://complexsystemsintelligence.github.io/visibgraph/book/09-applications.html#visibility-features-in-a-pipeline) shows that SPC labels with a frozen baseline remove this blind spot.

![Figure 4.6](https://complexsystemsintelligence.github.io/visibgraph/book/figures/03_measures/plot_06_series_distance_1.png)

Figure 4.6. NVG distance (mean of the degree and motif Jensen–Shannon divergences) between 150 control chart patterns and its MDS map.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/03_measures/plot_06_series_distance.ipynb)[Example `plot_06_series_distance.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/03_measures/plot_06_series_distance.html)

### 4.6 Surrogate tests

Every number computed from a finite graph fluctuates, and many have no closed-form null distribution. Surrogate data [[53]] provide one: series that share selected properties with the original and are random otherwise. visibgraph.surrogates generates shuffled series (null of an i.i.d. process), phase-randomized series (a Gaussian linear process with the same spectrum), IAAFT surrogates (same values and approximately the same spectrum; a linear Gaussian process observed through a static monotone function [[54]]) and block bootstrap series. surrogate_test computes a statistic for the series and for n surrogates and returns the rank-based p-value

| p=1+#{surrogates at least as extreme}1+n, | (4.4) |
|---|---|

which is exact for exchangeable data; with n=39 the smallest attainable one-sided value is 0.025.

In a nutshell: Measures

- Tail exponent λ: correlated >ln⁡(3∕2)> chaotic — fit the tail, not the whole distribution.
- Hurst: γ=3−2H for fBm; biased, comparative.
- Irreversibility: KLD of out- and in-degrees of the directed HVG; test with surrogates.
- Motifs: exact HVG profiles by enumeration; 13,14,14,112,112 for n=4.
- Features: the eight measures of the six-sigma study and eleven more; node tables, horizons, barrier profile.
- Distances through degree and motif distributions; surrogate tests with rank p-values.

### 4.7 Using it in visibgraph

All measures are functions of a VisibilityGraph in visibgraph.measures; the most common ones are available at the top level (vg.exponential_fit, vg.irreversibility, vg.motif_profile, vg.graph_features, vg.node_features, vg.horizons, vg.cut_profile). Exact references are hvg_iid_distribution, dhvg_iid_distribution, lphvg_iid_distribution, periodic_mean_degree and iid_motif_profile.

```
n = 50_000
series = {"white noise": vg.datasets.white_noise(n, random_state=0),
          "AR(1) 0.8": vg.datasets.ar1(n, 0.8, random_state=0),
          "fGn H=0.8": vg.datasets.fgn(n, 0.8, random_state=0),
          "logistic map": vg.datasets.logistic_map(n, random_state=0),
          "Hénon map": vg.datasets.henon_map(n, random_state=0)}
graphs = {k: vg.hvg(v) for k, v in series.items()}
for name, G in graphs.items():
    f = vg.exponential_fit(G)           # tail above the median degree
    print(f"{name:13s} lambda = {f[’lambda’]:.3f} ± {f[’se’]:.3f} (k >= {f[’kmin’]})")

```

```
n = 4000
series = {"white noise": vg.datasets.white_noise(n, random_state=0), "AR(1) 0.8": vg.datasets.ar1(n, 0.8, random_state=0),
          "fGn H=0.8": vg.datasets.fgn(n, 0.8, random_state=0), "logistic map": vg.datasets.logistic_map(n, random_state=0),
          "Hénon map": vg.datasets.henon_map(n, random_state=0), "Lorenz x": vg.datasets.lorenz(n, dt=0.05, random_state=0)}
stat = lambda s: vg.irreversibility(s, statistic="kld")  # noqa: E731
tests = {k: vg.surrogate_test(v, stat, method="iaaft", n_surrogates=39, alternative="greater", random_state=1) for k, v in series.items()}
for k, r in tests.items():
    print(f"{k:13s} KLD={r.statistic:.4f}  surrogate mean={r.surrogates.mean():.4f}  p={r.p_value:.3f}")

```
