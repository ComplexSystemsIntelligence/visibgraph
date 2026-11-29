"""scikit-learn compatible transformers and baselines.

:class:`VisibilityFeatures` turns a set of series (rows of an array) into a
feature matrix of visibility-graph measures and label counts, so that graph
features can be used in any scikit-learn pipeline (scaling, selection,
classifiers, cross-validation). :class:`WERuleClassifier` is the deterministic
Western Electric rule engine wrapped as a classifier, the natural baseline for
the graph-based detection of rule violations.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable

import numpy as np

from .construct.variants import visibility_graph
from .labelled import label_features
from .measures import EXTENDED_FEATURES, PAPER_FEATURES, graph_features, motif_names, motif_profile
from .spc import classify_we
from .symbolic import SPC_ZONES, Baseline, estimate_baseline, spc_zones

try:  # scikit-learn is optional
    from sklearn.base import BaseEstimator, ClassifierMixin, TransformerMixin
except ImportError:  # pragma: no cover
    BaseEstimator = object  # type: ignore[assignment,misc]

    class TransformerMixin:  # type: ignore[no-redef]
        def fit_transform(self, X, y=None):
            return self.fit(X, y).transform(X)

    class ClassifierMixin:  # type: ignore[no-redef]
        pass


__all__ = ["VisibilityFeatures", "WERuleClassifier", "rule_label"]


def rule_label(rule: int, direction: str) -> str:
    """Class label of a WE rule violation: ``"0"`` for control, else e.g. ``"2up"``."""
    return "0" if int(rule) == 0 else f"{int(rule)}{direction}"


class VisibilityFeatures(TransformerMixin, BaseEstimator):
    """Visibility-graph features of a collection of series (scikit-learn transformer).

    Parameters
    ----------
    kind : str
        Visibility criterion.
    features : "paper", "all" or iterable of str
        Structural measures (see :func:`visibgraph.graph_features`).
    labels : None, "spc" or callable
        Append label counts: ``"spc"`` uses the eight SPC zones; a callable maps
        a series (and a baseline) to integer labels.
    baseline : "series", "mr", (mu, sigma) or None
        Baseline of the SPC zones: estimated from each series (sample standard
        deviation or moving range) or fixed.
    label_features : sequence of str
        With labels: which label-aware blocks to append, any of ``"counts"``
        (class occupancies), ``"visibility"`` (edges between classes, the
        zone-aggregated graph) and ``"transitions"`` (state transition counts);
        see :func:`visibgraph.labelled.label_features`.
    motifs : bool
        Append the size-4 motif profile.
    graph_kw : dict, optional
        Extra arguments of the graph builder (``rho``, ``alpha``, ...).

    Examples
    --------
    >>> import numpy as np
    >>> from visibgraph.ml import VisibilityFeatures
    >>> X = np.random.default_rng(0).normal(size=(5, 60))
    >>> F = VisibilityFeatures(labels="spc").fit_transform(X)
    >>> F.shape
    (5, 16)
    >>> VisibilityFeatures(features=None, labels="spc", label_features=("counts", "visibility")).fit_transform(X).shape
    (5, 44)
    """

    def __init__(self, kind: str = "hvg", features: str | Iterable[str] = "paper", labels: str | Callable | None = None,
                 baseline="series", label_features: Iterable[str] = ("counts",), motifs: bool = False, graph_kw: dict | None = None):
        self.kind = kind
        self.features = features
        self.labels = labels
        self.baseline = baseline
        self.label_features = label_features
        self.motifs = motifs
        self.graph_kw = graph_kw

    def _feature_list(self) -> list[str]:
        if self.features in (None, "none"):
            return []
        if self.features == "paper":
            return list(PAPER_FEATURES)
        if self.features == "all":
            return list(PAPER_FEATURES) + list(EXTENDED_FEATURES)
        return list(self.features)

    def fit(self, X, y=None):
        X = np.asarray(X, dtype=float)
        self.n_features_in_ = X.shape[1]
        names = self._feature_list()
        self.n_labels_ = 0
        if self.labels is not None:
            self.n_labels_ = len(SPC_ZONES.names) if self.labels == "spc" else self._n_labels(X)
            self.label_names_ = list(SPC_ZONES.names) if self.labels == "spc" else [str(c) for c in range(self.n_labels_)]
            G0 = visibility_graph(X[0], kind=self.kind, **(self.graph_kw or {}))
            names += list(label_features(G0, self._labels(X[0]), self.label_names_, include=tuple(self.label_features),
                                         n_labels=self.n_labels_))
        if self.motifs:
            names += [f"motif_{m}" for m in motif_names(4)]
        self.feature_names_out_ = np.array(names, dtype=object)
        return self

    def _n_labels(self, X) -> int:
        return int(max(np.max(self._labels(row)) for row in X[: min(len(X), 50)]) + 1)

    def _base(self, row) -> Baseline:
        if self.baseline in (None, "series"):
            return estimate_baseline(row)
        if self.baseline == "mr":
            return estimate_baseline(row, "mr")
        mu, sigma = self.baseline
        return Baseline(float(mu), float(sigma), "given")

    def _labels(self, row):
        if self.labels == "spc":
            return spc_zones(row, self._base(row))
        return np.asarray(self.labels(row), dtype=np.int64)

    def transform(self, X) -> np.ndarray:
        X = np.asarray(X, dtype=float)
        feats = self._feature_list()
        out = []
        for row in X:
            G = visibility_graph(row, kind=self.kind, **(self.graph_kw or {}))
            f = graph_features(G, feats)
            v = [f[k] for k in feats]
            if self.labels is not None:
                lf = label_features(G, self._labels(row), self.label_names_, include=tuple(self.label_features), n_labels=self.n_labels_)
                v += list(lf.values())
            if self.motifs:
                v += motif_profile(G).tolist()
            out.append(v)
        return np.nan_to_num(np.asarray(out, dtype=float), nan=0.0)

    def get_feature_names_out(self, input_features=None):
        return self.feature_names_out_


class WERuleClassifier(ClassifierMixin, BaseEstimator):
    """Western Electric rule engine as a scikit-learn classifier.

    ``predict`` returns :func:`rule_label` of :func:`visibgraph.classify_we` for every
    row, with the baseline estimated from the row (``baseline="series"``), by
    the moving range (``"mr"``) or fixed ``(mu, sigma)``. ``fit`` only records
    the classes.
    """

    def __init__(self, baseline="series"):
        self.baseline = baseline

    def fit(self, X, y=None):
        self.classes_ = np.unique(y) if y is not None else np.array(["0"])
        return self

    def predict(self, X) -> np.ndarray:
        X = np.asarray(X, dtype=float)
        out = []
        for row in X:
            if self.baseline in (None, "series"):
                b = estimate_baseline(row)
            elif self.baseline == "mr":
                b = estimate_baseline(row, "mr")
            else:
                b = Baseline(float(self.baseline[0]), float(self.baseline[1]), "given")
            out.append(rule_label(*classify_we(row, b)))
        return np.array(out, dtype=object)
