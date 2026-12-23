# 2 Foundations

> This chapter lays the ground for the rest of the book. It fixes the notation, defines the natural and horizontal visibility graphs, and collects their structural properties, among them the hereditary property on which all…

Source: https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html

## Chapter 2
Foundations

This chapter lays the ground for the rest of the book. It fixes the notation, defines the natural and horizontal visibility graphs, and collects their structural properties, among them the hereditary property on which all window-based methods of the toolbox rest. It then states the exact results for uncorrelated and periodic series that serve as references throughout the book, and describes the algorithms that build the graphs: divide and conquer for the natural graph, a single pass with a stack for the horizontal one. The chapter ends with the data structure and the conventions of the visibgraph API.

### 2.1 Notation

Table 2.1. Notation used in the book, the docstrings and the code.

| Symbol | Meaning | Code |
|---|---|---|
| y1,…,yN | values of the series | G.y |
| t1<⋯<tN | time stamps (index positions by default) | G.t |
| 𝒢=(𝒱 ,E) | visibility graph, nodeifor observation(ti,yi) | VisibilityGraph |
| (i,j)∈E, i<j | edge (line of sight) | G.edges |
| E=\|E\| | number of edges | G.n_edges |
| ki, k←i, k→i | degree, links to the past, links to the future | degree, in_degree, out_degree |
| P(k) | degree distribution | degree_distribution |
| λ, γ | exponential tail exponent, power-law exponent | exponential_fit, power_law_fit |
| τij=tj−ti | span of an edge | G.spans(), weight("span") |
| h←i, h→i | visibility horizons to the past and future | horizons |
| ρ | penetrable distance | rho |
| α | view angle of the parametric graph | alpha |
| L, ℓi | label alphabet, label of nodei | G.labels, G.label_names |
| μ, σ | frozen Phase-I baseline of a control chart | Baseline |
| m | window width | width |
| Q | modularity | modularity_segmentation |

Table [2.1] lists the symbols. A series is a finite sequence of observations (ti,yi), i=1,…,N, with strictly increasing time stamps; without explicit time stamps ti=i. All graphs in this book are simple (no loops, no multiple edges); edges are written (i,j) with i<j.

### 2.2 Two visibility criteria

Definition 2.1 (Natural visibility graph [[1]]). The natural visibility graph of a series has a node for every observation; nodes i<j are adjacent if every observation between them lies strictly below the straight line joining (ti,yi) and (tj,yj):

| yk<yi+(yj−yi)tk−titj−tifor all kwith i<k<j. | (2.1) |
|---|---|

Definition 2.2 (Horizontal visibility graph [[9]]). The horizontal visibility graph has a node for every observation; nodes i<j are adjacent if every observation between them is strictly lower than both:

| yk<min(yi,yj)for all kwith i<k<j. | (2.2) |
|---|---|

