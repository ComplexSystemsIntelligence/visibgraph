"""Horizontal visibility graphs (Luque et al., 2009).

Two observations see each other horizontally if every observation between them
is strictly lower than both,

.. math::

   y_k < \\min(y_i, y_j)\\qquad \\forall\\,k:\\ i<k<j.

The horizontal visibility graph (HVG) is a subgraph of the natural one, depends
only on the order relations of the data (it is invariant under every strictly
increasing transformation of the values and does not depend on the time
stamps), and can be built in :math:`O(N)` time with a stack: each new
observation is linked to the stacked observations it overtops, and to the first
one that is at least as high, which then blocks the view further back.
"""

from __future__ import annotations

import numpy as np

from ..core import VisibilityGraph, as_series

__all__ = ["horizontal_visibility_graph", "hvg", "hvg_edges"]


def hvg_edges(y: np.ndarray, max_span: int | None = None) -> np.ndarray:
    """Edges of the HVG of ``y`` (``(E, 2)`` array, :math:`i<j`) by the stack algorithm.

    The number of edges is at most :math:`2N-3`; with ``max_span`` only edges with
    :math:`j-i\\le` ``max_span`` are kept.
    """
    y = np.asarray(y, dtype=float)
    n = y.size
    ei: list[int] = []
    ej: list[int] = []
    stack: list[int] = []
    yl = y.tolist()
    for j in range(n):
        v = yl[j]
        while stack and yl[stack[-1]] < v:
            ei.append(stack.pop())
            ej.append(j)
        if stack:
            ei.append(stack[-1])
            ej.append(j)
            if yl[stack[-1]] == v:
                stack.pop()
        stack.append(j)
    e = np.column_stack([np.asarray(ei, dtype=np.int64), np.asarray(ej, dtype=np.int64)]) if ei else np.empty((0, 2), dtype=np.int64)
    if max_span is not None:
        e = e[(e[:, 1] - e[:, 0]) <= max_span]
    return e


def horizontal_visibility_graph(
    y,
    t=None,
    *,
    max_span: float | None = None,
    directed: bool = False,
    labels=None,
    label_names=None,
) -> VisibilityGraph:
    """Horizontal visibility graph (HVG) of a series.

    Parameters
    ----------
    y : array_like or pandas.Series
        The series.
    t : array_like, optional
        Time stamps; they do not change the edges of an HVG, but they are kept
        for spans, plots and export.
    max_span : float, optional
        Keep only edges with :math:`t_j-t_i\\le` ``max_span``.
    directed : bool
        Return the directed HVG (DHVG): edges point forward in time; the in- and
        out-degree distributions of the DHVG measure time irreversibility.
    labels, label_names : optional
        Node labels to attach, e.g. SPC zones (:func:`visibgraph.spc_zones`).

    Notes
    -----
    Ties are resolved by the strict criterion: an intermediate observation equal
    to the lower end point blocks the view. For a series of independent,
    identically distributed continuous values the degree distribution is
    :math:`P(k)=\\tfrac13(\\tfrac23)^{k-2}`, :math:`k\\ge2`, whatever the
    distribution, and the mean degree tends to 4.

    References
    ----------
    Luque, B., Lacasa, L., Ballesteros, F., Luque, J. (2009). Horizontal visibility
    graphs: Exact results for random time series. Phys. Rev. E 80, 046103.

    Examples
    --------
    >>> import visibgraph as vg
    >>> vg.hvg([2, 1, 1, 3]).edges.tolist()
    [[0, 1], [0, 3], [1, 2], [2, 3]]
    """
    ys, ts, index = as_series(y, t)
    e = hvg_edges(ys)
    params: dict = {}
    if max_span is not None:
        e = e[(ts[e[:, 1]] - ts[e[:, 0]]) <= max_span]
        params["max_span"] = float(max_span)
    return VisibilityGraph(ys, e, ts, kind="hvg", directed=directed, labels=labels, label_names=label_names, params=params, index=index)


hvg = horizontal_visibility_graph
