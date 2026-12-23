# 7 Visualization

> A visibility graph is a picture before it is a set of numbers, and good pictures make its findings convincing to others.

Source: https://complexsystemsintelligence.github.io/visibgraph/book/07-visualization.html

## Chapter 7
Visualization

A visibility graph is a picture before it is a set of numbers, and good pictures make its findings convincing to others. This chapter states the design principles of the visualization module and walks through its views: the series with its lines of sight, arc diagrams and visibility matrices, two new condensed views (horizon charts and barrier profiles), control charts with SPC zones, zone ladders and label matrices, network drawings, distributions and profiles, window and segmentation views, multiplex and image views, the dashboard and interactive figures.

### 7.1 Design principles

Four principles guide the views of visibgraph.viz.

1.
Keep the time axis. A visibility graph has one node per observation; most views draw the nodes at their time stamps, so that every feature of the graph can be traced back to the series. Network layouts that discard time are offered, but as one view among several.

2.
Encode the span. The length of a line of sight is its most informative attribute: short edges form the dense local band that every series has, long edges carry the global structure. Edges are coloured on a light-to-dark blue scale by the logarithm of their span, and long edges are drawn last, on top.

3.
One palette everywhere. Pannon blue for structure, the colour-blind-safe Okabe–Ito colours for categories, gray for context; the eight SPC zones have a fixed severity scale — C green, B amber, A vermilion, beyond the limits wine red — that is the same on both sides of the centre line, lighter below than above.

4.
Scale gracefully. Every view that draws edges accepts a maximum number of edges and keeps the longest ones; condensed views (horizons, barriers, matrices, scalograms) replace the edges by O(N) summaries for long series.

Every plotting function accepts an ax argument, returns the axes (or the figure for multi-panel views) and never calls plt.show(), so the views can be combined freely [[26]].

### 7.2 Lines of sight

The most direct picture draws the series and every line of sight: straight lines between the tops of the observations for natural visibility, horizontal lines at the height of the lower end point for horizontal visibility, the same from below for bottom graphs (fig. [7.1]). plot_visibility draws the observations as bars, stems or a line depending on the length, colours them by degree or label on request, and highlights the lines of sight of chosen observations. For long series only the longest lines are drawn (fig. [7.2]).

![Figure 7.1](https://complexsystemsintelligence.github.io/visibgraph/book/figures/06_visualization/plot_01_sight_lines_1.png)

Figure 7.1. Lines of sight of four graphs of one series: NVG with observations coloured by degree; HVG with the lines of sight of the maximum; LPHVG; bottom HVG with the lines of sight of the minimum.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/06_visualization/plot_01_sight_lines.ipynb)[Example `plot_01_sight_lines.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_01_sight_lines.html)

![Figure 7.2](https://complexsystemsintelligence.github.io/visibgraph/book/figures/06_visualization/plot_01_sight_lines_2.png)

Figure 7.2. The 800 longest lines of sight of the NVG of 1500 values of the Lorenzxcomponent.

### 7.3 Arc diagrams and visibility matrices

An arc diagram places the nodes on the time axis and draws every edge as a half circle whose height grows with the square root of its span; with the series drawn above the axis and the arcs below, peaks and their reach can be matched by eye (fig. [7.3]). Arcs can be coloured by span, by the slope of the line of sight (falling vermilion, rising blue), or by the labels of the end points — solid when both ends are in the same zone, light otherwise — which turns self-visibility into a visible pattern.

![Figure 7.3](https://complexsystemsintelligence.github.io/visibgraph/book/figures/06_visualization/plot_02_arcs_and_matrices_1.png)

Figure 7.3. Arc diagrams of the NVG of a series that switches from the logistic map to an AR(1) process, coloured by span, by slope and by SPC zone.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/06_visualization/plot_02_arcs_and_matrices.ipynb)[Example `plot_02_arcs_and_matrices.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_02_arcs_and_matrices.html)

