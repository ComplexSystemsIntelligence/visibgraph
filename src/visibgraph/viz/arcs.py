"""Arc diagrams and visibility matrices."""

from __future__ import annotations

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Rectangle

from ..core import VisibilityGraph
from ..labelled import label_enrichment, label_visibility_matrix
from ._style import BRAND, BRAND_HEAT, DIVERGING, GRAY, INK, SPAN, ax_or_new, clean, despine, label_colors, scale, text_color

__all__ = ["plot_arcs", "plot_adjacency", "plot_label_matrix"]


def _arc(x0: float, x1: float, h: float, n: int = 24, up: bool = True) -> np.ndarray:
    th = np.linspace(0, np.pi, n)
    xm, r = (x0 + x1) / 2, (x1 - x0) / 2
    return np.column_stack([xm - r * np.cos(th), (1 if up else -1) * h * np.sin(th)])


def plot_arcs(
    G: VisibilityGraph,
    ax=None,
    *,
    color_by: str | None = "span",
    show_series: bool = True,
    max_edges: int = 3000,
    linewidth: float = 0.7,
    alpha: float | None = None,
    title: str | None = None,
):
    """Arc diagram: nodes on the time axis, every edge an arc whose height grows with its span.

    Long-range visibility (hubs, barriers) dominates the picture while the dense
    short-range structure forms a low band. With ``show_series`` the series is
    drawn above the axis and the arcs below, so peaks and their reach can be
    matched. ``color_by``: ``"span"``, ``"label"`` (colour of the earlier end
    point's class; self-visibility of a class is drawn solid, mixed pairs
    lighter), ``"slope"`` or None.
    """
    ax = ax_or_new(ax, figsize=(8, 3.6))
    t = G.t
    e = G.edges
    if e.shape[0] > max_edges:
        keep = np.argsort(G.spans("index"))[-max_edges:]
        e = e[np.sort(keep)]
    sp = t[e[:, 1]] - t[e[:, 0]]
    T = (t[-1] - t[0]) or 1.0
    hmax = 1.0
    heights = hmax * np.sqrt(sp / T)
    segs = [_arc(t[i], t[j], h, up=not show_series) for (i, j), h in zip(e.tolist(), heights)]
    if color_by == "span":
        cols = SPAN(scale(np.log1p(sp), 0.05, 1.0))
    elif color_by == "slope":
        s = (G.y[e[:, 1]] - G.y[e[:, 0]]) / sp
        cols = DIVERGING(scale(np.arctan(s), 0.0, 1.0, -np.pi / 2, np.pi / 2))
    elif color_by == "label":
        if G.labels is None:
            raise ValueError("the graph has no labels")
        pal = label_colors(int(G.labels.max()) + 1, G.label_names)
        li, lj = G.labels[e[:, 0]], G.labels[e[:, 1]]
        import matplotlib.colors as mcolors

        cols = [mcolors.to_rgba(pal[a], 0.95 if a == b else 0.35) for a, b in zip(li, lj)]
    else:
        cols = BRAND
    a = alpha if alpha is not None else (0.85 if len(segs) < 200 else 0.5)
    ax.add_collection(LineCollection(segs, colors=cols, linewidths=linewidth, alpha=a if color_by != "label" else None))
    if show_series:
        yy = G.y
        ys = scale(yy, 0.08, 0.75 * hmax)
        ax.plot(t, ys, color=INK, lw=0.8, zorder=3)
        ax.scatter(t, ys, s=6, color=INK, zorder=4, linewidths=0)
        ax.axhline(0, color=GRAY, lw=0.5)
        ax.set_ylim(-hmax * 1.05, 0.8 * hmax)
    else:
        ax.set_ylim(0, hmax * 1.05)
    ax.set_xlim(t[0], t[-1])
    despine(ax, keep=("bottom",))
    ax.set_yticks([])
    ax.set_xlabel("time")
    ax.set_title(title if title is not None else f"Arc diagram ({G.kind.upper()}, {G.n_edges} edges)", fontsize=10, loc="left")
    return ax


