# 1 Introduction

> This chapter explains why it pays to look at a time series as a network, introduces the two basic visibility criteria on a small example, and sketches what the rest of the book does with them: the family of visibility graphs…

Source: https://complexsystemsintelligence.github.io/visibgraph/book/01-introduction.html

## Chapter 1
Introduction

This chapter explains why it pays to look at a time series as a network, introduces the two basic visibility criteria on a small example, and sketches what the rest of the book does with them: the family of visibility graphs, their measures, their labelling with the zones of statistical process control, segmentation, and visualization. It closes with an overview of the visibgraph package and of the conventions that the book and the software share.

### 1.1 Time series as networks

A time series is a sequence of numbers ordered in time. Classical analysis describes it through moments, correlation functions and spectra, or through models that generate it. Nonlinear time series analysis adds descriptions of the underlying dynamics — dimensions, Lyapunov exponents, recurrences — and statistical process control compares it with the limits of an in-control state. Over the last two decades a further family of methods has appeared that maps the series to a network and describes the network instead [[3], [4]]. The mapping changes the language of the analysis: the questions become which observations are connected, which ones are central, whether the network falls apart into communities, how far the connections reach. Network science has a rich vocabulary for such questions, and the answers often have a direct meaning in the series.

Several mappings are in use. Recurrence networks link two time points whose states are close in a reconstructed phase space [[5]]; ordinal partition networks link consecutive ordinal patterns [[6], [7]]; quantile graphs link the value classes visited one after the other [[8]]. Visibility graphs [[1]] differ from all of them in three respects that make them particularly convenient. They keep one node for every observation, so every statement about the graph can be traced back to a moment in time. They need no embedding dimension, no delay, no threshold and no binning: the mapping is parameter-free. And for important classes of series — uncorrelated noise, periodic signals — the properties of the graph are known exactly [[9], [10]], so the graph can be read against a calibrated reference.

### 1.2 Two ways of seeing

Draw the observations y1,…,yN as vertical bars at the times t1<⋯<tN. In the natural visibility graph (NVG) two observations are connected if the straight line between the tops of their bars passes above all bars in between [[1]]. In the horizontal visibility graph (HVG) the line must be horizontal: every bar in between must be lower than both [[9]]. Figure [1.1] shows both graphs of a series of fifteen observations. The highest observation sees far in both directions and becomes a hub; observations in a valley see only their neighbours. The HVG keeps a subset of the NVG edges, and both graphs contain the path of consecutive observations, so they are always connected.

