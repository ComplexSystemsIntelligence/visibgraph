> Concatenation of segments with different dynamics; returns the series and the true change points.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.regime_switching.html

# visibgraph.datasets.regime_switching

visibgraph.datasets.regime_switching(*lengths=(200,200,200,200)*, *regimes=('noise','ar','chaos','periodic')*, ***, *scale=True*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/datasets/generators.html#regime_switching)

Concatenation of segments with different dynamics; returns the series and the true change points.

Regimes: `"noise"` (Gaussian), `"ar"` (AR(1), $\phi=0.9$), `"antiar"` ($\phi=-0.7$), `"chaos"` (logistic map), `"henon"`, `"periodic"` (period 7 plus noise), `"fgn"` ($H=0.85$), `"walk"` (random walk). With `scale=True` every segment is standardized, so that the regimes differ in temporal organization only, not in mean or variance — the hard case for level-based detectors.

## Examples using `visibgraph.datasets.regime_switching`

!

[Window features and change points](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_01_window_features.html)

Window features and change points

!

[Divergence profile](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_02_divergence.html)

Divergence profile

!

[Optimal contiguous modularity segmentation](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_03_modularity_dp.html)

Optimal contiguous modularity segmentation

!

[Comparing the segmentation methods](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_04_comparison.html)

Comparing the segmentation methods

!

[Visibility scalogram](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_05_scalogram.html)

Visibility scalogram

!

[Arc diagrams and visibility matrices](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/06_visualization/plot_02_arcs_and_matrices.html)

Arc diagrams and visibility matrices
