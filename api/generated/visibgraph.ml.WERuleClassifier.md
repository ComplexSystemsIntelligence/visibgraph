> Western Electric rule engine as a scikit-learn classifier. predict returns rule_label() of visibgraph.classify_we() for every row, with the baseline estimated from the row (baseline="series"), by the moving range ("mr") or fixed…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.WERuleClassifier.html

# visibgraph.ml.WERuleClassifier

classvisibgraph.ml.WERuleClassifier(*baseline='series'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/ml.html#WERuleClassifier)

Bases: [`ClassifierMixin`](https://scikit-learn.org/stable/modules/generated/sklearn.base.ClassifierMixin.html#sklearn.base.ClassifierMixin), [`BaseEstimator`](https://scikit-learn.org/stable/modules/generated/sklearn.base.BaseEstimator.html#sklearn.base.BaseEstimator)

Western Electric rule engine as a scikit-learn classifier.

`predict` returns [`rule_label()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.ml.rule_label.html#visibgraph.ml.rule_label) of `visibgraph.classify_we()` for every row, with the baseline estimated from the row (`baseline="series"`), by the moving range (`"mr"`) or fixed `(mu,sigma)`. `fit` only records the classes.