![Figure 1.1](https://complexsystemsintelligence.github.io/visibgraph/book/figures/01_basics/plot_01_first_steps_1.png)

Figure 1.1. Natural (left) and horizontal (right) visibility graph of a series of fifteen observations. Lines of sight are coloured by their temporal length; the lines of sight of the highest observation are drawn in vermilion. The HVG is a subgraph of the NVG.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/01_basics/plot_01_first_steps.ipynb)[Example `plot_01_first_steps.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/01_basics/plot_01_first_steps.html)

The two criteria emphasize different aspects. The NVG depends on the values themselves and on the time stamps; it is invariant under affine transformations of both axes [[1]]. The HVG depends only on the order relations of the values: any strictly increasing transformation of the data leaves it unchanged. This makes the HVG a natural partner of ordinal methods and the basis of exact results that hold for every continuous distribution, while the NVG responds also to the size of the jumps and to level changes.

### 1.3 What the graph reveals

The early papers on visibility graphs showed that classical properties of a series have network counterparts [[1], [9], [11]]. A periodic series maps to a regular graph whose mean degree is a function of the period [[10]]. Uncorrelated noise maps to an HVG with the exponential degree distribution P(k)=13(23)k−2, independent of the distribution of the values [[9]]. Correlated stochastic processes give steeper, chaotic processes flatter exponential tails [[11]]. Fractional Brownian motion maps to a scale-free NVG whose exponent depends linearly on the Hurst exponent [[12]]. The directed version of the graph distinguishes the past from the future and measures time irreversibility [[13]]. Small subgraphs of consecutive nodes — sequential motifs — form compact fingerprints of the dynamics [[14]]. Extensions handle multivariate series [[15]] and images [[16]].

These results make the visibility graph a measuring instrument. Like every instrument, it has to be used with care: finite-size effects, the choice of the fitting range, non-stationarity and the dependence between labels and graph can produce apparent effects [[17]]. The book therefore pairs every measure with its reference behaviour and with surrogate-based tests.

### 1.4 Labelled visibility graphs and statistical process control

In industrial monitoring an observation is rarely just a number. On a Shewhart control chart [[18], [19]] it lies in a zone: within one standard deviation of the centre line, between one and two, between two and three, or beyond the control limits. Run rules such as those of the Western Electric handbook [[20]] and of Nelson [[21]] flag patterns of zones that are unlikely for an in-control process. Ferenczi, Kummer and Abonyi [[2]] combined the two views: they labelled every node of a horizontal visibility graph with its SPC zone, split the Western Electric rules into upward and downward variants, and showed how rule violations appear in the labelled graph — runs and trends as skewed degree patterns and elongated paths, clustered extremes as hubs that see each other. Chapter [5](https://complexsystemsintelligence.github.io/visibgraph/book/05-labelled-visibility-graphs-and-statistical.html#labelled-visibility-graphs-and-statistical-process-control1) develops this approach, reproduces the published benchmark value for value, evaluates it under two protocols, and extends it with label-aware representations, an enrichment analysis and a link between visibility spans and average run lengths.

### 1.5 The toolbox

![Figure 1.2](https://complexsystemsintelligence.github.io/visibgraph/book/main_web0x.svg)

Figure 1.2. The workflow of the toolbox: a series (or a window, a stream, several channels, an image) is mapped to a visibility graph, optionally labelled; the graph is measured, segmented and drawn.

Figure [1.2] shows the workflow that the package supports, and table [1.1] lists its modules. The core object is the VisibilityGraph: the series, its time stamps and the edges as an integer array. Builders return it, measures and plotting functions take it, and it converts to NetworkX [[22]] and igraph [[23]] graphs, to pandas tables [[24]] and to the usual graph file formats. A scikit-learn [[25]] transformer turns collections of series into feature matrices.

Table 1.1. Modules of visibgraph.

| Module | Contents |
|---|---|
| visibgraph.construct | natural, horizontal, directed, limited penetrable, parametric, difference, bottom and dual-perspective visibility graphs; windows and online construction; multiplex and image visibility graphs |
| visibgraph.measures | degree distributions and exact references, tail and power-law exponents, Hurst exponent, irreversibility, sequential motifs, global and node features, horizons, barrier profile, distances |
| visibgraph.symbolic, visibgraph.spc | baselines, SPC zones, quantile, SAX and ordinal labels; Western Electric and Nelson rules, the rule engine of the benchmark, run lengths from visibility |
| visibgraph.labelled | state transition networks, zone-aggregated graphs, label visibility matrices, enrichment, label-aware features |
| visibgraph.segment | window features, divergence profiles, PELT and binary segmentation, exact contiguous modularity segmentation, community baselines, scalograms, evaluation scores |
| visibgraph.surrogates | shuffled, phase-randomized, IAAFT and block surrogates; surrogate tests |
| visibgraph.networks | ordinal partition networks, quantile graphs, recurrence networks |
| visibgraph.ml | scikit-learn transformer of visibility features; the rule engine as a classifier |
| visibgraph.viz, visibgraph.interactive | lines of sight, arc diagrams, visibility matrices, horizon and barrier charts, control charts, zone ladders, distributions, scalograms, multiplex and image views, dashboards; plotly figures |
| visibgraph.io, visibgraph.datasets | NetworkX, igraph, ts2vg, GraphML, GEXF, JSON, CSV; generators, the six-sigma benchmark, Nile, lynx, sunspots, Tennessee Eastman |

A first session looks as follows; the listing is taken from the first example of the gallery.

```
y = np.array([0.8, 2.1, 1.2, 3.4, 0.9, 1.7, 2.8, 0.6, 1.5, 2.4, 1.1, 3.0, 1.9, 0.7, 2.2])
G = vg.nvg(y)                      # natural visibility graph
H = vg.hvg(y)                      # horizontal visibility graph
print(G, H, sep="\n")
print("degrees NVG:", G.degree())
print("degrees HVG:", H.degree())
print("HVG is a subgraph of the NVG:", H.difference(G).n_edges == 0)

```

### 1.6 Conventions

The book and the software use the same notation (table [2.1](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#notation-used-in-the-book-the-docstrings-and-the-code)). Nodes are numbered from 0 in code and from 1 in formulas. An edge (i,j) is always stored with i<j; directed graphs read it in the direction of time. Every plotting function returns the Matplotlib axes or figure it drew on [[26]]. Every algorithm that the book describes as exact is checked in the test suite of the package against a brute-force implementation of its definition, and every exact result of the literature that the book quotes is reproduced numerically by an example script.