def plot_adjacency(
    G: VisibilityGraph,
    ax=None,
    *,
    segments=None,
    color_by: str | None = "span",
    markersize: float | None = None,
    title: str | None = None,
):
    """Visibility matrix: a dot at :math:`(t_i,t_j)` and :math:`(t_j,t_i)` for every edge.

    The picture is the visibility analogue of a recurrence plot: blocks along
    the diagonal are stretches whose observations see each other, long
    horizontal and vertical lines are hubs, white crosses are barriers.
    ``segments`` (change points) are drawn as squares along the diagonal.
    """
    ax = ax_or_new(ax, figsize=(4.4, 4.2))
    t = G.t
    i, j = G.edges[:, 0], G.edges[:, 1]
    ms = markersize if markersize is not None else float(np.clip(1800 / max(G.n_nodes, 1), 0.3, 12))
    if color_by == "span":
        c = SPAN(scale(np.log1p(t[j] - t[i]), 0.1, 1.0))
        c = np.vstack([c, c])
    else:
        c = BRAND
    ax.scatter(np.r_[t[i], t[j]], np.r_[t[j], t[i]], s=ms, c=c, marker="s", linewidths=0)
    ax.plot([t[0], t[-1]], [t[0], t[-1]], color=GRAY, lw=0.4)
    if segments is not None:
        b = [0, *[int(s) for s in segments], G.n_nodes]
        for a0, a1 in zip(b[:-1], b[1:]):
            x0, x1 = t[a0], t[a1 - 1]
            ax.add_patch(Rectangle((x0, x0), x1 - x0, x1 - x0, fill=False, edgecolor="#D55E00", lw=1.2))
    ax.set_xlim(t[0], t[-1])
    ax.set_ylim(t[-1], t[0])
    ax.set_aspect("equal")
    despine(ax)
    ax.set_xlabel("time")
    ax.set_ylabel("time")
    ax.set_title(title if title is not None else f"Visibility matrix ({G.kind.upper()})", fontsize=10, loc="left")
    return ax


def plot_label_matrix(G: VisibilityGraph, ax=None, *, statistic: str = "enrichment", annotate: bool = True, title: str | None = None):
    """Heatmap of visibility between label classes.

    ``statistic="enrichment"`` shows :math:`\\log_2` of observed over expected
    edges under random relabelling (vermilion = less, blue = more visibility
    than the label frequencies imply); ``"count"``, ``"density"`` or
    ``"mean_span"`` show :func:`visibgraph.label_visibility_matrix`.
    """
    ax = ax_or_new(ax, figsize=(4.6, 4.0))
    names = G.label_names or [str(c) for c in range(int(G.labels.max()) + 1)]
    present = sorted(set(G.labels.tolist()))
    names_p = [names[c] for c in present]
    if statistic == "enrichment":
        df = label_enrichment(G)
        L = len(names_p)
        M = np.full((L, L), np.nan)
        pos = {nm: k for k, nm in enumerate(names_p)}
        for _, r in df.iterrows():
            a, b = pos[r["a"]], pos[r["b"]]
            M[a, b] = M[b, a] = r["log2_ratio"]
        v = np.nanmax(np.abs(M)) if np.isfinite(M).any() else 1.0
        im = ax.imshow(M, cmap=DIVERGING, vmin=-v, vmax=v)
        cbl = "log2 observed / expected"
    else:
        M = label_visibility_matrix(G, statistic=statistic).loc[names_p, names_p].to_numpy()
        im = ax.imshow(M, cmap=BRAND_HEAT)
        cbl = statistic.replace("_", " ")
    if annotate and len(names_p) <= 10:
        for a in range(len(names_p)):
            for b in range(len(names_p)):
                if np.isfinite(M[a, b]):
                    col = text_color(im.cmap(im.norm(M[a, b])))
                    txt = f"{M[a, b]:.1f}" if statistic != "count" else f"{int(M[a, b])}"
                    ax.text(b, a, txt, ha="center", va="center", fontsize=7, color=col)
    ax.set_xticks(range(len(names_p)), names_p, fontsize=8)
    ax.set_yticks(range(len(names_p)), names_p, fontsize=8)
    for s in ax.spines.values():
        s.set_visible(False)
    cb = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cb.set_label(cbl, fontsize=8)
    cb.outline.set_visible(False)
    ax.set_title(title if title is not None else "Visibility between label classes", fontsize=10, loc="left")
    return ax


_ = clean  # re-exported helper
