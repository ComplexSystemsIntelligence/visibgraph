"""Network drawings: the graph itself, zone ladders, transition and layer graphs."""

from __future__ import annotations

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

from ..core import VisibilityGraph
from ..labelled import label_aggregated_graph, state_transition_network
from ._style import BRAND, GRAY, INK, SPAN, ax_or_new, clean, label_colors, scale

__all__ = ["plot_graph", "plot_zone_ladder", "plot_network"]


def plot_graph(
    G: VisibilityGraph,
    ax=None,
    *,
    layout: str = "kamada_kawai",
    color_by: str | None = "time",
    size_by: str | None = "degree",
    with_labels: bool = False,
    seed: int = 0,
    title: str | None = None,
):
    """Draw the visibility graph as a network.

    ``layout``: ``"kamada_kawai"``, ``"spring"``, ``"circle"`` (nodes on a
    circle in time order) or ``"time"`` (x = time, y = value — the series itself).
    ``color_by``: ``"time"``, ``"degree"``, ``"label"`` or None.
    """
    import networkx as nx

    ax = ax_or_new(ax, figsize=(5, 4.4))
    H = G.to_networkx(weights=(), node_attributes=False)
    if layout == "kamada_kawai":
        pos = nx.kamada_kawai_layout(H)
    elif layout == "spring":
        pos = nx.spring_layout(H, seed=seed)
    elif layout == "circle":
        ang = 2 * np.pi * np.arange(G.n_nodes) / G.n_nodes
        pos = {v: (np.sin(a), np.cos(a)) for v, a in zip(range(G.n_nodes), ang)}
    elif layout == "time":
        pos = {v: (G.t[v], G.y[v]) for v in range(G.n_nodes)}
    else:
        raise ValueError(f"unknown layout {layout!r}")
    k = G.degree()
    if color_by == "time":
        cols = plt.get_cmap("viridis")(scale(G.t, 0.0, 1.0))
    elif color_by == "degree":
        cols = plt.get_cmap("magma_r")(scale(k, 0.15, 0.85))
    elif color_by == "label":
        pal = label_colors(int(G.labels.max()) + 1, G.label_names)
        cols = [pal[c] for c in G.labels]
    else:
        cols = BRAND
    sizes = scale(k, 12, 160) if size_by == "degree" else 30
    nx.draw_networkx_edges(H, pos, ax=ax, edge_color=GRAY, width=0.5, alpha=0.6)
    nx.draw_networkx_nodes(H, pos, ax=ax, node_color=cols, node_size=sizes, edgecolors="white", linewidths=0.4)
    if with_labels:
        nx.draw_networkx_labels(H, pos, ax=ax, font_size=6, font_color=INK)
    clean(ax, equal=layout != "time")
    ax.set_title(title if title is not None else f"{G.kind.upper()} as a network", fontsize=10, loc="left")
    return ax


