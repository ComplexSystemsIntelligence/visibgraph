"""Views on the time axis: lines of sight, horizons, barriers and control charts."""

from __future__ import annotations

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.collections import LineCollection

from ..core import VisibilityGraph
from ..measures import cut_profile, horizons
from ..symbolic import SPC_ZONES, Baseline, estimate_baseline, spc_zones
from ._style import BRAND, GRAY, INK, SPAN, VERM, ZONE_COLORS, ZONE_TINTS, ax_or_new, despine, label_colors, scale

__all__ = ["plot_visibility", "plot_horizon", "plot_barriers", "plot_control_chart"]


def _sight_segments(G: VisibilityGraph, edges: np.ndarray) -> np.ndarray:
    t, y = G.t, G.y
    i, j = edges[:, 0], edges[:, 1]
    if "hvg" in G.kind:
        h = np.maximum(y[i], y[j]) if G.kind.startswith("bottom") else np.minimum(y[i], y[j])
        return np.stack([np.column_stack([t[i], h]), np.column_stack([t[j], h])], axis=1)
    return np.stack([np.column_stack([t[i], y[i]]), np.column_stack([t[j], y[j]])], axis=1)


def plot_visibility(
    G: VisibilityGraph,
    ax=None,
    *,
    style: str = "auto",
    color_by: str | np.ndarray | None = None,
    edge_color: str | None = "span",
    highlight=None,
    max_edges: int = 4000,
    linewidth: float = 0.8,
    alpha: float | None = None,
    title: str | None = None,
):
    """The series with its lines of sight.

    Natural visibility edges are drawn as straight lines between the tops of
    the observations, horizontal ones as horizontal lines at the height of the
    lower end point, bottom ones from below.

    Parameters
    ----------
    style : {"auto", "bars", "stems", "line"}
        How the observations are drawn; ``"auto"`` uses bars up to 60 points.
    color_by : None, "degree", "label" or array
        Colour of the observations.
    edge_color : "span", a colour or None
        Colour of the lines of sight: by temporal length (short light, long dark) or fixed.
    highlight : int or sequence of int, optional
        Nodes whose lines of sight are drawn in vermilion on top.
    max_edges : int
        Draw at most this many edges (the longest ones are kept).
    """
    ax = ax_or_new(ax)
    t, y = G.t, G.y
    n = G.n_nodes
    if style == "auto":
        style = "bars" if n <= 60 else ("stems" if n <= 200 else "line")
    base = min(0.0, y.min()) if style in ("bars", "stems") else None
    # observation colours
    if color_by is None:
        cols = [GRAY] * n
    elif isinstance(color_by, str) and color_by == "degree":
        k = G.degree()
        cols = plt.get_cmap("viridis")(scale(k, 0.05, 0.95))
    elif isinstance(color_by, str) and color_by == "label":
        if G.labels is None:
            raise ValueError("the graph has no labels")
        pal = label_colors(int(G.labels.max()) + 1, G.label_names)
        cols = [pal[c] for c in G.labels]
    else:
        cols = plt.get_cmap("viridis")(scale(np.asarray(color_by, float), 0.05, 0.95))
    e = G.edges
    if e.shape[0] > max_edges:
        keep = np.argsort(G.spans("index"))[-max_edges:]
        e = e[np.sort(keep)]
    segs = _sight_segments(G, e)
    if edge_color == "span":
        sp = G.t[e[:, 1]] - G.t[e[:, 0]]
        ec = SPAN(scale(np.log1p(sp), 0.0, 1.0))
    else:
        ec = edge_color or BRAND
    a = alpha if alpha is not None else (0.9 if e.shape[0] < 150 else max(0.15, 60 / np.sqrt(e.shape[0] + 1) / 6))
    lc = LineCollection(segs, colors=ec, linewidths=linewidth, alpha=a, zorder=2)
    ax.add_collection(lc)
    if style == "bars":
        width = 0.55 * (np.min(np.diff(t)) if n > 1 else 1.0)
        ax.bar(t, y - base, bottom=base, width=width, color=cols, edgecolor="white", linewidth=0.4, zorder=1)
    elif style == "stems":
        ax.vlines(t, base, y, colors=cols, linewidth=1.2, zorder=1)
        ax.scatter(t, y, s=10, c=cols, zorder=3, linewidths=0)
    else:
        ax.plot(t, y, color=GRAY, lw=0.7, zorder=1)
        ax.scatter(t, y, s=6, c=cols, zorder=3, linewidths=0)
    if highlight is not None:
        hl = np.atleast_1d(highlight)
        m = np.isin(G.edges[:, 0], hl) | np.isin(G.edges[:, 1], hl)
        ax.add_collection(LineCollection(_sight_segments(G, G.edges[m]), colors=VERM, linewidths=1.6, zorder=4))
        ax.scatter(t[hl], y[hl], s=40, color=VERM, zorder=5, edgecolor="white", linewidth=0.6)
    ax.set_xlim(t[0] - 0.02 * (t[-1] - t[0] + 1), t[-1] + 0.02 * (t[-1] - t[0] + 1))
    ax.autoscale(axis="y")
    despine(ax)
    ax.set_xlabel("time")
    ax.set_title(title if title is not None else f"{G.kind.upper()}: {n} nodes, {G.n_edges} edges", fontsize=10, loc="left")
    return ax


