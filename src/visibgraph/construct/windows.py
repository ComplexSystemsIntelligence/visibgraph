"""Sliding-window and streaming construction.

Because every visibility criterion is *hereditary* (the visibility of two nodes
depends only on the observations between them), the graph of a window of
consecutive observations is the induced subgraph of the global graph. A long
series therefore needs one global construction; the window graphs are cut out
of it (:func:`window_graphs`). :class:`OnlineHVG` updates a horizontal
visibility graph observation by observation in amortized constant time, which
suits monitoring applications.
"""

from __future__ import annotations

from collections.abc import Iterator

import numpy as np

from ..core import VisibilityGraph, as_series
from .variants import visibility_graph

__all__ = ["sliding_windows", "window_graphs", "OnlineHVG"]


def sliding_windows(n: int, width: int, step: int = 1, *, drop_last: bool = True) -> list[tuple[int, int]]:
    """Start and stop indices of windows of ``width`` observations, moved by ``step``.

    >>> sliding_windows(10, 4, 3)
    [(0, 4), (3, 7), (6, 10)]
    """
    if width < 2:
        raise ValueError("width must be at least 2")
    out = [(s, s + width) for s in range(0, n - width + 1, step)]
    if not drop_last and out and out[-1][1] < n:
        out.append((n - width, n))
    return out


def window_graphs(
    y, t=None, *, width: int, step: int = 1, kind: str = "hvg", labels=None, label_names=None, graph: VisibilityGraph | None = None, **kw
) -> Iterator[tuple[int, int, VisibilityGraph]]:
    """Yield ``(start, stop, G_window)`` for sliding windows of the series.

    The global graph is built once (or passed as ``graph``) and every window
    graph is its induced subgraph, which is exact for all hereditary kinds.
    """
    G = graph if graph is not None else visibility_graph(y, t, kind=kind, labels=labels, label_names=label_names, **kw)
    for s, e in sliding_windows(G.n_nodes, width, step):
        yield s, e, G.window(s, e)


class OnlineHVG:
    """Horizontal visibility graph grown one observation at a time.

    The stack of the :math:`O(N)` construction is kept between updates: a new
    observation pops the lower observations it can see and links to the first
    one at least as high. Each update returns the new edges; the amortized cost
    per observation is constant.

    Parameters
    ----------
    max_history : int, optional
        Forget edges older than this many observations (bounded memory); the
        stack itself is always exact.

    Examples
    --------
    >>> from visibgraph.construct import OnlineHVG
    >>> h = OnlineHVG()
    >>> for v in [3, 1, 2, 4]:
    ...     _ = h.append(v)
    >>> h.graph().edges.tolist()
    [[0, 1], [0, 2], [0, 3], [1, 2], [2, 3]]
    """

    def __init__(self, max_history: int | None = None):
        self.max_history = max_history
        self._y: list[float] = []
        self._t: list[float] = []
        self._stack: list[int] = []
        self._edges: list[tuple[int, int]] = []
        self._deg: list[int] = []

    def __len__(self) -> int:
        return len(self._y)

    def append(self, value: float, time: float | None = None) -> list[tuple[int, int]]:
        """Add an observation; return the edges ``(i, j)`` it creates (``j`` is the new node)."""
        j = len(self._y)
        v = float(value)
        if not np.isfinite(v):
            raise ValueError("observations must be finite")
        self._y.append(v)
        self._t.append(float(j if time is None else time))
        self._deg.append(0)
        new = []
        st = self._stack
        while st and self._y[st[-1]] < v:
            new.append((st.pop(), j))
        if st:
            new.append((st[-1], j))
            if self._y[st[-1]] == v:
                st.pop()
        st.append(j)
        for i, _ in new:
            self._deg[i] += 1
        self._deg[j] = len(new)
        self._edges.extend(new)
        if self.max_history is not None:
            cut = j - self.max_history
            if self._edges and self._edges[0][0] < cut:
                self._edges = [e for e in self._edges if e[0] >= cut]
        return new

    def extend(self, values) -> list[tuple[int, int]]:
        """Append several observations; return all new edges."""
        out = []
        for v in values:
            out.extend(self.append(v))
        return out

    def degree(self) -> np.ndarray:
        """Current degrees of all nodes."""
        return np.asarray(self._deg, dtype=np.int64)

    def graph(self) -> VisibilityGraph:
        """The current graph as a :class:`VisibilityGraph`."""
        y, t, _ = as_series(self._y, self._t)
        return VisibilityGraph(y, self._edges, t, kind="hvg", params={"online": True})
