> scikit-learn compatible transformers and baselines. VisibilityFeatures turns a set of series (rows of an array) into a feature matrix of visibility-graph measures and label counts, so that graph features can be used in any…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/ml.html

# Machine learning

scikit-learn compatible transformers and baselines.

[`VisibilityFeatures`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.VisibilityFeatures.html#visibgraph.ml.VisibilityFeatures) turns a set of series (rows of an array) into a feature matrix of visibility-graph measures and label counts, so that graph features can be used in any scikit-learn pipeline (scaling, selection, classifiers, cross-validation). [`WERuleClassifier`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.WERuleClassifier.html#visibgraph.ml.WERuleClassifier) is the deterministic Western Electric rule engine wrapped as a classifier, the natural baseline for the graph-based detection of rule violations.

The VisibilityFeatures transformer and the WERuleClassifier for scikit-learn.

## Classes

| [`VisibilityFeatures`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.VisibilityFeatures.html#visibgraph.ml.VisibilityFeatures)([kind, features, labels, ...]) | Visibility-graph features of a collection of series (scikit-learn transformer). |
|---|---|
| [`WERuleClassifier`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.WERuleClassifier.html#visibgraph.ml.WERuleClassifier)([baseline]) | Western Electric rule engine as a scikit-learn classifier. |

## Functions

| [`rule_label`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.rule_label.html#visibgraph.ml.rule_label)(rule, direction) | Class label of a WE rule violation: `"0"`for control, else e.g. `"2up"`. |
|---|---|