def plot_zone_ladder(
    G: VisibilityGraph,
    ax=None,
    *,
    show: str = "both",
    unit: str = "index",
    min_count: int = 1,
    title: str | None = None,
):
    """Zone ladder: label classes stacked in their natural order, visibility and transitions as arcs.

    The classes (for SPC zones LCL at the bottom, UCL at the top) form a
    vertical ladder; node area is the occupancy. Arcs on the right are the
    zone-aggregated visibility edges (width = number of edges, colour = mean
    span, light = short, dark = long); a loop on the right marks the
    self-visibility of a class, annotated with the number of edges and their
    mean span. Arcs on the left are the transitions between consecutive
    observations (width = frequency), loops on the left persistence. The
    picture puts the two aggregate networks of Ferenczi, Kummer and Abonyi
    (2026) side by side in one frame of reference.

    Parameters
    ----------
    show : {"both", "visibility", "transitions"}
    min_count : int
        Hide aggregated edges with fewer edges than this.
    """
    ax = ax_or_new(ax, figsize=(6.4, 5.6))
    if G.labels is None:
        raise ValueError("the graph has no labels")
    names = G.label_names or [str(c) for c in range(int(G.labels.max()) + 1)]
    L = len(names)
    pal = label_colors(L, names)
    occ = np.bincount(G.labels, minlength=L)
    ys = {names[c]: c for c in range(L)}
    r_node = scale(np.sqrt(occ), 0.13, 0.36, vmin=0)
    x0 = 0.42  # where arcs leave the ladder
    span_x = 0.42 * (L - 1) / 2 + x0 + 1.3

    def arc(ya, yb, side, lw, col, alpha, arrow=False):
        dy = yb - ya
        rad = (0.42 if side > 0 else -0.42) * (1 if dy > 0 else -1) if arrow else 0.42 * side
        if not arrow and dy < 0:
            ya, yb = yb, ya
        style = "-|>,head_length=3.5,head_width=2.2" if arrow else "-"
        ax.add_patch(FancyArrowPatch((side * x0, ya), (side * x0, yb), connectionstyle=f"arc3,rad={rad}", arrowstyle=style,
                                     lw=lw, color=col, alpha=alpha, zorder=1, shrinkA=0, shrinkB=1))

    if show in ("both", "visibility"):
        A = label_aggregated_graph(G, unit=unit)
        cnt = [d["count"] for _, _, d in A.edges(data=True)]
        vmax = max(cnt) if cnt else 1
        spans = [d["mean_span"] for _, _, d in A.edges(data=True)]
        smax = max(spans) if spans else 1
        for a, b, d in A.edges(data=True):
            if d["count"] < min_count:
                continue
            lw = 0.5 + 5.0 * d["count"] / vmax
            col = SPAN(scale(np.log1p(d["mean_span"]), 0.15, 1.0, 0, np.log1p(smax)))
            if a == b:
                ax.add_patch(Circle((x0 + 0.2, ys[a]), 0.2, fill=False, edgecolor=col, lw=lw, zorder=2))
                ax.text(span_x, ys[a], f"{d['count']} | {d['mean_span']:.1f}", fontsize=6.5, va="center", ha="right", color=INK)
            else:
                arc(ys[a], ys[b], +1, lw, col, 0.85)
    if show in ("both", "transitions"):
        S = state_transition_network(G.labels, names)
        cnt = [d["count"] for _, _, d in S.edges(data=True)]
        tmax = max(cnt) if cnt else 1
        for a, b, d in S.edges(data=True):
            lw = 0.5 + 5.0 * d["count"] / tmax
            if a == b:
                ax.add_patch(Circle((-x0 - 0.2, ys[a]), 0.2, fill=False, edgecolor=GRAY, lw=lw, zorder=2))
                ax.text(-span_x, ys[a], f"{d['count']}", fontsize=6.5, va="center", ha="left", color=INK)
            else:
                arc(ys[a], ys[b], -1, lw, GRAY, 0.75, arrow=True)
    for c in range(L):
        ax.add_patch(Circle((0, c), r_node[c] if occ[c] else 0.09, facecolor=pal[c] if occ[c] else "white",
                            edgecolor=pal[c], lw=1.0, zorder=4))
        ax.text(0, c, names[c], ha="center", va="center", fontsize=7 if occ[c] else 5.5,
                color="white" if occ[c] else pal[c], zorder=5, fontweight="bold")
    ax.set_xlim(-span_x if show != "visibility" else -0.8, span_x if show != "transitions" else 0.8)
    ax.set_ylim(-0.7, L - 0.3)
    ax.set_aspect("equal")
    clean(ax)
    if show == "both":
        ax.text(-span_x, L - 0.45, "transitions\n(loops: count)", ha="left", va="center", fontsize=7, color=GRAY)
        ax.text(span_x, L - 0.45, "visibility\n(loops: edges | mean span)", ha="right", va="center", fontsize=7, color=BRAND)
    ax.set_title(title if title is not None else "Zone ladder (node area = occupancy)", fontsize=10, loc="left")
    return ax


def plot_network(H, ax=None, *, weight: str = "weight", layout: str = "circle", node_color=BRAND, title: str | None = None, seed: int = 0):
    """Draw a small weighted NetworkX graph (layer graph, transition network, ordinal partition network)."""
    import networkx as nx

    ax = ax_or_new(ax, figsize=(4.6, 4.2))
    pos = nx.circular_layout(H) if layout == "circle" else nx.spring_layout(H, seed=seed, weight=weight)
    w = np.array([d.get(weight, 1.0) for _, _, d in H.edges(data=True)], dtype=float)
    widths = scale(w, 0.5, 5.0) if w.size else 1
    sizes = [300 + 10 * H.nodes[v].get("count", 0) ** 0.5 for v in H.nodes]
    nx.draw_networkx_edges(H, pos, ax=ax, width=widths, edge_color=GRAY, alpha=0.75,
                           arrows=H.is_directed(), arrowsize=8, connectionstyle="arc3,rad=0.12" if H.is_directed() else "arc3")
    nx.draw_networkx_nodes(H, pos, ax=ax, node_color=node_color, node_size=sizes, edgecolors="white")
    nx.draw_networkx_labels(H, pos, ax=ax, font_size=7, font_color="white")
    clean(ax, equal=True)
    if title:
        ax.set_title(title, fontsize=10, loc="left")
    return ax
