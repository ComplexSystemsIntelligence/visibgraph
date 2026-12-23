# 9 Applications

> This chapter applies the toolbox to three problems of different kinds: the route to chaos of the logistic map, read off the visibility graphs of its orbits;

Source: https://complexsystemsintelligence.github.io/visibgraph/book/09-applications.html

## Chapter 9
Applications

This chapter applies the toolbox to three problems of different kinds: the route to chaos of the logistic map, read off the visibility graphs of its orbits; the monitoring of the Tennessee Eastman process with SPC-labelled and multiplex visibility graphs; and the classification of control chart patterns with visibility features in a scikit-learn pipeline. Further applications appear in earlier chapters: the Nile change point (section [6.5](https://complexsystemsintelligence.github.io/visibgraph/book/06-segmentation-and-change-detection.html#the-nile)), the sunspot cycles (section [7.4](https://complexsystemsintelligence.github.io/visibgraph/book/07-visualization.html#horizons-and-barriers)) and the lynx population (section [7.8](https://complexsystemsintelligence.github.io/visibgraph/book/07-visualization.html#dashboard-and-interactive-figures)).

### 9.1 Visibility along the route to chaos

The logistic map xt+1=rxt(1−xt) [[42]] passes through a cascade of period doublings to chaos as r grows, with periodic windows inside the chaotic band. Luque et al. [[71]] described the HVGs of its orbits — the Feigenbaum graphs — and showed that their properties follow the bifurcation structure universally. Figure [9.1] computes, for 400 values of r between 3.4 and 4, the HVG of an orbit of 4000 points after a transient. The mean degree follows the period through k¯=4(1−12T) (proposition [2.5](https://complexsystemsintelligence.github.io/visibgraph/book/02-foundations.html#x4-16007r5)): 3 for period 2, 3.5 for period 4, 3.33 in the period-3 window near r=3.83, and close to 4 in the chaotic band. The tail exponent stays below the i.i.d. value ln⁡(3∕2) throughout the chaotic region. The bifurcation diagram is recovered from the graphs alone.

![Figure 9.1](https://complexsystemsintelligence.github.io/visibgraph/book/figures/07_applications/plot_01_bifurcation_1.png)

Figure 9.1. Logistic map: bifurcation diagram (top), mean degree of the HVG of the orbit with the periodic references (middle), and HVG tail exponent withln⁡(3∕2)(bottom), against r.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/07_applications/plot_01_bifurcation.ipynb)[Example `plot_01_bifurcation.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/07_applications/plot_01_bifurcation.html)

### 9.2 Monitoring the Tennessee Eastman process

The Tennessee Eastman process [[72]] is a standard benchmark of industrial process monitoring: 52 variables (41 measurements and 11 manipulated variables) sampled every three minutes, with test runs of 960 samples in which a fault is introduced after eight hours (sample 160) [[73]]. We monitor a run with fault 1, a step in the A/C feed ratio, as follows. The Phase-I baseline of every variable is estimated on the normal training run (500 samples) with the sample standard deviation and frozen; every variable of the test run is labelled with its SPC zones; for causal windows of 20 samples three statistics are computed: the share of variables with an observation beyond the 3σ limits, the share of observations in zone A or beyond, and the average edge overlap of the multiplex HVG of the standardized variables.

![Figure 9.2](https://complexsystemsintelligence.github.io/visibgraph/book/figures/07_applications/plot_02_tennessee_eastman_1.png)

Figure 9.2. Tennessee Eastman process, fault 1: observations in zone A or beyond for the 20 most affected variables (top), shares of variables beyond the limits and of observations in zone A or beyond (middle), multiplex edge overlap (bottom); dashed: introduction of the fault.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/07_applications/plot_02_tennessee_eastman.ipynb)[Example `plot_02_tennessee_eastman.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/07_applications/plot_02_tennessee_eastman.html)

Figure [9.2] shows the result. Before the fault 5% of the variables touch a limit within a window and 4.7% of the observations lie in zone A or beyond; after the fault the shares rise to 39% and 32%, and the heatmap shows which variables leave their zones first. The multiplex edge overlap hardly changes for this fault (0.21 before, 0.22 after): the step changes the levels of many variables but not how their order structures co-vary. Across the faults shipped with the package the zone-based statistic responds most strongly to fault 6 (A feed loss) and identifies the reactor cooling water flow (XMV10) as the variable most affected by faults 4 and 11, both of which act on the reactor cooling water. Two cautions apply. Process variables are autocorrelated, which inflates run rules 2–4 that assume independent observations; zone counts with a standard-deviation baseline remain calm before the fault, while a moving-range baseline, which underestimates the variability of slowly drifting variables, produces frequent false alarms. And the statistics shown are monitoring indicators, not a fault diagnosis method; they complement multivariate statistical monitoring rather than replace it.

### 9.3 Visibility features in a pipeline

The classic control chart patterns — normal, cyclic, increasing and decreasing trends, upward and downward shifts — are a standard test of pattern recognition on control charts. With VisibilityFeatures in a scikit-learn pipeline, a random forest is cross-validated on 360 series of 60 points (fig. [9.3]). The results confirm the conclusion of chapter [5](https://complexsystemsintelligence.github.io/visibgraph/book/05-labelled-visibility-graphs-and-statistical.html#labelled-visibility-graphs-and-statistical-process-control1) from a different angle. The structural features of the HVG alone reach only 0.49 accuracy in five-fold cross-validation, adding motifs does not help, and SPC zone counts computed with a baseline estimated from each series itself do not help either (0.49): trends and shifts change the level, which neither the HVG nor a per-series baseline can see. With the zones computed from the frozen in-control baseline (mean 30, standard deviation 2) the accuracy rises to 0.98, and the label-aware features (zone counts, zone visibility and transitions) reach 0.99. The frozen Phase-I baseline, a principle of statistical process control that the six-sigma approach carries over to visibility graphs, is what makes the labels informative.

![Figure 9.3](https://complexsystemsintelligence.github.io/visibgraph/book/figures/07_applications/plot_03_sklearn_pipeline_1.png)

Figure 9.3. Confusion matrix of the six control chart patterns, HVG features with frozen-baseline SPC labels and label-aware visibility counts, random forest, five-fold cross-validation.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/visibgraph/blob/gh-pages/notebooks/auto_examples/07_applications/plot_03_sklearn_pipeline.ipynb)[Example `plot_03_sklearn_pipeline.py` in the gallery](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/07_applications/plot_03_sklearn_pipeline.html)

```
X, y = vg.datasets.control_chart_patterns(n_per_class=60, length=60, random_state=1)
pipe = make_pipeline(VisibilityFeatures(kind="hvg", features="all", labels="spc", baseline=(30.0, 2.0),
                                        label_features=("counts", "visibility", "transitions")),
                     RandomForestClassifier(n_estimators=300, random_state=0))
scores = cross_val_score(pipe, X, y, cv=5)
print(f"HVG features + frozen-baseline SPC labels: accuracy {scores.mean():.3f} ± {scores.std():.3f}")

```

In a nutshell: Applications

- Route to chaos: the mean degree of the HVG recovers the periods of the logistic map; the tail exponent marks chaos.
- Tennessee Eastman: frozen baselines and SPC zones per variable; zone statistics and multiplex overlap in causal windows.
- Control chart patterns: visibility features in a pipeline; frozen-baseline labels raise the accuracy from 0.49 to 0.99.
