# 6 Segmentation and change detection

> A series whose dynamics changes over time should be cut into homogeneous pieces before it is described.

Source: https://complexsystemsintelligence.github.io/visibgraph/book/06-segmentation-and-change-detection.html

## Chapter 6
Segmentation and change detection

A series whose dynamics changes over time should be cut into homogeneous pieces before it is described. This chapter presents four ways of doing so with visibility graphs: the sliding-window feature series of the six-sigma study segmented by an optimal change-point method; a divergence profile that compares the graphs just before and just after every time point; an exact dynamic program that cuts the series into contiguous segments of maximal modularity, with null models adapted to visibility graphs and a surrogate-calibrated choice of the number of segments; and the visibility scalogram, which shows the structure on all scales at once. The methods are compared on series with known change points and applied to the flow of the Nile.

### 6.1 Window features and change points

The sliding-window pipeline of Ferenczi, Kummer and Abonyi [[2]] describes each window of width m by the structural measures of its graph (section [4.4](https://complexsystemsintelligence.github.io/visibgraph/book/04-measuring-visibility-graphs.html#global-and-node-features)) and, if the nodes are labelled, by the occupancy of the labels; earlier work used window graphs in a similar way to follow the evolution of a system [[37]]. The result is a multivariate feature series indexed by the windows. With align="end" a window is represented by its last observation, so that only past data are used — the causal setting of monitoring; align="center" is appropriate for retrospective segmentation. The paper notes a cost of O(Nm2) for the window graphs; with the hereditary property and the linear HVG algorithm the window graphs cost O(N) for the global construction plus the extraction of O(m) edges per window, and the features dominate the cost.

Any change-point method can segment the feature series [[58]]. pelt implements PELT [[59]], which finds the segmentation that minimizes the sum of the within-segment squared deviations from the segment means plus a penalty β per change point, exactly and in expected linear time thanks to the pruning of candidate change points; the columns are standardized first and the default penalty is 2dln⁡n for d features and n windows. binary_segmentation is the greedy alternative; the ruptures package [[60]] accepts the same feature tables.

Figure [6.1] applies the pipeline to a series of four regimes — white noise, an AR(1) process, the logistic map and a noisy cycle — each standardized to zero mean and unit variance, so that the regimes differ only in their temporal organization and a detector of level or variance changes would see nothing. PELT on eight HVG window features finds the three change points at 289, 584 and 894 (true: 300, 600, 900), with F1 score 1 at a tolerance of 25 samples, for window widths from 25 to 100.

![Figure 6.1](https://complexsystemsintelligence.github.io/visibgraph/book/figures/05_segmentation/plot_01_window_features_1.png)

Figure 6.1. Top: four standardized regimes (dashed: true change points) and the segments found by PELT on HVG window features. Bottom: the standardized features of 50-point windows.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/05_segmentation/plot_01_window_features.ipynb)[Example `plot_01_window_features.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_01_window_features.html)

### 6.2 Divergence profile

The window features summarize each graph by a few numbers. A more direct comparison uses whole distributions. For every time point τ the divergence profile compares the graphs of the windows [τ−m,τ) and [τ,τ+m),

| d(τ)=JSD(P[τ−m,τ),P[τ,τ+m)), | (6.1) |
|---|---|

where P is the degree distribution or the motif profile of the window graph and JSD the Jensen–Shannon divergence in bits. Within a regime the two windows are exchangeable and d fluctuates at a level that decreases with m; at a change of dynamics it peaks. Because the HVG depends only on the order of the values, its profile ignores changes of level and scale and responds to changes of temporal structure; the NVG profile responds to level shifts as well (fig. [6.2]). With the motif representation the peak at a structural change is sharper (peak-to-median ratio about 10 against 2–3 for degrees in the parameter study of the example).

![Figure 6.2](https://complexsystemsintelligence.github.io/visibgraph/book/figures/05_segmentation/plot_02_divergence_1.png)

Figure 6.2. A series with a change of dynamics at 300 (noise to logistic map) and a pure level shift at 600; HVG and NVG degree-divergence profiles with 60-point windows.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/05_segmentation/plot_02_divergence.ipynb)[Example `plot_02_divergence.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_02_divergence.html)

### 6.3 Optimal contiguous modularity

Communities of a visibility graph tend to be stretches of time, because lines of sight are mostly short. Several studies have used this for segmentation: Zheng et al. [[35]] detected temporal communities in dual-perspective graphs, He et al. [[61]] optimized modularity with particle swarms, and Kesić et al. [[62]] applied the Louvain method [[52]]. Such heuristics need not return contiguous communities and give no guarantee of optimality. Restricting the communities to runs of consecutive nodes makes the problem exactly solvable.

The recursion. For a partition into node sets c, the modularity with resolution γ and null model 𝔼[Aij] is a sum over the sets,

| Q=1m∑c[Lc−γ𝔼[Lc]],Lc=∑i<j∈cAij,𝔼[Lc]=∑i<j∈c𝔼[Aij], | (6.2) |
|---|---|

where m is the number (total weight) of edges [[49], [50]]. If the sets are the segments [a,b) of a contiguous partition, the best value with K segments ending at b obeys

| FK(b)=maxa≤b−s[FK−1(a)+q(a,b)],F0(0)=0, | (6.3) |
|---|---|

with q(a,b) the term of the segment a..b−1 and s the minimal segment length. The internal edge counts of all segments ending at b follow from those ending at b−1 by adding the edges of node b−1 to the earlier nodes and taking suffix sums, and the same holds for the expected counts; all q(⋅,b) are obtained in O(N), and the whole table for K≤Kmax in O(KmaxN2) time and O(KmaxN) memory (algorithm [6.1]). The result is the certified optimum for every K; the test suite verifies it against exhaustive enumeration of all contiguous partitions.

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/visibgraph/book/main_web4x.svg)

Null models. With the configuration null model 𝔼[Aij]=kikj∕2m, eq. ([6.2]) is the Newman–Girvan modularity, and the recursion handles it with 𝔼[Lc]=Dc2∕4m up to the diagonal terms, Dc being the degree sum of the segment. For visibility graphs this null model is a poor reference: lines of sight are short, so cutting any series into balanced pieces removes few edges and increases Q, and the profile QK∗ keeps rising with K (fig. [6.3]). The locality of the edges is part of what every visibility graph looks like, and should be part of the null model. Expert et al. [[63]] faced the same problem in spatial networks and proposed null models in which the probability of an edge depends on the distance between its end points. For visibility graphs the natural distance is the temporal one, and modularity_segmentation offers two such models:

| 𝔼[Aij]=f(\|i−j\|)("𝚜𝚙𝚊𝚗"),𝔼[Aij]=kikjg(\|i−j\|)("𝚜𝚙𝚊𝚝𝚒𝚊𝚕"), | (6.4) |
|---|---|

where f(d) is the fraction of node pairs at distance d that are linked and g(d) the degree-corrected (gravity-type) version, both estimated from the graph itself. Under the span null model a segment gains only if its observations see each other more often than observations at the same distances elsewhere in the series; a stationary series has no such segments.

The number of segments. Even with a good null model the optimum adapts to noise, so QK∗ increases slowly with K. n_segments="auto" adds segments while the gain QK∗−QK−1∗ exceeds the 95% quantile of the gains obtained for surrogate series (section [4.6](https://complexsystemsintelligence.github.io/visibgraph/book/04-measuring-visibility-graphs.html#surrogate-tests)): shuffled surrogates represent an uncorrelated stationary series, IAAFT surrogates a stationary linear process with the same spectrum and values. The IAAFT rule is conservative — it correctly returns a single segment for stationary AR(1), noise and logistic-map series in our tests — the shuffle rule more sensitive.

![Figure 6.3](https://complexsystemsintelligence.github.io/visibgraph/book/figures/05_segmentation/plot_03_modularity_dp_1.png)

Figure 6.3. Top: optimal contiguous segmentation of the NVG of four standardized regimes under the span null model, with the surrogate stopping rule. Bottom: normalized modularity profiles under the configuration and span null models; visibility matrix with the segments; Louvain communities of the same graph.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/05_segmentation/plot_03_modularity_dp.ipynb)[Example `plot_03_modularity_dp.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_03_modularity_dp.html)

What modularity sees. Contiguous modularity rewards stretches whose observations see each other more than expected; it is sensitive to changes of level — the high observations of one segment then see each other over the low ones of the next less often — and to strong changes of the visibility range, and less to changes of temporal organization at constant level and variance. On the standardized four-regime series of fig. [6.3] it places two boundaries, at 196 and 477, of which only the second lies within the tolerance of a true change point (500); Louvain finds 18 communities, almost all contiguous, with a higher unconstrained modularity but no correspondence to the regimes.

### 6.4 Comparison

Figure [6.4] compares four methods on twenty random series of four standardized regimes chosen from seven dynamics (lengths 200–400 each), with the F1 score of the change points at a tolerance of 25 samples and the covering of the true segmentation [[64]]. PELT on HVG window features is clearly the best (mean F1 0.69, covering 0.78). The NVG divergence peaks detect many changes, most of them false at the chosen prominence (F1 0.31). The contiguous modularity segmentation with the span null model and the surrogate rule is conservative on this task (F1 0.11, covering 0.50), and the Louvain baseline over-segments (on average 20 boundaries; F1 0.20, covering 0.27). The task is deliberately hard for modularity: every segment has the same level and variance. On series whose regimes differ in level the picture changes, as the next section shows.

![Figure 6.4](https://complexsystemsintelligence.github.io/visibgraph/book/figures/05_segmentation/plot_04_comparison_1.png)

Figure 6.4. F1 of the change points (left) and covering of the true segmentation (right) of four methods on twenty random series of four standardized regimes.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/05_segmentation/plot_04_comparison.ipynb)[Example `plot_04_comparison.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_04_comparison.html)

### 6.5 The Nile

The annual flow of the Nile at Aswan from 1871 to 1970 [[65], [66]] drops markedly around 1898 and is the standard test case of change in level. In the natural visibility graph the high years before the change see each other over the low years after it far less often, and the visibility matrix splits into two blocks (fig. [6.5]). With the span null model the best two-segment cut starts the second segment in 1895, and the shuffle-calibrated stopping rule selects exactly two segments; the configuration null model prefers a balanced cut in 1917 — the bias discussed above. The HVG, which ignores levels as such, gives 1896 with the span null model.

![Figure 6.5](https://complexsystemsintelligence.github.io/visibgraph/book/figures/05_segmentation/plot_06_nile_1.png)

Figure 6.5. Nile flow 1871–1970 with the best two-segment NVG cut under the span null model (shading) and the commonly cited change in 1898 (dashed); visibility matrix with the two segments.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/05_segmentation/plot_06_nile.ipynb)[Example `plot_06_nile.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_06_nile.html)

### 6.6 The visibility scalogram

Every window statistic depends on the window width. The visibility scalogram computes a statistic for all widths m in a geometric grid and all window centres and displays the result as an image with time on the horizontal and width on a logarithmic vertical axis, like a wavelet scalogram. With the HVG tail exponent minus its i.i.d. value, λ−ln⁡(3∕2), persistent stretches appear in blue, chaotic or anti-persistent ones in vermilion, at the scale on which the behaviour becomes visible; change points appear as vertical edges whose sharpness grows with the width (fig. [6.6]). Other statistics — mean degree (periodicity), irreversibility, mean span — give complementary pictures.

![Figure 6.6](https://complexsystemsintelligence.github.io/visibgraph/book/figures/05_segmentation/plot_05_scalogram_1.png)

Figure 6.6. A series of four regimes (noise, fractional Gaussian noise withH=0.85, logistic map, AR(1)) and its HVG tail-exponent scalogram; dashed: true change points.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/05_segmentation/plot_05_scalogram.ipynb)[Example `plot_05_scalogram.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_05_scalogram.html)

In a nutshell: Segmentation

- Window features + PELT: the paper’s pipeline with an optimal change-point method; best on changes of dynamics.
- Divergence profile: JSD of degree or motif distributions before and after each point; HVG ignores level shifts, NVG sees them.
- Contiguous modularity: exact O(KmaxN2) dynamic program; span and spatial null models remove the locality bias; surrogate-calibrated K; strong on level changes.
- Scalogram: a statistic over all widths and positions.
- Evaluation: F1 with tolerance, covering, adjusted Rand index, Hausdorff distance.

### 6.7 Using it in visibgraph

window_features, divergence_profile, pelt, binary_segmentation, modularity_segmentation, community_segmentation, scalogram and segmentation_scores are in visibgraph.segment; the result of modularity_segmentation holds the optimal boundaries, the profile QK∗ and the optimal segmentation for every K.

```
y, true = vg.datasets.regime_switching((300, 300, 300, 300), ("noise", "ar", "chaos", "periodic"), random_state=1)
wf = vg.window_features(y, width=50, step=5, kind="hvg", features="all", align="center")
cols = ["average_degree", "average_clustering", "assortativity", "lambda", "mean_span", "irreversibility", "modularity", "diameter"]
bps_rows = vg.pelt(wf[cols], min_size=6)
bps = [int(wf["time"].iloc[b]) for b in bps_rows]
print("true:", true, " detected:", bps)
print(vg.segmentation_scores(true, bps, len(y), margin=25))

```

```
nile = vg.datasets.load_nile()
G = nile.vg.nvg()                                   # time stamps = years
res = vg.modularity_segmentation(G, "auto", max_segments=5, min_size=10, surrogate="shuffle")
print(res, "-> first year of each new segment:", [int(nile.index[b]) for b in res.boundaries])
r2 = vg.modularity_segmentation(G, 2, min_size=10)
print("best two-segment cut (span null): first year", int(nile.index[r2.boundaries[0]]))

```
