"""Multiplex, image and dashboard views."""

from __future__ import annotations

import numpy as np
from matplotlib import pyplot as plt

from ..construct.multivariate import MultiplexVisibilityGraph
from ..construct.spatial import FieldVisibilityGraph
from ..construct.variants import visibility_graph
from ..measures import horizons
from ._style import BRAND_HEAT, GRAY, INK, ax_or_new, clean, despine
from .arcs import plot_adjacency, plot_arcs
from .distributions import plot_degree_distribution, plot_motif_profile
from .series import plot_horizon, plot_visibility

__all__ = ["plot_multiplex", "plot_degree_image", "plot_dashboard"]


def plot_multiplex(M: MultiplexVisibilityGraph, *, max_layers: int = 6, figsize=None, title: str | None = None):
    """Stacked arc diagrams of the layers and the interlayer mutual information matrix."""
    L = min(len(M), max_layers)
    figsize = figsize or (9, 1.25 * L + 1.2)
    fig = plt.figure(figsize=figsize)
    gs = fig.add_gridspec(L, 2, width_ratios=[3.2, 1.2], wspace=0.25, hspace=0.15)
    for q in range(L):
        ax = fig.add_subplot(gs[q, 0])
        plot_arcs(M.layers[q], ax=ax, title="", linewidth=0.5)
        ax.set_ylabel(M.names[q], rotation=0, ha="right", va="center", fontsize=8)
        if q < L - 1:
            ax.set_xlabel("")
            ax.set_xticklabels([])
    axm = fig.add_subplot(gs[:, 1])
    I = M.interlayer_mutual_information().iloc[:L, :L].to_numpy().copy()
    np.fill_diagonal(I, np.nan)
    im = axm.imshow(I, cmap=BRAND_HEAT)
    axm.set_xticks(range(L), M.names[:L], rotation=90, fontsize=7)
    axm.set_yticks(range(L), M.names[:L], fontsize=7)
    cb = plt.colorbar(im, ax=axm, fraction=0.046, pad=0.04)
    cb.set_label("interlayer MI (bits)", fontsize=8)
    cb.outline.set_visible(False)
    axm.set_title(f"$\\omega$={M.edge_overlap():.3f}", fontsize=9)
    fig.suptitle(title if title is not None else f"Multiplex visibility graph ({M.layers[0].kind.upper()})", fontsize=10, x=0.02, ha="left")
    return fig


def plot_degree_image(F: FieldVisibilityGraph, *, figsize=(8, 3.6), cmap_field="gray", title: str | None = None):
    """A field and its degree image side by side."""
    fig, (a, b) = plt.subplots(1, 2, figsize=figsize)
    a.imshow(F.field, cmap=cmap_field)
    clean(a)
    a.set_title("field", fontsize=9, loc="left")
    im = b.imshow(F.degree_image(), cmap="magma")
    clean(b)
    b.set_title(f"degree image ({F.kind.upper()}$_{F.directions}$)", fontsize=9, loc="left")
    cb = plt.colorbar(im, ax=b, fraction=0.046, pad=0.04)
    cb.outline.set_visible(False)
    if title:
        fig.suptitle(title, fontsize=10, x=0.02, ha="left")
    fig.tight_layout()
    return fig


def plot_dashboard(y, t=None, *, kind: str = "hvg", figsize=(11, 7.2), title: str | None = None, **kw):
    """Six-panel summary: sight lines, arcs, visibility matrix, degree distribution, motifs, horizons."""
    G = visibility_graph(y, t, kind=kind, **kw)
    fig = plt.figure(figsize=figsize)
    gs = fig.add_gridspec(3, 3, height_ratios=[1, 1, 1.1], hspace=0.6, wspace=0.35)
    plot_visibility(G, ax=fig.add_subplot(gs[0, :2]), title="Lines of sight")
    plot_adjacency(G, ax=fig.add_subplot(gs[0:2, 2]), title="Visibility matrix")
    plot_arcs(G, ax=fig.add_subplot(gs[1, :2]), title="Arc diagram")
    plot_degree_distribution(G, ax=fig.add_subplot(gs[2, 0]), fit=True, title="Degrees")
    plot_motif_profile(G, ax=fig.add_subplot(gs[2, 1]), reference="hvg" if "hvg" in kind else None, title="Motifs")
    ax = fig.add_subplot(gs[2, 2])
    left, right = horizons(G)
    ax.scatter(G.y, left + right, s=4, color=INK, alpha=0.5, linewidths=0)
    ax.set_yscale("symlog")
    ax.set_xlabel("value")
    ax.set_ylabel("horizon (steps)")
    despine(ax)
    ax.set_title("Value vs horizon", fontsize=10, loc="left")
    fig.suptitle(title if title is not None else f"Visibility dashboard ({kind.upper()}, N={G.n_nodes})", fontsize=11, x=0.02, ha="left")
    _ = (GRAY, plot_horizon, ax_or_new)
    return fig
