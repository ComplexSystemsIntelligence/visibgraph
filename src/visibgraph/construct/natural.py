"""Natural visibility graphs (Lacasa et al., 2008).

Two observations :math:`(t_i,y_i)` and :math:`(t_j,y_j)`, :math:`i<j`, see each
other if every observation between them lies strictly below the straight line
joining them,

.. math::

   y_k < y_i + (y_j-y_i)\\,\\frac{t_k-t_i}{t_j-t_i}\\qquad \\forall\\,k:\\ i<k<j.

Equivalently, seen from node :math:`i` the slope to :math:`j` exceeds the slope
to every intermediate node. Three algorithms are provided:

* ``"dc"`` — divide and conquer (Lan et al., 2015): the maximum of a segment
  blocks every line across it, so the segment splits into two independent
  halves after the visible neighbors of the maximum have been found;
  :math:`O(N\\log N)` on average, :math:`O(N^2)` for monotone series;
* ``"scan"`` — for every node a vectorized running maximum of the slopes,
  :math:`O(N^2)` but with NumPy speed, exact for any input;
* ``"naive"`` — the definition checked for every pair, :math:`O(N^3)`; for tests.
"""

from __future__ import annotations

import numpy as np

from ..core import VisibilityGraph, as_series

__all__ = ["natural_visibility_graph", "nvg"]


def _slope_bounds(y0: float, t0: float, ys: np.ndarray, ts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Lower and upper bounds of the slopes from (t0, y0), given the rounding of the input.

    Two slopes are different only if their intervals are disjoint. Otherwise the points
    count as collinear: 0.2, 0.3, 0.4 lie on a line, although their floating-point
    differences do not.
    """
    dt = np.abs(ts - t0)
    s = (ys - y0) / dt
    # integer time stamps are exact; others carry their own rounding error
    terr = np.where(ts == np.rint(ts), 0.0, np.abs(ts)) + (0.0 if t0 == np.rint(t0) else abs(t0))
    tol = 8 * np.finfo(float).eps * (np.abs(ys) + abs(y0) + np.abs(s) * terr) / dt
    return s - tol, s + tol


def _visible_from(y0: float, t0: float, ys: np.ndarray, ts: np.ndarray) -> np.ndarray:
    """Boolean mask: which of the points (ts, ys), ordered by distance from t0, see (t0, y0)."""
    if ys.size == 0:
        return np.zeros(0, dtype=bool)
    lo, hi = _slope_bounds(y0, t0, ys, ts)
    prev = np.empty_like(hi)
    prev[0] = -np.inf
    np.maximum.accumulate(hi[:-1], out=prev[1:])
    return lo > prev


def _nvg_scan(y: np.ndarray, t: np.ndarray, max_span: float | None) -> np.ndarray:
    n = y.size
    out = []
    for i in range(n - 1):
        stop = n if max_span is None else int(np.searchsorted(t, t[i] + max_span, side="right"))
        if stop <= i + 1:
            continue
        vis = _visible_from(y[i], t[i], y[i + 1 : stop], t[i + 1 : stop])
        j = np.nonzero(vis)[0] + i + 1
        out.append(np.column_stack([np.full(j.size, i), j]))
    return np.vstack(out) if out else np.empty((0, 2), dtype=np.int64)


def _nvg_dc(y: np.ndarray, t: np.ndarray) -> np.ndarray:
    n = y.size
    out = []
    stack = [(0, n - 1)]
    while stack:
        lo, hi = stack.pop()
        if hi <= lo:
            continue
        if hi == lo + 1:
            out.append(np.array([[lo, hi]]))
            continue
        m = lo + int(np.argmax(y[lo : hi + 1]))
        if m < hi:
            vis = _visible_from(y[m], t[m], y[m + 1 : hi + 1], t[m + 1 : hi + 1])
            j = np.nonzero(vis)[0] + m + 1
            out.append(np.column_stack([np.full(j.size, m), j]))
            stack.append((m + 1, hi))
        if m > lo:
            vis = _visible_from(y[m], t[m], y[lo:m][::-1], t[lo:m][::-1])
            j = m - 1 - np.nonzero(vis)[0]
            out.append(np.column_stack([j, np.full(j.size, m)]))
            stack.append((lo, m - 1))
    return np.vstack(out) if out else np.empty((0, 2), dtype=np.int64)


def _nvg_naive(y: np.ndarray, t: np.ndarray) -> np.ndarray:
    n = y.size
    out = []
    for i in range(n - 1):
        for j in range(i + 1, n):
            if _visible_from(y[i], t[i], y[i + 1 : j + 1], t[i + 1 : j + 1])[-1]:
                out.append((i, j))
    return np.array(out, dtype=np.int64).reshape(-1, 2)


def natural_visibility_graph(
    y,
    t=None,
    *,
    method: str = "auto",
    max_span: float | None = None,
    directed: bool = False,
    labels=None,
    label_names=None,
) -> VisibilityGraph:
    """Natural visibility graph (NVG) of a series.

    Parameters
    ----------
    y : array_like or pandas.Series
        The series :math:`y_1,\\dots,y_N`.
    t : array_like, optional
        Strictly increasing time stamps (irregular sampling is allowed); the
        index positions by default, or the numeric/datetime index of a Series.
    method : {"auto", "dc", "scan", "naive"}
        Algorithm; ``"auto"`` uses divide and conquer.
    max_span : float, optional
        Keep only edges with :math:`t_j-t_i\\le` ``max_span`` (limited horizon).
        The visibility criterion itself is unchanged.
    directed : bool
        Return the directed graph (edges point forward in time).
    labels, label_names : optional
        Node labels to attach (see :meth:`VisibilityGraph.set_labels`).

    Returns
    -------
    VisibilityGraph

    References
    ----------
    Lacasa, L., Luque, B., Ballesteros, F., Luque, J., Nuño, J. C. (2008).
    From time series to complex networks: The visibility graph. PNAS 105, 4972–4975.
    Lan, X., Mo, H., Chen, S., Liu, Q., Deng, Y. (2015). Fast transformation from
    time series to visibility graphs. Chaos 25, 083105.

    Examples
    --------
    >>> import visibgraph as vg
    >>> G = vg.nvg([1, 3, 2, 4])
    >>> G.edges.tolist()
    [[0, 1], [1, 2], [1, 3], [2, 3]]
    """
    ys, ts, index = as_series(y, t)
    if method == "auto":
        method = "dc" if max_span is None else "scan"
    if method == "dc":
        e = _nvg_dc(ys, ts)
        if max_span is not None:
            e = e[(ts[e[:, 1]] - ts[e[:, 0]]) <= max_span]
    elif method == "scan":
        e = _nvg_scan(ys, ts, max_span)
    elif method == "naive":
        e = _nvg_naive(ys, ts)
        if max_span is not None:
            e = e[(ts[e[:, 1]] - ts[e[:, 0]]) <= max_span]
    else:
        raise ValueError(f"unknown method {method!r}")
    params = {"method": method}
    if max_span is not None:
        params["max_span"] = float(max_span)
    return VisibilityGraph(ys, e, ts, kind="nvg", directed=directed, labels=labels, label_names=label_names, params=params, index=index)


nvg = natural_visibility_graph