The visibility matrix puts a dot at (ti,tj) and (tj,ti) for every edge (fig. [7.4]). It is the visibility analogue of a recurrence plot: blocks along the diagonal are stretches whose observations see each other, long horizontal and vertical lines are hubs, white crosses are barriers, and the segments of a segmentation can be overlaid as squares (figs. [6.3](https://complexsystemsintelligence.github.io/visibgraph/book/06-segmentation-and-change-detection.html#contiguous-modularity-segmentation) and [6.5](https://complexsystemsintelligence.github.io/visibgraph/book/06-segmentation-and-change-detection.html#the-nile1)). Noise gives a narrow diagonal band, chaos a band with long-range spikes, a random walk large blocks.

![Figure 7.4](https://complexsystemsintelligence.github.io/visibgraph/book/figures/06_visualization/plot_02_arcs_and_matrices_2.png)

Figure 7.4. Visibility matrices of the NVG of white noise, the logistic map and a random walk (300 values each).

### 7.4 Horizons and barriers

Two new views condense the edge set into N numbers per series. The horizon chart draws, for every observation, a horizontal bar at its height from its farthest visible neighbour in the past to the farthest in the future, [ti−h←i,ti+h→i] in time units, coloured by the total horizon; dominant peaks show as long dark bars, observations in valleys as short light ones. The barrier chart plots the barrier profile eq. ([4.3](https://complexsystemsintelligence.github.io/visibgraph/book/04-measuring-visibility-graphs.html#x6-38001r3)) of the top graph upwards and that of the bottom graph downwards: dips mark the observations that block the view, peaks in the top profile, troughs in the bottom one. Figures [7.5] and [7.6] show both for the yearly sunspot numbers 1700–1988 [[67]]: the strongest solar maxima are barriers that divide the record into epochs.

![Figure 7.5](https://complexsystemsintelligence.github.io/visibgraph/book/figures/06_visualization/plot_03_horizons_and_barriers_1.png)

Figure 7.5. Visibility horizons of the yearly sunspot numbers (NVG).

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/06_visualization/plot_03_horizons_and_barriers.ipynb)[Example `plot_03_horizons_and_barriers.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_03_horizons_and_barriers.html)

![Figure 7.6](https://complexsystemsintelligence.github.io/visibgraph/book/figures/06_visualization/plot_03_horizons_and_barriers_2.png)

Figure 7.6. Sunspot numbers and their barrier profiles: lines of sight crossing each gap in the top NVG (blue, upwards) and in the bottom NVG (vermilion, downwards).

### 7.5 Labelled views

Three views are designed for labelled graphs. plot_control_chart draws a Shewhart chart with the zones as coloured bands, the points coloured by zone, marker areas proportional to the visibility degree (hubs of the graph stand out on the chart), and rule violations as shaded windows (figs. [5.1](https://complexsystemsintelligence.github.io/visibgraph/book/05-labelled-visibility-graphs-and-statistical.html#nelson-rules-on-a-control-chart) and [5.3](https://complexsystemsintelligence.github.io/visibgraph/book/05-labelled-visibility-graphs-and-statistical.html#a-rule-window-as-a-labelled-hvg)). plot_zone_ladder (fig. [5.4](https://complexsystemsintelligence.github.io/visibgraph/book/05-labelled-visibility-graphs-and-statistical.html#zone-ladders)) puts the state transition network and the zone-aggregated visibility graph side by side on the ordered alphabet. plot_label_matrix shows a label visibility matrix — counts, densities, mean spans — or the log⁡2 enrichment of section [5.4](https://complexsystemsintelligence.github.io/visibgraph/book/05-labelled-visibility-graphs-and-statistical.html#what-the-graph-adds-visibility-enrichment) on a diverging scale.

### 7.6 The graph as a network

Drawn as a network, a visibility graph loses the time axis but shows its topology (fig. [7.7]). Force-directed layouts cluster the stretches of the series that see each other; the circular layout keeps the time order around the circle; the time layout places every node at (time, value), so that the series itself becomes the drawing. Nodes can be coloured by time, degree or label and sized by degree. plot_network draws the small weighted graphs of the package: layer graphs of multiplexes, transition networks, ordinal partition networks.

![Figure 7.7](https://complexsystemsintelligence.github.io/visibgraph/book/figures/06_visualization/plot_04_networks_1.png)

Figure 7.7. The NVG of eighty values of the logistic map in three layouts: Kamada–Kawai coloured by time, circular coloured by degree, and time layout coloured by SPC zone.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/06_visualization/plot_04_networks.ipynb)[Example `plot_04_networks.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_04_networks.html)

### 7.7 Distributions, windows and scales

plot_degree_distribution draws degree distributions on a semi-logarithmic scale, where exponential tails are straight lines, with the i.i.d. reference and optionally the fitted tail exponents (fig. [4.1](https://complexsystemsintelligence.github.io/visibgraph/book/04-measuring-visibility-graphs.html#tail-exponents-of-five-processes)); plot_motif_profile draws motif profiles as grouped bars against the exact i.i.d. profile (fig. [4.4](https://complexsystemsintelligence.github.io/visibgraph/book/04-measuring-visibility-graphs.html#sequential-motif-profiles)). For windowed analyses, plot_feature_timeline shows the standardized window features as a heatmap with detected and true change points, plot_divergence a divergence profile, plot_segmentation a series with its segments shaded, plot_modularity_profile the profile QK∗, and plot_scalogram a visibility scalogram (chapter [6](https://complexsystemsintelligence.github.io/visibgraph/book/06-segmentation-and-change-detection.html#segmentation-and-change-detection)). plot_multiplex stacks the arc diagrams of the layers of a multiplex next to their mutual information matrix (fig. [3.6](https://complexsystemsintelligence.github.io/visibgraph/book/03-the-visibility-graph-family.html#multiplex-visibility-graph)), and plot_degree_image shows a field with its degree image (fig. [3.8](https://complexsystemsintelligence.github.io/visibgraph/book/03-the-visibility-graph-family.html#image-visibility-graph)).

### 7.8 Dashboard and interactive figures

plot_dashboard collects six views of one series: lines of sight, arc diagram, visibility matrix, degree distribution with the fitted tail exponent and the i.i.d. reference, motif profile against the exact i.i.d. profile, and the relation between value and horizon. Figure [7.8] shows it for the Canadian lynx trappings 1821–1934 [[68], [69]]: a strongly non-random motif profile, a degree tail steeper than the i.i.d. reference, and the peaks of the population cycle as hubs.

![Figure 7.8](https://complexsystemsintelligence.github.io/visibgraph/book/figures/06_visualization/plot_05_dashboard_1.png)

Figure 7.8. HVG dashboard of the Canadian lynx trappings 1821–1934.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/06_visualization/plot_05_dashboard.ipynb)[Example `plot_05_dashboard.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_05_dashboard.html)

With plotly installed, visibgraph.interactive draws the series with its lines of sight as an interactive figure — zoom into a stretch, hover an observation to see its degree, label and horizons — and the arc diagram; write_html stores a figure as a self-contained page.

```
y = vg.datasets.henon_map(300, random_state=1)
G = vg.hvg(y, labels=vg.spc_zones(y), label_names=vg.SPC_ZONES.names)
try:
    from visibgraph import interactive

    fig = interactive.plotly_visibility(G, title="Hénon map: HVG (hover a point)")
    fig_arcs = interactive.plotly_arcs(G)
    # interactive.write_html(fig, "henon_hvg.html")
    print(type(fig).__name__, "with", len(fig.data), "traces")
except ImportError:
    print("plotly is not installed")

```

In a nutshell: Visualization

- Time-axis views: lines of sight, arc diagrams, horizon charts, barrier charts, control charts.
- Matrices: visibility matrix with segments; label matrices and enrichment.
- Aggregates: zone ladder, transition and layer networks.
- Distributions and scales: degree and motif profiles with exact references; feature timelines, divergence profiles, scalograms.
- Overview: dashboard; interactive plotly figures.
