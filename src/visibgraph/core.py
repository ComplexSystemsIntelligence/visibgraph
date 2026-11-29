"""The :class:`VisibilityGraph` container shared by every builder of the package.

A visibility graph of a series :math:`(t_1,y_1),\\dots,(t_N,y_N)` has one node
per observation and an edge :math:`(i,j)`, :math:`i<j`, whenever the two
observations "see" each other under a visibility criterion. Every builder of
:mod:`visibgraph.construct` returns the graph in the same compact form: the series,
the time stamps, and an ``(E, 2)`` integer array of edges with :math:`i<j`,
sorted lexicographically. Everything else (degrees, spans, weights, adjacency
matrices, NetworkX graphs, tables) is derived from these arrays on demand.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence

import numpy as np
import pandas as pd
from scipy import sparse

__all__ = ["VisibilityGraph", "EDGE_WEIGHTS", "as_series"]

#: names of the edge weights that can be derived from the geometry of an edge
EDGE_WEIGHTS = (
    "span",
    "index_span",
    "distance",
    "slope",
    "angle",
    "abs_angle",
    "view_angle",
    "abs_diff",
)


def as_series(y, t=None) -> tuple[np.ndarray, np.ndarray, pd.Index | None]:
    """Convert the input of a builder to float arrays ``(y, t)`` and an optional index.

    ``y`` may be a list, a NumPy array or a :class:`pandas.Series`; the index of a
    Series with a :class:`~pandas.DatetimeIndex` or numeric index becomes the time
    axis when ``t`` is not given (datetimes are converted to seconds since the
    first observation). Time stamps must be strictly increasing.
    """
    index = None
    if isinstance(y, pd.Series):
        index = y.index
        if t is None:
            if isinstance(index, pd.DatetimeIndex):
                t = (index - index[0]).total_seconds().to_numpy(dtype=float)
            elif pd.api.types.is_numeric_dtype(index) and not isinstance(index, pd.RangeIndex):
                t = index.to_numpy(dtype=float)
        y = y.to_numpy(dtype=float)
    y = np.asarray(y, dtype=float).ravel()
    if y.size and not np.all(np.isfinite(y)):
        raise ValueError("the series contains NaN or infinite values; impute or drop them first")
    if t is None:
        t = np.arange(y.size, dtype=float)
    else:
        t = np.asarray(t, dtype=float).ravel()
        if t.size != y.size:
            raise ValueError(f"t has {t.size} elements, y has {y.size}")
        if t.size > 1 and np.any(np.diff(t) <= 0):
            raise ValueError("time stamps must be strictly increasing")
    return y, t, index


def _sorted_edges(edges) -> np.ndarray:
    e = np.asarray(edges, dtype=np.int64).reshape(-1, 2)
    if e.size == 0:
        return np.empty((0, 2), dtype=np.int64)
    if np.any(e[:, 0] >= e[:, 1]):
        lo = np.minimum(e[:, 0], e[:, 1])
        hi = np.maximum(e[:, 0], e[:, 1])
        e = np.column_stack([lo, hi])
        e = e[e[:, 0] < e[:, 1]]
    e = np.unique(e, axis=0)  # sorts lexicographically
    return e


class VisibilityGraph:
    """Visibility graph of a (univariate) series.

    Parameters
    ----------
    y : array_like of shape (N,)
        Values of the series.
    edges : array_like of shape (E, 2)
        Node pairs; stored with :math:`i<j`, unique and lexicographically sorted.
    t : array_like of shape (N,), optional
        Strictly increasing time stamps; ``0, 1, ..., N-1`` by default.
    kind : str
        Name of the visibility criterion (``"nvg"``, ``"hvg"``, ``"lphvg"``, ...).
    directed : bool
        If True the edges are read in the direction of time, :math:`i\\to j`,
        and in- and out-degrees count links to the past and to the future.
    labels : array_like of shape (N,), optional
        Node labels (symbols), for instance SPC zone codes.
    label_names : sequence of str, optional
        Names of the integer labels.
    params : dict, optional
        Parameters of the builder (kept for reports and file export).
    index : pandas.Index, optional
        Index of the original :class:`pandas.Series`.

    Attributes
    ----------
    y, t : ndarray
        The series and its time stamps.
    edges : ndarray of shape (E, 2)
        The edges, :math:`i<j`.

    Examples
    --------
    >>> import visibgraph as vg
    >>> G = vg.hvg([3, 1, 2, 4])
    >>> G.edges.tolist()
    [[0, 1], [0, 2], [0, 3], [1, 2], [2, 3]]
    >>> G.degree().tolist()
    [3, 2, 3, 2]
    """

    def __init__(
        self,
        y,
        edges,
        t=None,
        *,
        kind: str = "custom",
        directed: bool = False,
        labels=None,
        label_names: Sequence[str] | None = None,
        params: dict | None = None,
        index=None,
    ):
        self.y, self.t, idx = as_series(y, t)
        self.index = index if index is not None else idx
        self.edges = _sorted_edges(edges)
        if self.edges.size and (self.edges.max() >= self.y.size or self.edges.min() < 0):
            raise ValueError("edge index out of range")
        self.kind = str(kind)
        self.directed = bool(directed)
        self.params = dict(params or {})
        self.labels = None
        self.label_names = None
        if labels is not None:
            self.set_labels(labels, label_names)

    # ------------------------------------------------------------------ basics
    @property
    def n_nodes(self) -> int:
        """Number of nodes :math:`N`."""
        return int(self.y.size)

    @property
    def n_edges(self) -> int:
        """Number of edges :math:`E`."""
        return int(self.edges.shape[0])

    def __len__(self) -> int:
        return self.n_nodes

    def __repr__(self) -> str:
        d = "directed " if self.directed else ""
        lab = ", labelled" if self.labels is not None else ""
        return f"VisibilityGraph({d}{self.kind}, {self.n_nodes} nodes, {self.n_edges} edges{lab})"

    def copy(self) -> VisibilityGraph:
        """A deep copy."""
        G = VisibilityGraph(
            self.y.copy(), self.edges.copy(), self.t.copy(), kind=self.kind, directed=self.directed,
            params=dict(self.params), index=self.index,
        )
        if self.labels is not None:
            G.set_labels(self.labels.copy(), self.label_names)
        return G

    def set_labels(self, labels, label_names: Sequence[str] | None = None) -> VisibilityGraph:
        """Attach node labels (in place) and return the graph.

        Labels are stored as integer codes; non-integer labels (strings) are
        encoded in order of first appearance and their names kept in
        ``label_names``.
        """
        lab = np.asarray(labels)
        if lab.shape[0] != self.n_nodes:
            raise ValueError(f"{lab.shape[0]} labels for {self.n_nodes} nodes")
        if lab.dtype.kind in "iub":
            self.labels = lab.astype(np.int64)
            self.label_names = list(label_names) if label_names is not None else None
        else:
            names = list(dict.fromkeys(lab.tolist())) if label_names is None else list(label_names)
            code = {v: k for k, v in enumerate(names)}
            self.labels = np.array([code[v] for v in lab.tolist()], dtype=np.int64)
            self.label_names = [str(v) for v in names]
        return self

    def label_of(self, i: int) -> str | int | None:
        """Label (name if available) of node ``i``."""
        if self.labels is None:
            return None
        c = int(self.labels[i])
        if self.label_names is not None and 0 <= c < len(self.label_names):
            return self.label_names[c]
        return c

    # ----------------------------------------------------------------- degrees
    def degree(self) -> np.ndarray:
        """Degrees :math:`k_i` (number of visible neighbors)."""
        if self.n_edges == 0:
            return np.zeros(self.n_nodes, dtype=np.int64)
        return np.bincount(self.edges.ravel(), minlength=self.n_nodes).astype(np.int64)

    def in_degree(self) -> np.ndarray:
        """Number of visible neighbors in the past, :math:`k^{\\leftarrow}_i=|\\{j<i:(j,i)\\in E\\}|`."""
        return np.bincount(self.edges[:, 1], minlength=self.n_nodes).astype(np.int64)

    def out_degree(self) -> np.ndarray:
        """Number of visible neighbors in the future, :math:`k^{\\rightarrow}_i=|\\{j>i:(i,j)\\in E\\}|`."""
        return np.bincount(self.edges[:, 0], minlength=self.n_nodes).astype(np.int64)

    def strength(self, weight: str | np.ndarray = "span") -> np.ndarray:
        """Weighted degree: the sum of the weights of the incident edges."""
        w = self.weight(weight)
        s = np.zeros(self.n_nodes)
        np.add.at(s, self.edges[:, 0], w)
        np.add.at(s, self.edges[:, 1], w)
        return s

    def neighbors(self, i: int) -> np.ndarray:
        """Sorted indices of the nodes visible from node ``i``."""
        e = self.edges
        return np.sort(np.concatenate([e[e[:, 0] == i, 1], e[e[:, 1] == i, 0]]))

    def has_edge(self, i: int, j: int) -> bool:
        """True if nodes ``i`` and ``j`` see each other."""
        i, j = (i, j) if i < j else (j, i)
        lo = np.searchsorted(self.edges[:, 0], i, side="left")
        hi = np.searchsorted(self.edges[:, 0], i, side="right")
        return bool(np.any(self.edges[lo:hi, 1] == j))

    # ------------------------------------------------------------ edge weights
    def spans(self, unit: str = "time") -> np.ndarray:
        """Temporal length of the edges, :math:`t_j-t_i` (``unit="time"``) or :math:`j-i` (``"index"``)."""
        i, j = self.edges[:, 0], self.edges[:, 1]
        if unit == "index":
            return (j - i).astype(float)
        return self.t[j] - self.t[i]

    def weight(self, name: str | np.ndarray | None = "span") -> np.ndarray:
        """Edge weights derived from the geometry of the edges.

        ``name`` is one of :data:`EDGE_WEIGHTS`:

        * ``"span"``: :math:`t_j-t_i`, the time over which the two observations
          see each other (the edge weight of Ferenczi, Kummer and Abonyi, 2026);
        * ``"index_span"``: :math:`j-i`;
        * ``"distance"``: Euclidean length :math:`\\sqrt{(t_j-t_i)^2+(y_j-y_i)^2}`;
        * ``"slope"``: :math:`(y_j-y_i)/(t_j-t_i)`;
        * ``"angle"``: :math:`\\arctan` of the slope, in :math:`(-\\pi/2,\\pi/2)`;
        * ``"abs_angle"``: its absolute value (weighted visibility graphs of EEG studies);
        * ``"view_angle"``: :math:`\\pi/2+\\arctan` slope, the angle to the downward vertical
          used by the parametric visibility graph;
        * ``"abs_diff"``: :math:`|y_j-y_i|`.

        An array of length :math:`E` is returned unchanged; ``None`` gives ones.
        """
        if name is None:
            return np.ones(self.n_edges)
        if not isinstance(name, str):
            w = np.asarray(name, dtype=float)
            if w.shape != (self.n_edges,):
                raise ValueError("weight array must have one value per edge")
            return w
        i, j = self.edges[:, 0], self.edges[:, 1]
        dt = self.t[j] - self.t[i]
        dy = self.y[j] - self.y[i]
        if name == "span":
            return dt.copy()
        if name == "index_span":
            return (j - i).astype(float)
        if name == "distance":
            return np.hypot(dt, dy)
        if name == "slope":
            return dy / dt
        if name == "angle":
            return np.arctan(dy / dt)
        if name == "abs_angle":
            return np.abs(np.arctan(dy / dt))
        if name == "view_angle":
            return np.pi / 2 + np.arctan(dy / dt)
        if name == "abs_diff":
            return np.abs(dy)
        if name in self.params.get("edge_attributes", {}):
            return np.asarray(self.params["edge_attributes"][name], dtype=float)
        raise ValueError(f"unknown edge weight {name!r}; choose from {EDGE_WEIGHTS}")

    # ---------------------------------------------------------------- matrices
    def adjacency(self, weight: str | np.ndarray | None = None, dense: bool = False, directed: bool | None = None):
        """Adjacency matrix (SciPy CSR by default, NumPy array with ``dense=True``).

        The matrix is symmetric unless the graph (or the ``directed`` argument)
        is directed, in which case :math:`a_{ij}` is set for :math:`i<j` only.
        """
        directed = self.directed if directed is None else directed
        w = self.weight(weight)
        i, j = self.edges[:, 0], self.edges[:, 1]
        n = self.n_nodes
        if directed:
            A = sparse.csr_matrix((w, (i, j)), shape=(n, n))
        else:
            A = sparse.csr_matrix((np.concatenate([w, w]), (np.concatenate([i, j]), np.concatenate([j, i]))), shape=(n, n))
        return A.toarray() if dense else A

    def laplacian(self, normalized: bool = False) -> np.ndarray:
        """Graph Laplacian :math:`\\mathbf{L}=\\mathbf{D}-\\mathbf{A}` (dense)."""
        A = self.adjacency(dense=True, directed=False)
        d = A.sum(1)
        if not normalized:
            return np.diag(d) - A
        with np.errstate(divide="ignore"):
            s = np.where(d > 0, 1 / np.sqrt(d), 0)
        return np.eye(self.n_nodes) - s[:, None] * A * s[None, :]

    # ------------------------------------------------------------- operations
    def window(self, start: int, stop: int) -> VisibilityGraph:
        """Graph of the consecutive nodes ``start, ..., stop-1``, renumbered from 0.

        Every visibility criterion of the package is *hereditary*: whether two
        nodes see each other depends only on the observations between them.
        The induced subgraph of a run of consecutive nodes is therefore exactly
        the visibility graph of the corresponding piece of the series, and
        sliding-window graphs can be cut out of one global graph.
        """
        start, stop = max(0, int(start)), min(self.n_nodes, int(stop))
        e = self.edges
        lo = np.searchsorted(e[:, 0], start, side="left")
        hi = np.searchsorted(e[:, 0], stop, side="left")
        sub = e[lo:hi]
        sub = sub[sub[:, 1] < stop] - start
        G = VisibilityGraph(
            self.y[start:stop], sub, self.t[start:stop], kind=self.kind, directed=self.directed,
            params={**self.params, "window": (start, stop)},
            index=self.index[start:stop] if self.index is not None else None,
        )
        if self.labels is not None:
            G.set_labels(self.labels[start:stop], self.label_names)
        return G

    def reverse(self) -> VisibilityGraph:
        """Graph of the time-reversed series (the same edges, renumbered :math:`i\\mapsto N-1-i`)."""
        n = self.n_nodes
        e = (n - 1) - self.edges[:, ::-1]
        t = self.t[-1] - self.t[::-1]
        G = VisibilityGraph(self.y[::-1], e, t, kind=self.kind, directed=self.directed, params=dict(self.params))
        if self.labels is not None:
            G.set_labels(self.labels[::-1], self.label_names)
        return G

    def union(self, other: VisibilityGraph, kind: str | None = None) -> VisibilityGraph:
        """Edges of either graph (the graphs must be built on the same series)."""
        self._check_same(other)
        return self._derive(np.vstack([self.edges, other.edges]), kind or f"{self.kind}|{other.kind}")

    def intersection(self, other: VisibilityGraph, kind: str | None = None) -> VisibilityGraph:
        """Edges common to both graphs."""
        self._check_same(other)
        a = {tuple(r) for r in self.edges.tolist()}
        e = [r for r in other.edges.tolist() if tuple(r) in a]
        return self._derive(e, kind or f"{self.kind}&{other.kind}")

    def difference(self, other: VisibilityGraph, kind: str | None = None) -> VisibilityGraph:
        """Edges of this graph that are not in ``other``."""
        self._check_same(other)
        b = {tuple(r) for r in other.edges.tolist()}
        e = [r for r in self.edges.tolist() if tuple(r) not in b]
        return self._derive(e, kind or f"{self.kind}-{other.kind}")

    def filter_edges(self, mask, kind: str | None = None) -> VisibilityGraph:
        """Keep the edges where the boolean ``mask`` is True."""
        mask = np.asarray(mask, dtype=bool)
        return self._derive(self.edges[mask], kind or self.kind)

    def _check_same(self, other: VisibilityGraph) -> None:
        if other.n_nodes != self.n_nodes:
            raise ValueError("the graphs are built on series of different lengths")

    def _derive(self, edges, kind: str) -> VisibilityGraph:
        G = VisibilityGraph(self.y, edges, self.t, kind=kind, directed=self.directed, params=dict(self.params), index=self.index)
        if self.labels is not None:
            G.set_labels(self.labels, self.label_names)
        return G

    # ----------------------------------------------------------------- export
    def to_networkx(self, weights: Iterable[str] = ("span",), node_attributes: bool = True):
        """The graph as a :class:`networkx.Graph` (or ``DiGraph`` if directed).

        Nodes are the integers ``0..N-1`` with attributes ``time``, ``value``,
        ``degree`` and, if present, ``label``; edges carry the requested weights
        (see :meth:`weight`). All attributes are plain Python scalars, so the
        graph can be written to GraphML, GEXF or JSON without loss.
        """
        import networkx as nx

        G = nx.DiGraph() if self.directed else nx.Graph()
        G.graph.update({"kind": self.kind, **{k: v for k, v in self.params.items() if isinstance(v, (int, float, str, bool))}})
        if node_attributes:
            k = self.degree()
            for i in range(self.n_nodes):
                attrs = {"time": float(self.t[i]), "value": float(self.y[i]), "degree": int(k[i])}
                if self.labels is not None:
                    attrs["label"] = str(self.label_of(i))
                G.add_node(i, **attrs)
        else:
            G.add_nodes_from(range(self.n_nodes))
        W = {w: self.weight(w) for w in (weights or ())}
        for r, (i, j) in enumerate(self.edges.tolist()):
            G.add_edge(i, j, **{w: float(v[r]) for w, v in W.items()})
        return G

    def edge_frame(self, weights: Iterable[str] = ("span", "slope")) -> pd.DataFrame:
        """Edge table: ``source``, ``target`` and the requested weights."""
        df = pd.DataFrame({"source": self.edges[:, 0], "target": self.edges[:, 1]})
        for w in weights or ():
            df[w] = self.weight(w)
        return df

    def node_frame(self) -> pd.DataFrame:
        """Node table: time, value, degree, in- and out-degree and label."""
        df = pd.DataFrame(
            {
                "time": self.t,
                "value": self.y,
                "degree": self.degree(),
                "in_degree": self.in_degree(),
                "out_degree": self.out_degree(),
            }
        )
        if self.labels is not None:
            df["label"] = [self.label_of(i) for i in range(self.n_nodes)]
        if self.index is not None:
            df.index = self.index
        return df