def plot_horizon(G: VisibilityGraph, ax=None, *, cmap=SPAN, title: str | None = None, linewidth: float | None = None):
    """Visibility horizon chart: how far every observation sees.

    For each observation a horizontal bar at its height spans from its
    farthest visible neighbor in the past to the farthest in the future; bar
    colour encodes the total horizon. Dominant peaks show as long dark bars,
    observations in a valley as short light ones. The chart condenses the
    whole edge set into :math:`N` segments and stays readable for long series.
    """
    ax = ax_or_new(ax)
    left, right = horizons(G, unit="time")
    t, y = G.t, G.y
    segs = np.stack([np.column_stack([t - left, y]), np.column_stack([t + right, y])], axis=1)
    tot = left + right
    lw = linewidth if linewidth is not None else float(np.clip(250 / G.n_nodes, 0.5, 2.2))
    lc = LineCollection(segs, colors=cmap(scale(np.log1p(tot), 0.1, 1.0)), linewidths=lw, alpha=0.85, zorder=2)
    ax.add_collection(lc)
    ax.plot(t, y, color=GRAY, lw=0.6, zorder=1)
    ax.scatter(t, y, s=5, color=INK, zorder=3, linewidths=0)
    ax.autoscale()
    despine(ax)
    ax.set_xlabel("time")
    ax.set_title(title if title is not None else f"Visibility horizons ({G.kind.upper()})", fontsize=10, loc="left")
    return ax


def plot_barriers(G: VisibilityGraph, *, bottom: VisibilityGraph | None = None, normalized: bool = False, figsize=(8, 4.2),
                  title: str | None = None):
    """Series and its visibility barrier profile (lines of sight crossing every gap).

    The lower panel shows :func:`visibgraph.cut_profile`; dips mark observations
    that block the view (dominant peaks). With a bottom graph, its profile is
    drawn downwards, so that peaks and troughs are seen together.
    """
    fig, (a1, a2) = plt.subplots(2, 1, figsize=figsize, sharex=True, gridspec_kw={"height_ratios": [1.3, 1]})
    a1.plot(G.t, G.y, color=INK, lw=0.8)
    despine(a1)
    a1.set_title(title if title is not None else "Series and visibility barrier profile", fontsize=10, loc="left")
    c = cut_profile(G, normalized)
    tm = (G.t[:-1] + G.t[1:]) / 2
    a2.fill_between(tm, 0, c, color=BRAND, alpha=0.8, step="mid", linewidth=0, label="top (peaks block)")
    if bottom is not None:
        cb = cut_profile(bottom, normalized)
        a2.fill_between(tm, 0, -cb, color=VERM, alpha=0.7, step="mid", linewidth=0, label="bottom (troughs block)")
        a2.axhline(0, color=INK, lw=0.5)
        a2.legend(frameon=False, fontsize=8, loc="upper right")
    a2.set_ylabel("crossing lines" if not normalized else "crossing fraction")
    a2.set_xlabel("time")
    despine(a2)
    fig.tight_layout()
    return fig


