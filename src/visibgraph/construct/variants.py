"""Derived members of the visibility graph family.

* :func:`parametric_visibility_graph` — the natural visibility graph restricted
  to edges whose *view angle* is below a threshold (Bezsudnov and Snarskii, 2014);
* :func:`difference_visibility_graph` — natural minus horizontal visibility
  edges (Zhu, Li and Wen, 2014): the links that need a sloping line of sight;
* :func:`bottom_visibility_graph` — visibility from below (the graph of
  :math:`-y`), which sees the troughs instead of the peaks;
* :func:`dual_perspective_visibility_graph` — the union of the top and bottom
  graphs (Zheng et al., 2021), sensitive to peaks and pits at the same time.
"""

from __future__ import annotations

import numpy as np

from ..core import VisibilityGraph, as_series
from .horizontal import horizontal_visibility_graph
from .natural import natural_visibility_graph
from .penetrable import limited_penetrable_hvg, limited_penetrable_visibility_graph

__all__ = [
    "parametric_visibility_graph",
    "pnvg",
    "difference_visibility_graph",
    "bottom_visibility_graph",
    "dual_perspective_visibility_graph",
    "visibility_graph",
    "KINDS",
]


def parametric_visibility_graph(y, t=None, *, alpha: float = np.pi / 2, directed: bool = True, **kw) -> VisibilityGraph:
    """Parametric natural visibility graph PNVG(:math:`\\alpha`).

    The natural visibility edges are oriented in the direction of time and
    kept if their view angle, the angle between the edge and the downward
    vertical, :math:`\\theta_{ij}=\\pi/2+\\arctan\\frac{y_j-y_i}{t_j-t_i}`, is
    smaller than :math:`\\alpha`. ``alpha=pi`` recovers the NVG, ``alpha=pi/2``
    keeps the descending lines of sight only. Unlike the NVG, the PNVG need not
    be connected; the number of its components as a function of :math:`\\alpha`
    characterizes the series.

    References
    ----------
    Bezsudnov, I. V., Snarskii, A. A. (2014). From the time series to the complex
    networks: The parametric natural visibility graph. Physica A 414, 53–60.
    """
    G = natural_visibility_graph(y, t, directed=directed, **kw)
    theta = G.weight("view_angle")
    H = G.filter_edges(theta < alpha, kind="pnvg")
    H.params["alpha"] = float(alpha)
    return H


pnvg = parametric_visibility_graph


def difference_visibility_graph(y, t=None, **kw) -> VisibilityGraph:
    """Difference visibility graph: edges of the NVG that are not in the HVG.

    Because the HVG is a subgraph of the NVG, the difference keeps exactly the
    lines of sight that are not horizontal-feasible; its degree sequence was
    proposed as a noise-robust feature of EEG epochs.

    References
    ----------
    Zhu, G., Li, Y., Wen, P. (2014). Analysis and classification of sleep stages based
    on difference visibility graphs from a single-channel EEG signal. IEEE J. Biomed.
    Health Inform. 18, 1813–1821.
    """
    G = natural_visibility_graph(y, t, **kw)
    H = horizontal_visibility_graph(y, t)
    return G.difference(H, kind="dvg")


def bottom_visibility_graph(y, t=None, *, kind: str = "nvg", **kw) -> VisibilityGraph:
    """Visibility graph seen from below: the graph of :math:`-y` drawn on :math:`y`.

    Peaks dominate the ordinary (top) visibility graph, troughs dominate the
    bottom one; comparing the two quantifies peak–pit asymmetry.
    """
    ys, ts, index = as_series(y, t)
    G = visibility_graph(-ys, ts, kind=kind, **kw)
    B = VisibilityGraph(ys, G.edges, ts, kind=f"bottom-{kind}", directed=G.directed, params=G.params, index=index)
    if G.labels is not None:
        B.set_labels(G.labels, G.label_names)
    return B


def dual_perspective_visibility_graph(y, t=None, *, kind: str = "nvg", **kw) -> VisibilityGraph:
    """Union of the top and bottom visibility graphs.

    The edge attribute ``perspective`` (in ``G.params["edge_attributes"]``)
    is 1 for top-only, -1 for bottom-only and 0 for edges seen from both sides
    (only adjacent observations can be seen from both sides).

    References
    ----------
    Zheng, M., Domanskyi, S., Piermarocchi, C., Mias, G. I. (2021). Visibility graph
    based temporal community detection with applications in biological time series.
    Sci. Rep. 11, 5623.
    """
    top = visibility_graph(y, t, kind=kind, **kw)
    bot = bottom_visibility_graph(y, t, kind=kind, **kw)
    U = top.union(bot, kind=f"dual-{kind}")
    tset = {tuple(r) for r in top.edges.tolist()}
    bset = {tuple(r) for r in bot.edges.tolist()}
    persp = np.array([(1 if tuple(r) in tset else 0) - (1 if tuple(r) in bset else 0) for r in U.edges.tolist()], dtype=float)
    U.params["edge_attributes"] = {"perspective": persp}
    return U


#: builders accepted by :func:`visibility_graph`
KINDS = {
    "nvg": natural_visibility_graph,
    "hvg": horizontal_visibility_graph,
    "lpvg": limited_penetrable_visibility_graph,
    "lphvg": limited_penetrable_hvg,
    "pnvg": parametric_visibility_graph,
    "dvg": difference_visibility_graph,
}


def visibility_graph(y, t=None, *, kind: str = "nvg", **kw) -> VisibilityGraph:
    """Build a visibility graph of any kind by name.

    Parameters
    ----------
    y, t : array_like
        Series and optional time stamps.
    kind : str
        ``"nvg"``, ``"hvg"``, ``"lpvg"``, ``"lphvg"``, ``"pnvg"``, ``"dvg"``,
        ``"bottom-nvg"``, ``"bottom-hvg"``, ``"dual-nvg"`` or ``"dual-hvg"``.
    **kw
        Passed to the builder (``rho``, ``alpha``, ``max_span``, ``directed``,
        ``labels``, ...).

    Examples
    --------
    >>> import visibgraph as vg
    >>> vg.visibility_graph([1, 3, 2, 4], kind="hvg")
    VisibilityGraph(hvg, 4 nodes, 4 edges)
    """
    k = kind.lower()
    if k.startswith("bottom-"):
        return bottom_visibility_graph(y, t, kind=k[7:], **kw)
    if k.startswith("dual-"):
        return dual_perspective_visibility_graph(y, t, kind=k[5:], **kw)
    if k not in KINDS:
        raise ValueError(f"unknown kind {kind!r}; choose from {sorted(KINDS)} or bottom-/dual- variants")
    return KINDS[k](y, t, **kw)
