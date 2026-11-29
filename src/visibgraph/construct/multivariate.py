"""Multiplex visibility graphs of multivariate series (Lacasa, Nicosia and Latora, 2015).

An :math:`M`-variate series :math:`\\{y^{[\\alpha]}_t\\}` maps to an
:math:`M`-layer multiplex network on the same node set (the time points):
layer :math:`\\alpha` is the visibility graph of component :math:`\\alpha`.
Two scalar measures summarize the multiplex: the *average edge overlap*

.. math::

   \\omega=\\frac{\\sum_{i<j}\\sum_\\alpha a^{[\\alpha]}_{ij}}{M\\sum_{i<j}\\bigl(1-\\prod_\\alpha(1-a^{[\\alpha]}_{ij})\\bigr)},

the expected fraction of layers that contain an edge present in at least one
layer, and the *interlayer mutual information* of the degree sequences of two
layers,

.. math::

   I_{\\alpha\\beta}=\\sum_{k,k'}P(k^{[\\alpha]}=k,k^{[\\beta]}=k')\\log\\frac{P(k,k')}{P(k)P(k')},

whose average over the pairs of layers measures how strongly the components
co-structure.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd

from ..core import VisibilityGraph
from .variants import visibility_graph

__all__ = ["MultiplexVisibilityGraph", "multiplex_visibility_graph"]


class MultiplexVisibilityGraph:
    """Layers of visibility graphs on a common time axis.

    Attributes
    ----------
    layers : list of VisibilityGraph
    names : list of str
    """

    def __init__(self, layers: Sequence[VisibilityGraph], names: Sequence[str] | None = None):
        if not layers:
            raise ValueError("at least one layer is needed")
        n = layers[0].n_nodes
        if any(L.n_nodes != n for L in layers):
            raise ValueError("all layers must have the same number of nodes")
        self.layers = list(layers)
        self.names = [str(s) for s in (names if names is not None else range(len(layers)))]

    def __len__(self) -> int:
        return len(self.layers)

    def __repr__(self) -> str:
        return f"MultiplexVisibilityGraph({len(self.layers)} layers, {self.n_nodes} nodes, kind={self.layers[0].kind})"

    @property
    def n_nodes(self) -> int:
        return self.layers[0].n_nodes

    def degrees(self) -> np.ndarray:
        """Degree matrix of shape (M, N)."""
        return np.vstack([L.degree() for L in self.layers])

    def edge_overlap(self) -> float:
        """Average edge overlap :math:`\\omega\\in[1/M,1]`."""
        M = len(self.layers)
        counts: dict[tuple[int, int], int] = {}
        for L in self.layers:
            for e in map(tuple, L.edges.tolist()):
                counts[e] = counts.get(e, 0) + 1
        if not counts:
            return float("nan")
        return float(sum(counts.values()) / (M * len(counts)))

    def pairwise_overlap(self) -> pd.DataFrame:
        """Jaccard overlap of the edge sets for every pair of layers."""
        sets = [{tuple(r) for r in L.edges.tolist()} for L in self.layers]
        M = len(sets)
        J = np.ones((M, M))
        for a in range(M):
            for b in range(a + 1, M):
                u = len(sets[a] | sets[b])
                J[a, b] = J[b, a] = len(sets[a] & sets[b]) / u if u else np.nan
        return pd.DataFrame(J, index=self.names, columns=self.names)

    def interlayer_mutual_information(self, base: float = 2.0) -> pd.DataFrame:
        """Matrix of interlayer mutual information of the degree sequences (bits by default)."""
        K = self.degrees()
        M = K.shape[0]
        I = np.zeros((M, M))
        for a in range(M):
            for b in range(a, M):
                I[a, b] = I[b, a] = _mutual_information(K[a], K[b], base)
        return pd.DataFrame(I, index=self.names, columns=self.names)

    def mean_mutual_information(self, base: float = 2.0) -> float:
        """Average :math:`I_{\\alpha\\beta}` over the pairs of distinct layers."""
        I = self.interlayer_mutual_information(base).to_numpy()
        M = I.shape[0]
        if M < 2:
            return float("nan")
        return float(I[np.triu_indices(M, 1)].mean())

    def layer_graph(self, base: float = 2.0):
        """Weighted NetworkX graph of the layers, edge weight = interlayer mutual information."""
        import networkx as nx

        I = self.interlayer_mutual_information(base)
        G = nx.Graph()
        for a in self.names:
            G.add_node(a)
        for x in range(len(self.names)):
            for z in range(x + 1, len(self.names)):
                G.add_edge(self.names[x], self.names[z], weight=float(I.iat[x, z]))
        return G

    def aggregate(self) -> VisibilityGraph:
        """Graph of the edges present in at least one layer (on the first layer's series)."""
        G = self.layers[0]
        for L in self.layers[1:]:
            G = G.union(L)
        G.kind = f"aggregate-{self.layers[0].kind}"
        return G

    def window(self, start: int, stop: int) -> MultiplexVisibilityGraph:
        """The multiplex of a window of consecutive time points."""
        return MultiplexVisibilityGraph([L.window(start, stop) for L in self.layers], self.names)


def _mutual_information(a: np.ndarray, b: np.ndarray, base: float) -> float:
    ua, ia = np.unique(a, return_inverse=True)
    ub, ib = np.unique(b, return_inverse=True)
    J = np.zeros((ua.size, ub.size))
    np.add.at(J, (ia, ib), 1)
    J /= J.sum()
    pa, pb = J.sum(1, keepdims=True), J.sum(0, keepdims=True)
    nz = J > 0
    return float(np.sum(J[nz] * np.log(J[nz] / (pa @ pb)[nz])) / np.log(base))


def multiplex_visibility_graph(Y, t=None, *, kind: str = "hvg", names: Sequence[str] | None = None, **kw) -> MultiplexVisibilityGraph:
    """Multiplex visibility graph of a multivariate series.

    Parameters
    ----------
    Y : array_like of shape (N, M) or pandas.DataFrame
        One column per component (variable).
    kind : str
        Visibility criterion of every layer (see :func:`visibility_graph`).
    names : sequence of str, optional
        Layer names; the DataFrame columns by default.

    References
    ----------
    Lacasa, L., Nicosia, V., Latora, V. (2015). Network structure of multivariate time
    series. Sci. Rep. 5, 15508.

    Examples
    --------
    >>> import numpy as np, visibgraph as vg
    >>> Y = np.random.default_rng(0).normal(size=(200, 3))
    >>> M = vg.multiplex_visibility_graph(Y, kind="hvg")
    >>> 1/3 <= M.edge_overlap() <= 1
    True
    """
    if isinstance(Y, pd.DataFrame):
        names = list(Y.columns) if names is None else names
        if t is None and not isinstance(Y.index, pd.RangeIndex):
            t = Y.index if pd.api.types.is_numeric_dtype(Y.index) else None
        Y = Y.to_numpy(dtype=float)
    Y = np.asarray(Y, dtype=float)
    if Y.ndim == 1:
        Y = Y[:, None]
    layers = [visibility_graph(Y[:, a], t, kind=kind, **kw) for a in range(Y.shape[1])]
    return MultiplexVisibilityGraph(layers, names)
