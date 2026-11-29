"""Distributions, profiles, feature timelines, segmentations and scalograms."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

from ..core import VisibilityGraph
from ..measures import degree_distribution, exponential_fit, hvg_iid_distribution, iid_motif_profile, motif_profile
from ._style import BRAND, CATEGORICAL, DIVERGING, GRAY, INK, VERM, ax_or_new, despine

__all__ = [
    "plot_degree_distribution",
    "plot_motif_profile",
    "plot_feature_timeline",
    "plot_divergence",
    "plot_segmentation",
    "plot_modularity_profile",
    "plot_scalogram",
]


def plot_degree_distribution(
    graphs,
    ax=None,
    *,
    which: str = "total",
    reference: str | None = "auto",
    log: bool = True,
    fit: bool = False,
    labels: Sequence[str] | None = None,
    title: str | None = None,
):
    """Degree distributions on a semi-logarithmic scale, with the i.i.d. reference.

    ``graphs`` is a graph or a list of graphs (or a dict name → graph). The
    reference :math:`P(k)=\\frac13(\\frac23)^{k-2}` of the HVG of an uncorrelated
    series is drawn as a line (``reference="auto"`` for horizontal graphs);
    straight lines on this scale are exponential tails, whose slope is
    :math:`-\\lambda`. With ``fit=True`` the fitted tail exponents are added to the legend.
    """
    ax = ax_or_new(ax, figsize=(5, 3.6))
    if isinstance(graphs, VisibilityGraph):
        graphs = {labels[0] if labels else graphs.kind.upper(): graphs}
    elif not isinstance(graphs, dict):
        graphs = {(labels[q] if labels else f"series {q + 1}"): g for q, g in enumerate(graphs)}
    kmax = 0
    for q, (name, G) in enumerate(graphs.items()):
        k, p = degree_distribution(G, which)
        m = p > 0
        lab = name
        if fit:
            lam = exponential_fit(G, which=which)["lambda"]
            lab = f"{name} ($\\lambda$={lam:.3f})"
        ax.plot(k[m], p[m], "o-", ms=3.5, lw=1, color=CATEGORICAL[q % len(CATEGORICAL)], label=lab)
        kmax = max(kmax, k[m].max())
    first = next(iter(graphs.values()))
    if reference == "auto":
        reference = "hvg" if "hvg" in first.kind and "lp" not in first.kind else None
    if reference == "hvg":
        kk = np.arange(2, kmax + 1)
        ax.plot(kk, hvg_iid_distribution(kk), color=INK, lw=1.0, ls="--", label=r"i.i.d. $\frac{1}{3}(\frac{2}{3})^{k-2}$")
    if log:
        ax.set_yscale("log")
    ax.set_xlabel("degree $k$")
    ax.set_ylabel("$P(k)$")
    despine(ax)
    ax.legend(frameon=False, fontsize=8)
    ax.set_title(title if title is not None else "Degree distribution", fontsize=10, loc="left")
    return ax


def plot_motif_profile(graphs, ax=None, *, size: int = 4, reference: str | None = "hvg", labels=None, title: str | None = None):
    """Sequential motif profiles as grouped bars, with the exact i.i.d. HVG profile as reference."""
    ax = ax_or_new(ax, figsize=(6, 3.4))
    if isinstance(graphs, VisibilityGraph):
        graphs = {graphs.kind.upper(): graphs}
    elif not isinstance(graphs, dict):
        graphs = {(labels[q] if labels else f"series {q + 1}"): g for q, g in enumerate(graphs)}
    profs = {k: motif_profile(G, size) for k, G in graphs.items()}
    if reference:
        profs = {"i.i.d.": iid_motif_profile(reference, size), **profs}
    df = pd.DataFrame(profs)
    df = df[(df > 0).any(axis=1)]
    x = np.arange(len(df))
    w = 0.8 / df.shape[1]
    for q, c in enumerate(df.columns):
        col = GRAY if c == "i.i.d." else CATEGORICAL[(q - (1 if reference else 0)) % len(CATEGORICAL)]
        ax.bar(x + (q - (df.shape[1] - 1) / 2) * w, df[c], width=w, color=col, label=c, edgecolor="white", linewidth=0.3)
    ax.set_xticks(x, [f"{{{s}}}" if s != "-" else "path" for s in df.index], fontsize=7, rotation=0)
    ax.set_xlabel(f"motif (extra edges among {size} consecutive nodes)")
    ax.set_ylabel("frequency")
    despine(ax)
    ax.legend(frameon=False, fontsize=8, ncol=min(4, df.shape[1]))
    ax.set_title(title if title is not None else f"Sequential motif profile (size {size})", fontsize=10, loc="left")
    return ax


def plot_feature_timeline(df: pd.DataFrame, columns: Sequence[str] | None = None, ax=None, *, time: str = "time",
                          boundaries=None, true=None, title: str | None = None):
    """Heatmap of standardized window features over time (rows = features)."""
    ax = ax_or_new(ax, figsize=(8, 3.2))
    if columns is None:
        columns = [c for c in df.select_dtypes("number").columns if c not in ("start", "stop", time)]
    Z = df[list(columns)].to_numpy(dtype=float)
    sd = np.nanstd(Z, 0)
    Z = (Z - np.nanmean(Z, 0)) / np.where(sd > 0, sd, 1)
    tt = df[time].to_numpy()
    im = ax.imshow(Z.T, aspect="auto", cmap=DIVERGING.reversed(), vmin=-3, vmax=3, interpolation="nearest",
                   extent=[tt[0], tt[-1], len(columns) - 0.5, -0.5])
    ax.set_yticks(range(len(columns)), [c.replace("_", " ") for c in columns], fontsize=7)
    for b in true or []:
        ax.axvline(b, color=INK, lw=1.2, ls="--")
    for b in boundaries or []:
        ax.axvline(b, color=VERM, lw=1.2)
    cb = plt.colorbar(im, ax=ax, fraction=0.025, pad=0.01)
    cb.set_label("z-score", fontsize=8)
    cb.outline.set_visible(False)
    ax.set_xlabel("time")
    ax.set_title(title if title is not None else "Window features", fontsize=10, loc="left")
    return ax


def plot_divergence(profile: pd.Series, ax=None, *, boundaries=None, true=None, title: str | None = None):
    """Divergence profile with detected (vermilion) and true (dashed) change points."""
    ax = ax_or_new(ax, figsize=(8, 2.6))
    ax.fill_between(profile.index, 0, profile.to_numpy(), color=BRAND, alpha=0.25, linewidth=0)
    ax.plot(profile.index, profile.to_numpy(), color=BRAND, lw=1)
    for b in true or []:
        ax.axvline(b, color=INK, lw=1.0, ls="--")
    for b in boundaries or []:
        ax.axvline(b, color=VERM, lw=1.2)
    despine(ax)
    ax.set_xlabel("time")
    ax.set_ylabel(profile.name or "divergence")
    ax.set_title(title if title is not None else "Divergence profile", fontsize=10, loc="left")
    return ax


def plot_segmentation(y, boundaries, ax=None, *, t=None, true=None, title: str | None = None, colors=None):
    """Series with the segments shaded in alternating colours; true change points dashed."""
    ax = ax_or_new(ax, figsize=(8, 2.8))
    y = np.asarray(y, dtype=float)
    t = np.arange(y.size) if t is None else np.asarray(t, dtype=float)
    b = [0, *[int(x) for x in sorted(boundaries)], y.size]
    cols = colors or CATEGORICAL
    for q, (a0, a1) in enumerate(zip(b[:-1], b[1:])):
        ax.axvspan(t[a0] - 0.5, t[a1 - 1] + 0.5, color=cols[q % len(cols)], alpha=0.12, linewidth=0)
        ax.plot(t[a0:a1], y[a0:a1], color=cols[q % len(cols)], lw=0.8)
    for x in true or []:
        ax.axvline(t[int(x)] if isinstance(x, (int, np.integer)) else x, color=INK, lw=1.0, ls="--")
    despine(ax)
    ax.set_xlabel("time")
    ax.set_title(title if title is not None else f"Segmentation ({len(b) - 1} segments)", fontsize=10, loc="left")
    return ax


def plot_modularity_profile(result, ax=None, *, title: str | None = None):
    """Best contiguous modularity :math:`Q^*_K` against the number of segments :math:`K`."""
    ax = ax_or_new(ax, figsize=(4.2, 3))
    p = result.profile
    ax.plot(p.index, p.to_numpy(), "o-", color=BRAND, ms=4)
    ax.plot([result.n_segments], [result.modularity], "o", color=VERM, ms=8, zorder=3)
    ax.set_xlabel("number of segments $K$")
    ax.set_ylabel("$Q^*_K$")
    despine(ax)
    ax.set_title(title if title is not None else "Contiguous modularity", fontsize=10, loc="left")
    return ax


def plot_scalogram(S: pd.DataFrame, ax=None, *, cmap=None, center: float | None = 0.0, title: str | None = None, label: str | None = None):
    """Visibility scalogram (:func:`visibgraph.scalogram`): widths on a log axis, time horizontal.

    With ``center`` the colours diverge around it (blue above, vermilion below)
    and the colour range is the 97th percentile of the absolute deviations, so
    that a few extreme windows do not wash out the picture.
    """
    ax = ax_or_new(ax, figsize=(8, 3.2))
    M = S.to_numpy(dtype=float)
    M = np.where(np.isfinite(M), M, np.nan)
    cmap = cmap or (DIVERGING if center is not None else "viridis")
    if center is not None:
        v = np.nanpercentile(np.abs(M - center), 97) if np.isfinite(M).any() else 1.0
        kw = {"vmin": center - v, "vmax": center + v}
    else:
        kw = {}
    tt = S.columns.to_numpy(dtype=float)
    w = S.index.to_numpy(dtype=float)
    im = ax.pcolormesh(tt, w, M, cmap=cmap, shading="nearest", **kw)
    ax.set_yscale("log")
    ax.set_ylabel("window width")
    ax.set_xlabel("time")
    cb = plt.colorbar(im, ax=ax, fraction=0.03, pad=0.01)
    cb.outline.set_visible(False)
    if label:
        cb.set_label(label, fontsize=8)
    despine(ax)
    ax.set_title(title if title is not None else "Visibility scalogram", fontsize=10, loc="left")
    return ax