def plot_control_chart(
    y,
    baseline: Baseline | None = None,
    *,
    t=None,
    graph: VisibilityGraph | None = None,
    violations=None,
    size_by: str | None = "degree",
    ax=None,
    title: str | None = None,
):
    """Shewhart individuals chart with SPC zones, zone-coloured points and rule violations.

    Parameters
    ----------
    y : array_like
    baseline : Baseline, optional
        Frozen Phase-I baseline (estimated from ``y`` otherwise).
    graph : VisibilityGraph, optional
        If given (and ``size_by="degree"``), marker areas grow with the
        visibility degree: hubs of the graph stand out on the chart.
    violations : None, "we", "nelson" or DataFrame
        Rule violations to shade (output of :func:`visibgraph.western_electric`).
    """
    from ..spc import nelson_rules, western_electric

    ax = ax_or_new(ax, figsize=(8, 3.4))
    y = np.asarray(y, dtype=float)
    b = baseline or estimate_baseline(y)
    t = np.arange(y.size) if t is None else np.asarray(t)
    lo_lim, hi_lim = min(y.min(), b.mu - 3.6 * b.sigma), max(y.max(), b.mu + 3.6 * b.sigma)
    bounds = [lo_lim] + [b.mu + c * b.sigma for c in SPC_ZONES.cuts] + [hi_lim]
    for z in range(8):
        ax.axhspan(bounds[z], bounds[z + 1], color=ZONE_TINTS[z], zorder=0, linewidth=0)
        ax.text(1.005, (bounds[z] + bounds[z + 1]) / 2, SPC_ZONES.names[z], transform=ax.get_yaxis_transform(),
                fontsize=7, color=ZONE_COLORS[z], va="center")
    for c, ls in ((0, "-"), (3, "--"), (-3, "--")):
        ax.axhline(b.mu + c * b.sigma, color=INK if c == 0 else ZONE_COLORS[7], lw=0.8, ls=ls, zorder=1)
    zones = spc_zones(y, b)
    ax.plot(t, y, color=GRAY, lw=0.7, zorder=2)
    if graph is not None and size_by == "degree":
        s = scale(graph.degree(), 8, 110)
    else:
        s = np.full(y.size, 16.0)
    ax.scatter(t, y, s=s, c=[ZONE_COLORS[z] for z in zones], zorder=3, edgecolor="white", linewidth=0.4)
    if violations is not None:
        df = violations
        if isinstance(violations, str):
            df = western_electric(y, b) if violations == "we" else nelson_rules(y, b)
        for _, r in df.iterrows():
            ax.axvspan(t[int(r["start"])] - 0.5, t[int(r["end"])] + 0.5, color=VERM, alpha=0.12, zorder=0.5, linewidth=0)
            arrow = {"up": "↑", "down": "↓"}.get(r["direction"], "")
            ax.text(t[int(r["start"])], hi_lim, f"R{int(r['rule'])}{arrow}", fontsize=7, color=VERM, va="top")
    ax.set_xlim(t[0] - 1, t[-1] + 1)
    ax.set_ylim(lo_lim, hi_lim)
    despine(ax)
    ax.set_xlabel("sample")
    ax.set_title(title if title is not None else "Control chart with SPC zones", fontsize=10, loc="left")
    return ax