![Figure 2.1](https://complexsystemsintelligence.github.io/visibgraph/book/main_web1x.svg)

Figure 2.1. The two criteria on eight observations. Left: the natural lines of sight of the highest observation (vermilion); the dotted blue line between observations 2 and 5 is blocked by observation 3, the dashed blue line between 5 and 7 passes above observation 6. Right: horizontal visibility; every line is drawn at the height of its lower end point and must clear all bars in between.

Figure [2.1] illustrates the two criteria. Seen from node i, condition eq. ([2.1]) says that the slope to j exceeds the slope to every intermediate node,

| sij>maxi<k<jsik,sij=yj−yitj−ti, | (2.3) |
|---|---|

which is the form used by the algorithms. Both criteria are strict: an intermediate observation that touches the line of sight blocks it. With continuous data ties have probability zero; with discrete data the strict reading matters and is applied consistently by all builders.

### 2.3 Structural properties

The following properties are immediate from the definitions and are used throughout the book.

Proposition 2.1 (Basic properties [[1], [9]]).

(i)
Consecutive observations always see each other, so both graphs contain the Hamiltonian path 1−2−⋯−N and are connected.

(ii)
Every horizontal visibility edge is a natural visibility edge: the HVG is a subgraph of the NVG.

(iii)
The NVG is invariant under affine transformations t↦at+b, y↦cy+d with a,c>0. The HVG is invariant under every strictly increasing transformation of the values and does not depend on the time stamps.

(iv)
The HVG is outerplanar [[27]]; hence it has at most 2N−3 edges.

The fourth property explains why the HVG is sparse and why its mean degree cannot exceed four for long series. The natural graph can be dense: a convex series makes every pair of observations visible.

A property that is less often stated explicitly, but on which every window-based method rests, is that visibility is decided locally.

Proposition 2.2 (Hereditary property). For all criteria of this book (natural, horizontal, limited penetrable, parametric, difference, bottom, dual-perspective), whether nodes i<j are adjacent depends only on the observations i,i+1,…,j. Consequently the visibility graph of a window of consecutive observations a,…,b−1 is the subgraph of the global graph induced by the nodes a,…,b−1.

Proof.Conditions eqs. ([2.1]) and ([2.2]) and their variants quantify only over k with i<k<j. If a≤i<j<b, all these k lie in the window, so the condition evaluates identically on the window and on the whole series. Edges with an end point outside the window do not belong to the window graph. □

In practice the proposition means that a long series needs one global construction, after which the graph of any window is cut out of it (G.window(start, stop)). For the HVG the global construction costs O(N) (section [2.5]), so the graphs of all sliding windows of width m are available at a total cost proportional to the number of edges inside the windows rather than to Nm constructions.

### 2.4 Exact results

Three exact results make the visibility graph a calibrated instrument; figs. [2.2] and [2.3] reproduce them numerically.

Proposition 2.3 (Uncorrelated series [[9]]). Let y1,y2,… be independent and identically distributed with a continuous distribution. The degree distribution of the HVG (in the limit N→∞, or with periodic boundary conditions) is

| P(k)=13(23)k−2,k=2,3,…, | (2.4) |
|---|---|

for every continuous distribution; the mean degree is 4.

Since only the order of the values matters and all orders of an i.i.d. continuous sample are equally likely, the distribution of the values drops out. The exponential law eq. ([2.4]) with λ=ln⁡(3∕2) is the reference against which correlated and chaotic series are compared (chapter [4](https://complexsystemsintelligence.github.io/visibgraph/book/04-measuring-visibility-graphs.html#measuring-visibility-graphs)).

Proposition 2.4 (Directed graph [[13]]). For the same series, the in-degree (links to the past) and the out-degree (links to the future) of the directed HVG both follow P(k)=2−k, k=1,2,….

![Figure 2.2](https://complexsystemsintelligence.github.io/visibgraph/book/figures/01_basics/plot_03_exact_results_1.png)

Figure 2.2. Left: degree distributions of the HVG of105i.i.d. values from three different distributions, against eq. ([2.4]) (dashed). Right: in- and out-degree distributions of the directed HVG against2−k.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/01_basics/plot_03_exact_results.ipynb)[Example `plot_03_exact_results.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/01_basics/plot_03_exact_results.html)

Proposition 2.5 (Periodic series [[10]]). The HVG of an infinite periodic series of period T without repeated values within a period has mean degree

| k¯(T)=4(1−12T). | (2.5) |
|---|---|

The proof is constructive: the graph is a concatenation of identical motifs of T+1 nodes in which the two end nodes contribute half their degree, and a motif with T effective nodes has 2(T−1)+1 edges [[10]]. Every aperiodic series — random or chaotic — reaches the limit k¯=4. This universality has a consequence that is easy to overlook and that we return to in section [4.1](https://complexsystemsintelligence.github.io/visibgraph/book/04-measuring-visibility-graphs.html#degree-statistics): the mean degree carries no information about an aperiodic series, so any estimator that depends only on it, such as a geometric fit of the whole degree distribution, returns λ=ln⁡(3∕2) for every aperiodic dynamics.

![Figure 2.3](https://complexsystemsintelligence.github.io/visibgraph/book/figures/01_basics/plot_03_exact_results_2.png)

Figure 2.3. Mean degree of the HVG of periodic series against the periodT: measured on 2⋅104observations (dots) and eq. ([2.5]) (line).

### 2.5 Algorithms

Horizontal visibility in linear time. The HVG is built in one pass over the series with a stack (algorithm [2.1]). The stack holds the observations that may still be seen by a future observation; they are strictly decreasing from bottom to top. A new observation sees every stacked observation it overtops — they are removed, because it now blocks them — and the first stacked observation that is at least as high, which blocks the view further back. An equal one is removed as well, since it is blocked for all later observations by the new one. Every observation is pushed and popped at most once, so the cost is O(N), and at most 2N−3 edges are produced.

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/visibgraph/book/main_web2x.svg)

Natural visibility by divide and conquer. The maximum of a stretch of the series blocks every line of sight across it: a line from a point left of the maximum to a point right of it lies, at the position of the maximum, below the higher end point and therefore not above the maximum. Lan et al. [[28]] turned this observation into a divide-and-conquer algorithm (algorithm [2.2]). The visible neighbours of the maximum are found by scanning outwards and keeping the running maximum of the slopes eq. ([2.3]); the two halves are then independent subproblems. The average cost is O(Nlog⁡N) for series without strong trends; a monotone series, whose maximum always sits at an end, degrades it to O(N2). The implementation vectorizes the scans with NumPy [[29]] and replaces recursion by an explicit stack.

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/visibgraph/book/main_web3x.svg)

![Figure 2.4](https://complexsystemsintelligence.github.io/visibgraph/book/figures/01_basics/plot_02_algorithms_1.png)

Figure 2.4. Measured construction time against the length of the series: divide and conquer, a vectorized scan from every node, and the stack algorithm of the HVG, on white noise; divide and conquer on a random walk for comparison. Dashed and dotted lines: slopes 1 and 2.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/01_basics/plot_02_algorithms.ipynb)[Example `plot_02_algorithms.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/01_basics/plot_02_algorithms.html)

Figure [2.4] shows the measured cost. Three NVG algorithms are available: "dc" (default), "scan" (exact for any input, O(N2) with vectorized inner loops) and "naive" (the definition checked for every pair, used in the tests). All of them, and the HVG and limited penetrable builders, are checked in the test suite against a brute-force evaluation of the definitions on random series with ties and irregular time stamps, and against the independent implementation of the ts2vg package [[30]]. Online construction, which adds observations one at a time, is discussed in section [3.5](https://complexsystemsintelligence.github.io/visibgraph/book/03-the-visibility-graph-family.html#horizons-windows-and-streams).

In a nutshell: Foundations

- NVG: straight lines of sight above all intermediate observations; affine invariant; can be dense.
- HVG: horizontal lines of sight; depends only on the order of the values; outerplanar, at most 2N−3 edges; a subgraph of the NVG.
- Hereditary property: window graphs are induced subgraphs of the global graph.
- References: P(k)=13(23)k−2 for i.i.d. series, 2−k for the directed degrees, k¯=4(1−12T) for period T, k¯→4 for every aperiodic series.
- Algorithms: HVG by a stack in O(N); NVG by divide and conquer in O(Nlog⁡N) on average.

### 2.6 Using it in visibgraph

Every builder returns a VisibilityGraph. It stores the series y, the time stamps t, the edges as an (E,2) integer array with i<j in lexicographic order, the name of the criterion (kind), its parameters, and optional node labels. Degrees, spans, weights, adjacency matrices, Laplacians, node and edge tables and NetworkX graphs are computed from these arrays on demand; set operations (union, intersection, difference) combine graphs of the same series, reverse gives the graph of the time-reversed series and window the graph of a stretch (proposition [2.2]). The builders accept lists, NumPy arrays and pandas Series; the numeric or datetime index of a Series becomes the time axis, and the accessor series.vg builds graphs directly from a Series.

```
s = pd.Series(vg.datasets.ar1(500, 0.7, random_state=0), index=pd.date_range("2026-01-01", periods=500, freq="h"))
G = s.vg.nvg()                                   # time stamps in seconds from the first observation
print(G, G.spans()[:3] / 3600, "hours")
print(s.vg.degree().head(3))
print(s.vg.zones().value_counts().sort_index())
wf = s.vg.window_features(width=48, step=24)     # one row per window, indexed by its last timestamp
print(wf[["average_degree", "average_clustering"]].head(3))

```

Irregular sampling changes the natural graph, because the slopes depend on the time differences (fig. [2.5]); the horizontal graph is unaffected. The hereditary property is checked directly:

```
Gfull = vg.hvg(s)
same = all(np.array_equal(Gfull.window(a, b).edges, vg.hvg(s.iloc[a:b]).edges) for a, b in vg.sliding_windows(500, 64, 32))
print("window graphs equal to graphs of the windows:", same)

```

![Figure 2.5](https://complexsystemsintelligence.github.io/visibgraph/book/figures/01_basics/plot_04_time_and_windows_1.png)

Figure 2.5. The same forty values with regular (top) and irregular (bottom) time stamps: the natural visibility graphs differ.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/01_basics/plot_04_time_and_windows.ipynb)[Example `plot_04_time_and_windows.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/01_basics/plot_04_time_and_windows.html)
