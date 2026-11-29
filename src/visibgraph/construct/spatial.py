"""Visibility graphs of scalar fields and images (Lacasa and Iacovacci, 2017).

A two-dimensional field :math:`z_{ab}` (an image, a height map, a spatial
snapshot) maps to a graph on its pixels: two pixels on the same row, column or
(optionally) diagonal are linked if they see each other along that line under
the natural or horizontal visibility criterion. With ``directions=4`` the lines
are the rows and columns (:math:`\\mathrm{IVG}_4`), with ``directions=8`` the two
diagonals are added (:math:`\\mathrm{IVG}_8`). Each line is an ordinary series,
so for an uncorrelated random field every line contributes a mean degree close
to 4 in the horizontal version: about 8 for :math:`\\mathrm{IHVG}_4` and 16 for
:math:`\\mathrm{IHVG}_8` away from the borders.
"""

from __future__ import annotations

import numpy as np

from .horizontal import hvg_edges
from .natural import _nvg_dc

__all__ = ["FieldVisibilityGraph", "image_visibility_graph"]


class FieldVisibilityGraph:
    """Visibility graph of a 2-D field; nodes are pixels in row-major order.

    Attributes
    ----------
    field : ndarray of shape (R, C)
    edges : ndarray of shape (E, 2)
        Pairs of flat pixel indices :math:`i<j`.
    direction : ndarray of shape (E,)
        0 = row, 1 = column, 2 = main diagonal, 3 = anti-diagonal.
    """

    def __init__(self, field: np.ndarray, edges: np.ndarray, direction: np.ndarray, kind: str, directions: int):
        self.field = field
        self.edges = edges
        self.direction = direction
        self.kind = kind
        self.directions = directions

    def __repr__(self) -> str:
        r, c = self.field.shape
        return f"FieldVisibilityGraph({self.kind}, {r}x{c} pixels, {self.edges.shape[0]} edges, {self.directions} directions)"

    @property
    def shape(self) -> tuple[int, int]:
        return self.field.shape

    @property
    def n_nodes(self) -> int:
        return int(self.field.size)

    @property
    def n_edges(self) -> int:
        return int(self.edges.shape[0])

    def degree(self) -> np.ndarray:
        """Degrees of the pixels (flat)."""
        return np.bincount(self.edges.ravel(), minlength=self.n_nodes)

    def degree_image(self) -> np.ndarray:
        """Degrees arranged as the field, shape (R, C) — the *degree image*."""
        return self.degree().reshape(self.field.shape)

    def to_networkx(self):
        """NetworkX graph with pixel coordinates ``row``, ``col`` and ``value``."""
        import networkx as nx

        G = nx.Graph(kind=self.kind, directions=self.directions)
        R, C = self.field.shape
        for p in range(self.n_nodes):
            G.add_node(p, row=p // C, col=p % C, value=float(self.field.flat[p]))
        for (i, j), d in zip(self.edges.tolist(), self.direction.tolist()):
            G.add_edge(i, j, direction=int(d))
        return G


def _line_edges(vals: np.ndarray, kind: str) -> np.ndarray:
    if vals.size < 2:
        return np.empty((0, 2), dtype=np.int64)
    if kind == "hvg":
        return hvg_edges(vals)
    return _nvg_dc(vals, np.arange(vals.size, dtype=float))


def image_visibility_graph(Z, *, kind: str = "hvg", directions: int = 4) -> FieldVisibilityGraph:
    """Visibility graph of a two-dimensional field or gray-scale image.

    Parameters
    ----------
    Z : array_like of shape (R, C)
        The field.
    kind : {"hvg", "nvg"}
        Horizontal or natural visibility along each line.
    directions : {4, 8}
        Rows and columns, or rows, columns and both diagonals.

    References
    ----------
    Lacasa, L., Iacovacci, J. (2017). Visibility graphs of random scalar fields and
    spatial data. Phys. Rev. E 96, 012318. Iacovacci, J., Lacasa, L. (2020). Visibility
    graphs for image processing. IEEE Trans. Pattern Anal. Mach. Intell. 42, 974–987.

    Examples
    --------
    >>> import numpy as np, visibgraph as vg
    >>> F = vg.image_visibility_graph(np.random.default_rng(1).random((60, 60)))
    >>> 7.0 < float(F.degree_image()[10:-10, 10:-10].mean()) < 8.5
    True
    """
    if directions not in (4, 8):
        raise ValueError("directions must be 4 or 8")
    if kind not in ("hvg", "nvg"):
        raise ValueError("kind must be 'hvg' or 'nvg'")
    Z = np.asarray(Z, dtype=float)
    if Z.ndim != 2:
        raise ValueError("Z must be two-dimensional")
    R, C = Z.shape
    idx = np.arange(R * C).reshape(R, C)
    blocks, dirs = [], []

    def add(line_idx: np.ndarray, d: int):
        e = _line_edges(Z.flat[line_idx], kind)
        if e.size:
            blocks.append(np.column_stack([line_idx[e[:, 0]], line_idx[e[:, 1]]]))
            dirs.append(np.full(e.shape[0], d))

    for r in range(R):
        add(idx[r], 0)
    for c in range(C):
        add(idx[:, c], 1)
    if directions == 8:
        for off in range(-(R - 1), C):
            add(np.diagonal(idx, offset=off), 2)
            add(np.diagonal(idx[:, ::-1], offset=off), 3)
    if blocks:
        E = np.vstack(blocks)
        D = np.concatenate(dirs)
        lo, hi = np.minimum(E[:, 0], E[:, 1]), np.maximum(E[:, 0], E[:, 1])
        E = np.column_stack([lo, hi])
    else:
        E, D = np.empty((0, 2), dtype=np.int64), np.empty(0, dtype=np.int64)
    return FieldVisibilityGraph(Z, E, D, kind=f"i{kind}", directions=directions)
