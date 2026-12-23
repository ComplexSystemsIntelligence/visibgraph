> visibgraph.ml.VisibilityFeatures is a scikit-learn transformer: it maps each row of an array (a series) to visibility-graph features and SPC label counts, so graph features can be scaled, selected, combined with other features…

Source: https://complexsystemsintelligence.github.io/visibgraph/auto_examples/07_applications/plot_03_sklearn_pipeline.html

# Visibility features in a scikit-learn pipeline

[`visibgraph.ml.VisibilityFeatures`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.VisibilityFeatures.html#visibgraph.ml.VisibilityFeatures) is a scikit-learn transformer: it maps each row of an array (a series) to visibility-graph features and SPC label counts, so graph features can be scaled, selected, combined with other features and cross-validated like any other. Here it classifies the six control chart patterns (normal, cyclic, up and down trends, up and down shifts). The parameter study makes the central point of the six-sigma approach visible: the structure of the graph alone hardly separates trends and shifts — they change the level, not the order of the values — but SPC labels computed with the *frozen* Phase-I baseline (here the known in-control mean 30 and standard deviation 2) make the task almost trivial, and the label-aware visibility and transition counts add the last bit.

```Python
import matplotlib.pyplot as plt
import numpy as np
from sklearn.ensemble import [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html#sklearn.ensemble.RandomForestClassifier)
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.model_selection import [cross_val_predict](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_predict.html#sklearn.model_selection.cross_val_predict), [cross_val_score](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_score.html#sklearn.model_selection.cross_val_score)
from sklearn.pipeline import [make_pipeline](https://scikit-learn.org/stable/modules/generated/sklearn.pipeline.make_pipeline.html#sklearn.pipeline.make_pipeline)

import visibgraph as vg
from visibgraph.ml import [VisibilityFeatures](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.VisibilityFeatures.html#visibgraph.ml.VisibilityFeatures)

```

## A pipeline and cross-validation

```Python
X, y = [vg.datasets.control_chart_patterns](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.control_chart_patterns.html#visibgraph.datasets.control_chart_patterns)(n_per_class=60, length=60, random_state=1)
pipe = [make_pipeline](https://scikit-learn.org/stable/modules/generated/sklearn.pipeline.make_pipeline.html#sklearn.pipeline.make_pipeline)([VisibilityFeatures](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.VisibilityFeatures.html#visibgraph.ml.VisibilityFeatures)(kind="hvg", features="all", labels="spc", baseline=(30.0, 2.0),
                                        label_features=("counts", "visibility", "transitions")),
                     [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html#sklearn.ensemble.RandomForestClassifier)(n_estimators=300, random_state=0))
scores = [cross_val_score](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_score.html#sklearn.model_selection.cross_val_score)(pipe, X, y, cv=5)
print(f"HVG features + frozen-baseline SPC labels: accuracy {scores.mean():.3f} ± {scores.std():.3f}")
pred = [cross_val_predict](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_predict.html#sklearn.model_selection.cross_val_predict)(pipe, X, y, cv=5)
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.6, 4.8))
[ConfusionMatrixDisplay.from_predictions](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.ConfusionMatrixDisplay.html#sklearn.metrics.ConfusionMatrixDisplay.from_predictions)(y, pred, ax=ax, cmap="Blues", colorbar=False, xticks_rotation=45)
ax.set_title("Control chart patterns: HVG + SPC-label features, RF (5-fold CV)", fontsize=9, loc="left")
fig.tight_layout()

```

![Control chart patterns: HVG + SPC-label features, RF (5-fold CV)](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_03_sklearn_pipeline_001.png)

```
HVG features + frozen-baseline SPC labels: accuracy 0.992 ± 0.011

```

## Parameter study: HVG, NVG and feature blocks

```Python
settings = {"structure only": dict(features="all"),
            "structure + motifs": dict(features="all", motifs=True),
            "+ SPC counts, baseline of each series": dict(features="all", labels="spc", baseline="series"),
            "+ SPC counts, frozen baseline": dict(features="all", labels="spc", baseline=(30.0, 2.0)),
            "label-aware only, frozen baseline": dict(features=None, labels="spc", baseline=(30.0, 2.0),
                                                     label_features=("counts", "visibility", "transitions"))}
for name, kw in settings.items():
    p = [make_pipeline](https://scikit-learn.org/stable/modules/generated/sklearn.pipeline.make_pipeline.html#sklearn.pipeline.make_pipeline)([VisibilityFeatures](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.VisibilityFeatures.html#visibgraph.ml.VisibilityFeatures)(kind="hvg", **kw), [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html#sklearn.ensemble.RandomForestClassifier)(200, random_state=0))
    print(f"{name:40s}: {[np.mean](https://numpy.org/doc/stable/reference/generated/numpy.mean.html#numpy.mean)([cross_val_score](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_score.html#sklearn.model_selection.cross_val_score)(p, X, y, cv=5)):.3f}")

```

```
structure only                          : 0.486
structure + motifs                      : 0.481
+ SPC counts, baseline of each series   : 0.494
+ SPC counts, frozen baseline           : 0.981
label-aware only, frozen baseline       : 0.992

```

**Total running time of the script:** (1 minutes 10.443 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
