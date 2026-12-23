# 3 The visibility graph family

> The natural and horizontal criteria are the two ends of a larger family. This chapter presents its members in the order in which they modify the basic idea: reading the edges in the direction of time and weighting them;

Source: https://complexsystemsintelligence.github.io/visibgraph/book/03-the-visibility-graph-family.html

## Chapter 3
The visibility graph family

The natural and horizontal criteria are the two ends of a larger family. This chapter presents its members in the order in which they modify the basic idea: reading the edges in the direction of time and weighting them; tolerating blocking observations (limited penetrable graphs); restricting the angle of view (parametric graphs); combining views from above and below (difference, bottom and dual-perspective graphs); restricting the horizon and building graphs window by window or online; several channels at once (multiplex graphs); and two-dimensional fields (image visibility graphs). The chapter ends with three other series-to-network mappings that serve as points of comparison.

### 3.1 Directed and weighted graphs

A visibility graph is undirected by construction, but time has a direction. Orienting every edge from the earlier to the later observation splits the degree into the number of visible observations in the past, k←i=|{j<i:(j,i)∈E}|, and in the future, k→i=|{j>i:(i,j)∈E}| [[13]]. For a time-reversible process the two distributions coincide; for the HVG of uncorrelated data both are 2−k (proposition [2.4](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#x4-16004r4)). Their divergence is the irreversibility measure of section [4.2](https://complexsystemsintelligence.github.io/visibgraph/book/04-measuring-visibility-graphs.html#time-irreversibility). Figure [3.1] contrasts a reversible linear process with the logistic map: the chaotic map, which stretches and folds, produces different numbers of links to the past and to the future.

![Figure 3.1](https://complexsystemsintelligence.github.io/visibgraph/book/figures/02_family/plot_01_directed_weighted_1.png)

Figure 3.1. In- and out-degree distributions of the directed HVG of an AR(1) process (reversible) and of the logistic map atr=4(irreversible), with the Kullback–Leibler divergence of the two.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/02_family/plot_01_directed_weighted.ipynb)[Example `plot_01_directed_weighted.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_01_directed_weighted.html)

Edge weights add the geometry of the lines of sight. visibgraph derives them from the edge array on demand (G.weight(name)): the spanτij=tj−ti, the time during which two observations see each other and the edge weight proposed by Ferenczi, Kummer and Abonyi [[2]]; the index span j−i; the Euclidean length; the slope and its angle arctan⁡sij; the absolute angle; the absolute difference |yj−yi|; and the view angle of section [3.3]. The weighted degree (strength) ∑jwij with span weights is the total visibility time of an observation; peaks have large strengths.

### 3.2 Limited penetrable graphs

Visibility is fragile: a single spike blocks every line of sight across it. The limited penetrable graphs tolerate up to ρ blocking observations [[31], [32]]. In the horizontal version (LPHVG) nodes i<j are adjacent if at most ρ intermediate observations satisfy yk≥min(yi,yj); in the natural version (LPVG) if at most ρ lie on or above the line of sight. With ρ=0 they reduce to the HVG and NVG. For uncorrelated series the LPHVG has the exponential degree distribution [[33]]

| P(k)=12ρ+3(2ρ+22ρ+3)k−2ρ−2,k≥2ρ+2, | (3.1) |
|---|---|

with tail exponent λ=ln⁡2ρ+32ρ+2 and mean degree 4(ρ+1). Figure [3.2] reproduces the law for ρ=0,…,3; the measured mean degrees, given in the legend, are within 0.01 of 4(ρ+1).

![Figure 3.2](https://complexsystemsintelligence.github.io/visibgraph/book/figures/02_family/plot_02_penetrable_1.png)

Figure 3.2. Degree distributions of the LPHVG of6⋅104i.i.d. values (dots) against eq. ([3.1]) (lines) forρ=0,…,3.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/02_family/plot_02_penetrable.ipynb)[Example `plot_02_penetrable.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_02_penetrable.html)

The algorithms exploit the structure of the criteria. For the LPHVG, seen from node i, nothing beyond the (ρ+1)-th later observation that is at least as high as yi can be visible, which bounds the scan; within the bound the blockers of each candidate are counted with a vectorized comparison or a sorted list. For the LPVG an observation j is visible from i if fewer than ρ+1 intermediate slopes sik are at least sij; keeping the ρ+1 largest slopes seen so far in a heap decides this in O(log⁡ρ) per candidate. Both builders are tested against the brute-force definition. Figure [3.3] shows the intended use: six spikes cut the HVG of a correlated series into isolated pieces, while the LPHVG with ρ=1 looks through them.

![Figure 3.3](https://complexsystemsintelligence.github.io/visibgraph/book/figures/02_family/plot_02_penetrable_2.png)

Figure 3.3. HVG (top) and LPHVG withρ=1(bottom) of an AR(1) series with six added spikes.

### 3.3 Parametric graphs

Bezsudnov and Snarskii [[34]] restricted the natural graph by the angle of view. Orient each natural visibility edge in the direction of time; its view angle is the angle between the edge and the downward vertical,

| 𝜃ij=π2+arctan⁡yj−yitj−ti∈(0,π). | (3.2) |
|---|---|

The parametric natural visibility graph PNVG(α) keeps the edges with 𝜃ij<α. At α=π it is the NVG; at α=π∕2 only descending lines of sight survive; as α decreases the graph falls apart into components. Because the angle depends on the units of the two axes, the series should be standardized before graphs of different series are compared. Figure [3.4] shows the mean degree and the relative number of components against α for noise, a strongly correlated AR(1) process and the logistic map: the curves separate the three dynamics over the whole range of angles.

![Figure 3.4](https://complexsystemsintelligence.github.io/visibgraph/book/figures/02_family/plot_03_parametric_1.png)

Figure 3.4. Mean degree (left) and number of connected components per node (right) of PNVG(α)against the view angle, for three standardized series of 3000 values.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/02_family/plot_03_parametric.ipynb)[Example `plot_03_parametric.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_03_parametric.html)

### 3.4 Seen from above, seen from below

The ordinary visibility graph looks at the series from above: peaks are hubs, troughs are nearly invisible. The bottom visibility graph, the graph of −y drawn on y, looks from below and makes the troughs hubs. Comparing the degree distributions of the two quantifies the asymmetry between peaks and pits of a process. The dual-perspective graph of Zheng et al. [[35]] is the union of the top and bottom graphs; it responds to both kinds of extremes and was introduced for the temporal community detection of unevenly sampled biological series. Only consecutive observations can be seen from both sides, since a non-adjacent pair would need all intermediate observations both below and above the line. The difference visibility graph of Zhu, Li and Wen [[36]] keeps the natural visibility edges that are not horizontal visibility edges — the lines of sight that need a slope; its degree sequence was proposed as a noise-robust feature of EEG epochs. Figure [3.5] shows the three graphs of a short Hénon series.

![Figure 3.5](https://complexsystemsintelligence.github.io/visibgraph/book/figures/02_family/plot_04_difference_dual_1.png)

Figure 3.5. Top NVG, bottom NVG and difference graph (NVG minus HVG) of seventy values of the Hénon map.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/02_family/plot_04_difference_dual.ipynb)[Example `plot_04_difference_dual.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_04_difference_dual.html)

### 3.5 Horizons, windows and streams

Three practical variants concern the reach of the graph in time. A limited horizon (max_span) keeps only edges whose span does not exceed a given length; the criterion itself is unchanged, so the result is the global graph without its long edges. It caps the cost for long, trending series and focuses measures on local structure.

Sliding windows cut the series into overlapping pieces of width m, moved by a step s, and describe each piece by its own graph [[2], [37]]. By the hereditary property (proposition [2.2](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#x4-15009r2)) every window graph is an induced subgraph of the global graph; window_graphs and window_features build the global graph once and cut the windows out of it. For the HVG this replaces N∕s constructions of cost O(m) each (or O(m2) with a naive algorithm) by one construction of cost O(N) followed by the extraction of O(m) edges per window.

Online construction adds observations one at a time, as in monitoring. For the HVG the stack of algorithm [2.1](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#x4-18001r1) is all the state that is needed: OnlineHVG.append links the new observation to the stacked ones it overtops and to the first one that is at least as high, in amortized constant time, and returns the new edges. For the natural graph an efficient online construction based on a binary search tree encoding was proposed by Fano Yela et al. [[38]]; in visibgraph natural graphs of streams are handled by windows.

### 3.6 Multivariate series: multiplex graphs

An M-variate series {yt[α]}, α=1,…,M, maps to a multiplex network with M layers on the common set of time points: layer α is the visibility graph of component α [[15]]. Two scalar descriptors summarize how the layers relate. The average edge overlap

| ω=∑i<j∑αaij[α]M∑i<j(1−∏α(1−aij[α])) | (3.3) |
|---|---|

is the mean fraction of layers that contain an edge present in at least one layer; it ranges from 1∕M (disjoint edge sets) to 1 (identical layers). The interlayer mutual information

| Iαβ=∑k,k′P(k[α]=k,k[β]=k′)log⁡P(k[α]=k,k[β]=k′)P(k[α]=k)P(k[β]=k′) | (3.4) |
|---|---|

measures the dependence of the degree sequences of two layers; its average over pairs of layers, and the weighted graph of the layers with weights Iαβ, describe the information shared by the components [[15]]. Figure [3.6] shows the three components of the Lorenz system [[39]], and fig. [3.7] the monotone growth of both measures with the coupling of two noisy channels to a common driver.

![Figure 3.6](https://complexsystemsintelligence.github.io/visibgraph/book/figures/02_family/plot_05_multiplex_1.png)

Figure 3.6. The Lorenz system as a three-layer multiplex HVG: arc diagrams of the layers and the interlayer mutual information.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/02_family/plot_05_multiplex.ipynb)[Example `plot_05_multiplex.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_05_multiplex.html)

![Figure 3.7](https://complexsystemsintelligence.github.io/visibgraph/book/figures/02_family/plot_05_multiplex_2.png)

Figure 3.7. Average edge overlap and mean interlayer mutual information of two channels driven by a common AR(1) process with weightc.

### 3.7 Images and spatial fields

Lacasa and Iacovacci [[16]] extended the visibility criteria to scalar fields on lattices: in the image visibility graph IVGn two pixels are linked if they see each other along one of n directions — rows and columns (n=4) or also the two diagonals (n=8) — under the natural or horizontal criterion. Every line of the lattice is an ordinary series, so for an uncorrelated field each line contributes the HVG statistics: the mean degree of IHVG4 is close to 8 and that of IHVG8 close to 16 away from the borders (about 7.9 and 15.8 in the interior of a 200×200 field of uniform noise; the shortfall is the finite length of the lines). The degree image, the degree of every pixel arranged as the field, highlights edges and textures; feature vectors built from such graphs have been used for image classification [[40]]. Figure [3.8] shows a structured field and its degree image, fig. [3.9] how smoothing lowers the degree.

![Figure 3.8](https://complexsystemsintelligence.github.io/visibgraph/book/figures/02_family/plot_06_image_1.png)

Figure 3.8. A structured field (left) and the degree image of itsIHVG8(right).

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/02_family/plot_06_image.ipynb)[Example `plot_06_image.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_06_image.html)

![Figure 3.9](https://complexsystemsintelligence.github.io/visibgraph/book/figures/02_family/plot_06_image_2.png)

Figure 3.9. Mean interior degree ofIHVG4andIHVG8of white noise after Gaussian filtering of increasing width.

### 3.8 Other routes from series to networks

Three other mappings are implemented for comparison (fig. [3.10]). The ordinal partition network [[6], [7]] has a node for every ordinal pattern [[41]] of d consecutive values and a weighted edge for every transition between consecutive patterns; for deterministic dynamics some patterns never occur (forbidden patterns), so the number of nodes itself is informative. The quantile graph [[8]] has a node for every quantile bin of the values and edges weighted by the transition probabilities between bins; a random walk on it maps back to a series, which reproduces the marginal distribution and the one-step transitions but not the determinism of a chaotic map (its HVG tail exponent is that of a correlated stochastic process). The recurrence network [[5]] links two delay vectors whose distance is below a threshold. All three need parameters — order and delay, number of bins, embedding and threshold — and lose the one-to-one correspondence between nodes and observations that makes visibility graphs easy to read.

![Figure 3.10](https://complexsystemsintelligence.github.io/visibgraph/book/figures/02_family/plot_07_other_networks_1.png)

Figure 3.10. Four networks of the logistic map: HVG of sixty observations, ordinal partition network of order 4, quantile graph with eight bins, recurrence network in the delay plane.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/02_family/plot_07_other_networks.ipynb)[Example `plot_07_other_networks.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/02_family/plot_07_other_networks.html)

In a nutshell: The family

- Directed: links to the past and to the future; irreversibility. Weighted: span, angle, length, slope.
- LPVG, LPHVG: up to ρ blockers; mean degree 4(ρ+1) for i.i.d. series; robust to spikes.
- PNVG(α): edges with view angle below α; components as a function of α.
- Bottom, dual-perspective, difference: troughs, peaks and troughs, sloping lines of sight.
- Horizons, windows, online: hereditary window graphs; O(1) amortized online HVG.
- Multiplex: edge overlap ω and interlayer mutual information. Images: IVG4, IVG8, degree images.

### 3.9 Using it in visibgraph

Every member of the family has its builder (lphvg, lpvg, pnvg, difference_visibility_graph, bottom_visibility_graph, dual_perspective_visibility_graph, multiplex_visibility_graph, image_visibility_graph), and visibility_graph(y, kind=...) dispatches by name, including the prefixes "bottom-" and "dual-". Multiplex graphs are MultiplexVisibilityGraph objects with the methods edge_overlap, interlayer_mutual_information, layer_graph, aggregate and window; image graphs are FieldVisibilityGraph objects with degree_image. The other mappings are in visibgraph.networks.

```
y = vg.datasets.henon_map(70, random_state=2)
top = vg.nvg(y)
bottom = vg.bottom_visibility_graph(y, kind="nvg")
diff = vg.difference_visibility_graph(y)
dual = vg.dual_perspective_visibility_graph(y)
print(top, bottom, diff, dual, sep="\n")

```

```
X = vg.datasets.lorenz(600, dt=0.03, component=None, random_state=0)
M = vg.multiplex_visibility_graph(X, kind="hvg", names=["x", "y", "z"])
print(M, "edge overlap", round(M.edge_overlap(), 3))
print(M.interlayer_mutual_information().round(3))

```
