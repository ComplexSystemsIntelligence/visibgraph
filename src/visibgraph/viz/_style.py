"""Shared palette and drawing helpers of the static visualizations.

The palette is the house style of the ComplexSystemsIntelligence toolboxes:
Pannon blue for structure, the colour-blind-safe Okabe–Ito colours for
categories, gray for context. SPC zones get a severity scale that is the same
on both sides of the centre line (C green, B amber, A vermilion, beyond the
limits wine red), lighter below the centre line than above.
"""

from __future__ import annotations

import matplotlib.colors as mcolors
import numpy as np
from matplotlib import pyplot as plt

OKABE_ITO = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#F0E442"]
EXTRA = ["#1B9E9E", "#8C6BB1", "#B2742F", "#5A8F29", "#C2185B", "#3B6FB6", "#E07B91", "#6E7F80"]
CATEGORICAL = OKABE_ITO + EXTRA

BRAND = "#285780"
NAVY = "#14304A"
INK = "#1F2A36"
GRAY = "#8A96A3"
LIGHT = "#D9DEE4"
PAPER = "#F4F6F8"
VERM = "#D55E00"
GREEN = "#009E73"
AMBER = "#E69F00"
WINE = "#7A0019"

#: colours of the eight SPC zones LCL, A-, B-, C-, C+, B+, A+, UCL
ZONE_COLORS = ["#A3324F", "#E58A4E", "#F0BE5A", "#66C2A5", GREEN, AMBER, VERM, WINE]
#: light tints of the zones for chart backgrounds
ZONE_TINTS = ["#EBC9D1", "#F8DCCB", "#FBEBC9", "#D6EEE5", "#CDEBDF", "#F9E4BB", "#F6D2BD", "#E3BFC8"]

BRAND_SEQ = mcolors.LinearSegmentedColormap.from_list("visibgraph_seq", ["#CFE3F3", "#7FB2DA", BRAND, NAVY])
BRAND_HEAT = mcolors.LinearSegmentedColormap.from_list("visibgraph_heat", ["#FFFFFF", "#CFE3F3", "#7FB2DA", BRAND, NAVY])
DIVERGING = mcolors.LinearSegmentedColormap.from_list("visibgraph_div", ["#D55E00", "#F3E6DC", "#FFFFFF", "#DCE7F2", "#0072B2"])
#: span colormap: short lines of sight light, long ones dark
SPAN = mcolors.LinearSegmentedColormap.from_list("visibgraph_span", ["#9CC3E6", "#3C7FB5", BRAND, NAVY])


def ax_or_new(ax=None, figsize=(7.0, 3.2)):
    if ax is None:
        _, ax = plt.subplots(figsize=figsize)
    return ax


def despine(ax, keep=("left", "bottom")):
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(s in keep)
    return ax


def clean(ax, equal: bool = False):
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    if equal:
        ax.set_aspect("equal")
    return ax


def scale(values, lo: float, hi: float, vmin=None, vmax=None) -> np.ndarray:
    """Linear rescaling of ``values`` to ``[lo, hi]`` (constant input → midpoint)."""
    v = np.asarray(values, dtype=float)
    a = np.nanmin(v) if vmin is None else vmin
    b = np.nanmax(v) if vmax is None else vmax
    if not np.isfinite(a) or not np.isfinite(b) or b - a < 1e-12:
        return np.full(v.shape, (lo + hi) / 2)
    return lo + (np.clip(v, a, b) - a) / (b - a) * (hi - lo)


def label_colors(n: int, names=None) -> list[str]:
    """Colours of ``n`` label classes: SPC zone colours for the eight zones, Okabe–Ito otherwise."""
    if names is not None and list(names) == ["LCL", "A-", "B-", "C-", "C+", "B+", "A+", "UCL"]:
        return list(ZONE_COLORS)
    return [CATEGORICAL[k % len(CATEGORICAL)] for k in range(n)]


def legend_patches(mapping: dict, ax, title=None, loc="upper left", bbox=(1.01, 1.0), ncol=1, fontsize=8):
    from matplotlib.patches import Patch

    handles = [Patch(facecolor=c, edgecolor="none", label=str(k)) for k, c in mapping.items()]
    return ax.legend(handles=handles, title=title, loc=loc, bbox_to_anchor=bbox, frameon=False, fontsize=fontsize,
                     title_fontsize=fontsize, ncol=ncol)


def text_color(bg) -> str:
    r, g, b = mcolors.to_rgb(bg)
    return INK if (0.299 * r + 0.587 * g + 0.114 * b) > 0.6 else "white"
