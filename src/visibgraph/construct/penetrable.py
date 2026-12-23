"""Limited penetrable visibility graphs (LPVG, LPHVG).

The limited penetrable variants tolerate up to :math:`\\rho` blocking
observations between two nodes (the *penetrable distance*). With
:math:`\\rho=0` they reduce to the natural and horizontal visibility graphs.
The tolerance makes the graphs robust to isolated noise spikes and links
observations over longer horizons. For a series of independent, identically
distributed continuous values the LPHVG has the exponential degree distribution

.. math::

   P(k)=\\frac{1}{2\\rho+3}\\Bigl(\\frac{2\\rho+2}{2\\rho+3}\\Bigr)^{k-2\\rho-2},\\qquad k\\ge 2\\rho+2,

with mean degree :math:`4(\\rho+1)` (Wang et al., 2018).
"""

from __future__ import annotations

import bisect
import heapq

import numpy as np

from ..core import VisibilityGraph, as_series
from .natural import _slope_bounds

__all__ = ["limited_penetrable_visibility_graph", "lpvg", "limited_penetrable_hvg", "lphvg"]


def _lphvg_edges(y: np.ndarray, rho: int, max_span: int | None) -> np.ndarray:
    n = y.size
    ei: list[np.ndarray] = []
    ej: list[np.ndarray] = []
    for i in range(n - 1):
        hi = n if max_span is None else min(n, i + max_span + 1)
        seg = y[i + 1 : hi]
        if seg.size == 0:
            continue
        ge = np.nonzero(seg >= y[i])[0]
        # beyond the (rho+1)-th observation at least as high as y_i nothing is visible
        stop = seg.size if ge.size <= rho else int(ge[rho]) + 1
        seg = seg[:stop]
        w = seg.size
        if w <= 600:
            # blockers of (i, i+1+q): earlier entries of seg >= min(y_i, seg[q])
            thr = np.minimum(y[i], seg)
            M = (seg[None, :] >= thr[:, None]) & np.tri(w, w, -1, dtype=bool)
            blockers = M.sum(1)
            q = np.nonzero(blockers <= rho)[0]
        else:
            q_list = []
            srt: list[float] = []
            for qq in range(w):
                v = seg[qq]
                m = min(y[i], v)
                nb = len(srt) - bisect.bisect_left(srt, m)
                if nb <= rho:
                    q_list.append(qq)
                bisect.insort(srt, v)
            q = np.asarray(q_list, dtype=np.int64)
        ei.append(np.full(q.size, i, dtype=np.int64))
        ej.append(q + i + 1)
    if not ei:
        return np.empty((0, 2), dtype=np.int64)
    return np.column_stack([np.concatenate(ei), np.concatenate(ej)])


def _lpvg_edges(y: np.ndarray, t: np.ndarray, rho: int, max_span: float | None) -> np.ndarray:
    n = y.size
    ei: list[int] = []
    ej: list[int] = []
    for i in range(n - 1):
        stop = n if max_span is None else int(np.searchsorted(t, t[i] + max_span, side="right"))
        lower, upper = _slope_bounds(y[i], t[i], y[i + 1 : stop], t[i + 1 : stop])
        top: list[float] = []  # min-heap of the rho+1 largest upper bounds seen so far
        for q, (lo, up) in enumerate(zip(lower.tolist(), upper.tolist(), strict=True)):
            # blockers are the earlier slopes that are not smaller beyond rounding; there
            # are at most rho of them iff fewer than rho+1 slopes were seen or the
            # smallest of the rho+1 largest upper bounds is below the lower bound of q
            if len(top) <= rho or lo > top[0]:
                ei.append(i)
                ej.append(i + 1 + q)
            if len(top) <= rho:
                heapq.heappush(top, up)
            elif up > top[0]:
                heapq.heapreplace(top, up)
    if not ei:
        return np.empty((0, 2), dtype=np.int64)
    return np.column_stack([np.asarray(ei, dtype=np.int64), np.asarray(ej, dtype=np.int64)])


def limited_penetrable_hvg(
    y, t=None, *, rho: int = 1, max_span: int | None = None, directed: bool = False, labels=None, label_names=None
) -> VisibilityGraph:
    """Limited penetrable horizontal visibility graph (LPHVG).

    Nodes :math:`i<j` are linked if at most :math:`\\rho` intermediate
    observations satisfy :math:`y_k\\ge\\min(y_i,y_j)`.

    Parameters
    ----------
    y, t : array_like
        Series and optional time stamps.
    rho : int
        Penetrable distance :math:`\\rho\\ge0`; ``rho=0`` gives the HVG.
    max_span : int, optional
        Maximum index distance :math:`j-i` of an edge (speeds up long series).
    directed, labels, label_names : optional
        As for :func:`horizontal_visibility_graph`.

    References
    ----------
    Zhou, T.-T., Jin, N.-D., Gao, Z.-K., Luo, Y.-B. (2012). Limited penetrable
    visibility graph for establishing complex network from time series. Acta
    Physica Sinica 61, 030506. Wang, M. et al. (2018). Exact results of the limited
    penetrable horizontal visibility graph associated to random time series and its
    application. Sci. Rep. 8, 5130.

    Examples
    --------
    >>> import visibgraph as vg
    >>> vg.lphvg([3, 1, 2, 0, 4], rho=1).n_edges > vg.hvg([3, 1, 2, 0, 4]).n_edges
    True
    """
    if rho < 0:
        raise ValueError("rho must be non-negative")
    ys, ts, index = as_series(y, t)
    e = _lphvg_edges(ys, int(rho), max_span)
    return VisibilityGraph(
        ys, e, ts, kind="lphvg", directed=directed, labels=labels, label_names=label_names,
        params={"rho": int(rho), **({"max_span": max_span} if max_span else {})}, index=index,
    )


def limited_penetrable_visibility_graph(
    y, t=None, *, rho: int = 1, max_span: float | None = None, directed: bool = False, labels=None, label_names=None
) -> VisibilityGraph:
    """Limited penetrable (natural) visibility graph (LPVG).

    Nodes :math:`i<j` are linked if at most :math:`\\rho` intermediate
    observations lie on or above the line joining them. Seen from node
    :math:`i` this means that fewer than :math:`\\rho+1` intermediate slopes are
    at least as large as the slope to :math:`j`; the algorithm keeps the
    :math:`\\rho+1` largest slopes in a heap, :math:`O(N^2\\log\\rho)`.

    Parameters
    ----------
    y, t : array_like
        Series and optional time stamps.
    rho : int
        Penetrable distance; ``rho=0`` gives the natural visibility graph.
    max_span : float, optional
        Maximum time distance of an edge.

    References
    ----------
    Zhou, T.-T., Jin, N.-D., Gao, Z.-K., Luo, Y.-B. (2012). Acta Physica Sinica 61, 030506.
    Gao, Z.-K., Cai, Q., Yang, Y.-X., Dang, W.-D., Zhang, S.-S. (2016). Multiscale limited
    penetrable horizontal visibility graph for analyzing nonlinear time series.
    Sci. Rep. 6, 35622.
    """
    if rho < 0:
        raise ValueError("rho must be non-negative")
    ys, ts, index = as_series(y, t)
    e = _lpvg_edges(ys, ts, int(rho), max_span)
    return VisibilityGraph(
        ys, e, ts, kind="lpvg", directed=directed, labels=labels, label_names=label_names,
        params={"rho": int(rho), **({"max_span": max_span} if max_span else {})}, index=index,
    )


lphvg = limited_penetrable_hvg
lpvg = limited_penetrable_visibility_graph
