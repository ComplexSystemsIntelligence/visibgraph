"""Segmentation and change detection through visibility graphs.

Four complementary approaches are provided:

* **window features** (:func:`window_features`) — the sliding-window pipeline of
  Ferenczi, Kummer and Abonyi (2026): one graph per window, structural
  measures and label occupancies as a multivariate feature series, which any
  change-point method can segment (:func:`pelt`, :func:`binary_segmentation`);
* **divergence profile** (:func:`divergence_profile`) — the Jensen–Shannon
  divergence of the degree (or motif) distributions of the graphs just before
  and just after every time point; peaks mark changes of the dynamics;
* **optimal contiguous modularity** (:func:`modularity_segmentation`) — an exact
  dynamic program that cuts the series into the :math:`K` contiguous segments
  that maximize the modularity of the visibility graph, for every :math:`K` at
  once; unlike community detection followed by post-processing it yields
  contiguous segments and a certificate of optimality;
* **multiscale view** (:func:`scalogram`) — a window statistic over all window
  widths and positions, the *visibility scalogram*.

:func:`segmentation_scores` evaluates a segmentation against known change points.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence

import numpy as np
import pandas as pd

from .construct.variants import visibility_graph
from .construct.windows import sliding_windows
from .core import VisibilityGraph
from .measures import degree_distribution, distribution_divergence, exponential_fit, graph_features, irreversibility, motif_profile

__all__ = [
    "window_features",
    "divergence_profile",
    "pelt",
    "binary_segmentation",
    "modularity_segmentation",
    "ModularitySegmentation",
    "community_segmentation",
    "scalogram",
    "segmentation_scores",
    "boundaries_to_labels",
]


# ------------------------------------------------------------ window features
def window_features(
    y,
    t=None,
    *,
    width: int,
    step: int = 1,
    kind: str = "hvg",
    features: str | Iterable[str] = "paper",
    labels=None,
    n_labels: int | None = None,
    label_names: Sequence[str] | None = None,
    align: str = "end",
    graph: VisibilityGraph | None = None,
    **kw,
) -> pd.DataFrame:
    """Structural features and label occupancies of sliding-window visibility graphs.

    Parameters
    ----------
    y, t : array_like
        Series and time stamps.
    width, step : int
        Window length :math:`m` and shift.
    kind : str
        Visibility criterion (see :func:`visibgraph.visibility_graph`).
    features : "paper", "all" or iterable of names
        Passed to :func:`visibgraph.graph_features`.
    labels : array_like of int, optional
        Node labels (e.g. :func:`visibgraph.spc_zones`); their counts per window are
        appended as columns ``count_<name>``.
    align : {"end", "center", "start"}
        Time point that represents a window. ``"end"`` uses only past
        observations (causal monitoring).

    Returns
    -------
    pandas.DataFrame
        One row per window: ``start``, ``stop``, ``time`` and the features.

    Notes
    -----
    The global graph is built once; the window graphs are its induced
    subgraphs (exact for every hereditary criterion), so the construction costs
    :math:`O(N)` for the HVG instead of :math:`O(Nm)`.
    """
    G = graph if graph is not None else visibility_graph(y, t, kind=kind, **kw)
    lab = None
    if labels is not None:
        lab = np.asarray(labels, dtype=np.int64)
        L = int(n_labels or max(lab.max() + 1, len(label_names) if label_names else 0))
        names = list(label_names) if label_names else [str(c) for c in range(L)]
    rows = []
    for s, e in sliding_windows(G.n_nodes, width, step):
        W = G.window(s, e)
        r = {"start": s, "stop": e}
        pos = {"end": e - 1, "center": (s + e - 1) // 2, "start": s}[align]
        r["time"] = float(G.t[pos])
        r.update(graph_features(W, features))
        if lab is not None:
            c = np.bincount(lab[s:e], minlength=L)
            r.update({f"count_{names[q]}": int(c[q]) for q in range(L)})
        rows.append(r)
    return pd.DataFrame(rows)


# --------------------------------------------------------- divergence profile
def divergence_profile(
    y,
    t=None,
    *,
    width: int,
    kind: str = "hvg",
    representation: str = "degree",
    statistic: str = "jsd",
    graph: VisibilityGraph | None = None,
    **kw,
) -> pd.Series:
    """Divergence of the visibility structure before and after every time point.

    For every :math:`\\tau` the graphs of the windows :math:`[\\tau-m,\\tau)` and
    :math:`[\\tau,\\tau+m)` are compared through their degree distributions
    (``representation="degree"``) or size-4 motif profiles (``"motif"``) with
    the Jensen–Shannon divergence. Under a stationary regime the two windows
    are exchangeable and the divergence fluctuates around a small level that
    shrinks with :math:`m`; a change of the dynamics — of the correlation
    structure, not only of the level — produces a peak at the change point.
    Because the HVG is invariant under monotone transformations, the HVG
    profile is insensitive to pure changes of mean or scale and responds to
    changes of the temporal organization; use ``kind="nvg"`` to see level
    shifts as well.

    Returns
    -------
    pandas.Series
        Divergence indexed by the time of the split point :math:`\\tau`
        (``m <= tau <= N-m``).
    """
    G = graph if graph is not None else visibility_graph(y, t, kind=kind, **kw)
    n = G.n_nodes
    vals, idx = [], []
    for tau in range(width, n - width + 1):
        A, B = G.window(tau - width, tau), G.window(tau, tau + width)
        if representation == "degree":
            kmax = int(max(A.degree().max(), B.degree().max()))
            p, q = degree_distribution(A, kmax=kmax)[1], degree_distribution(B, kmax=kmax)[1]
        elif representation == "motif":
            p, q = motif_profile(A).to_numpy(), motif_profile(B).to_numpy()
        else:
            raise ValueError("representation must be 'degree' or 'motif'")
        vals.append(distribution_divergence(p, q, statistic, base=2))
        idx.append(G.t[tau])
    return pd.Series(vals, index=pd.Index(idx, name="time"), name=f"{representation}-{statistic}")


# ----------------------------------------------------------- change points
def _cost_factory(X: np.ndarray):
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X[:, None]
    S1 = np.vstack([np.zeros(X.shape[1]), np.cumsum(X, 0)])
    S2 = np.concatenate([[0.0], np.cumsum((X**2).sum(1))])

    def cost(a: int, b: int) -> float:
        """Sum of squared deviations from the segment mean of rows a..b-1."""
        m = b - a
        s = S1[b] - S1[a]
        return float(S2[b] - S2[a] - (s @ s) / m)

    return X, cost


def pelt(signal, penalty: float | None = None, *, min_size: int = 2, standardize: bool = True) -> list[int]:
    """Optimal segmentation with a linear penalty by PELT (Killick et al., 2012).

    Minimizes :math:`\\sum_{s}C(\\text{segment}_s)+\\beta K` with the squared-error
    (piecewise constant mean) cost over all segmentations; the pruning keeps the
    expected cost linear in the length.

    Parameters
    ----------
    signal : array_like of shape (n,) or (n, d)
        E.g. a table of :func:`window_features` (numeric columns).
    penalty : float, optional
        :math:`\\beta`; default :math:`2d\\ln n` (BIC-like), on standardized columns.
    min_size : int
        Minimal segment length.
    standardize : bool
        Scale every column to unit variance first.

    Returns
    -------
    list of int
        Change points (start indices of the segments after the first), increasing.

    References
    ----------
    Killick, R., Fearnhead, P., Eckley, I. A. (2012). Optimal detection of changepoints
    with a linear computational cost. J. Am. Stat. Assoc. 107, 1590–1598.
    """
    X = np.asarray(signal.select_dtypes("number") if isinstance(signal, pd.DataFrame) else signal, dtype=float)
    if X.ndim == 1:
        X = X[:, None]
    if standardize:
        sd = X.std(0)
        X = (X - X.mean(0)) / np.where(sd > 0, sd, 1)
    X = np.nan_to_num(X)
    n, d = X.shape
    beta = 2 * d * np.log(n) if penalty is None else float(penalty)
    _, cost = _cost_factory(X)
    F = np.full(n + 1, np.inf)
    F[0] = -beta
    last = np.zeros(n + 1, dtype=int)
    cand = [0]
    for b in range(min_size, n + 1):
        vals = [F[a] + cost(a, b) + beta if b - a >= min_size else np.inf for a in cand]
        k = int(np.argmin(vals))
        F[b], last[b] = vals[k], cand[k]
        cand = [a for a, v in zip(cand, vals) if v - beta <= F[b]]
        if b - min_size + 1 >= 0:
            cand.append(b - min_size + 1)
    bps, b = [], n
    while b > 0:
        a = last[b]
        if a > 0:
            bps.append(int(a))
        b = a
    return sorted(bps)


def binary_segmentation(signal, n_bkps: int | None = None, penalty: float | None = None, *, min_size: int = 2,
                        standardize: bool = True) -> list[int]:
    """Greedy binary segmentation with the squared-error cost.

    Splits the segment whose best split reduces the cost most, until ``n_bkps``
    change points are found or the reduction falls below ``penalty``.
    """
    X = np.asarray(signal.select_dtypes("number") if isinstance(signal, pd.DataFrame) else signal, dtype=float)
    if X.ndim == 1:
        X = X[:, None]
    if standardize:
        sd = X.std(0)
        X = (X - X.mean(0)) / np.where(sd > 0, sd, 1)
    X = np.nan_to_num(X)
    n, d = X.shape
    if n_bkps is None and penalty is None:
        penalty = 2 * d * np.log(n)
    _, cost = _cost_factory(X)
    segs = [(0, n)]
    bps: list[int] = []
    while n_bkps is None or len(bps) < n_bkps:
        best = None
        for a, b in segs:
            if b - a < 2 * min_size:
                continue
            c0 = cost(a, b)
            for s in range(a + min_size, b - min_size + 1):
                gain = c0 - cost(a, s) - cost(s, b)
                if best is None or gain > best[0]:
                    best = (gain, a, s, b)
        if best is None or (penalty is not None and best[0] < penalty):
            break
        _, a, s, b = best
        segs.remove((a, b))
        segs += [(a, s), (s, b)]
        bps.append(s)
    return sorted(bps)


# ------------------------------------------------ contiguous modularity (DP)
class ModularitySegmentation:
    """Result of :func:`modularity_segmentation`.

    Attributes
    ----------
    boundaries : list of int
        Change points of the optimal segmentation (start indices of segments 2..K).
    n_segments : int
        Number of segments :math:`K^*` of the optimum.
    modularity : float
        Its modularity :math:`Q^*`.
    profile : pandas.Series
        :math:`Q^*_K` of the best segmentation with exactly :math:`K` segments.
    segmentations : dict
        :math:`K\\mapsto` change points of the best :math:`K`-segmentation.
    """

    def __init__(self, boundaries, n_segments, modularity, profile, segmentations, n):
        self.boundaries = list(boundaries)
        self.n_segments = int(n_segments)
        self.modularity = float(modularity)
        self.profile = profile
        self.segmentations = segmentations
        self.n = n

    def __repr__(self) -> str:
        return f"ModularitySegmentation(K={self.n_segments}, Q={self.modularity:.4f}, boundaries={self.boundaries})"

    def labels(self) -> np.ndarray:
        """Segment index of every node."""
        return boundaries_to_labels(self.boundaries, self.n)


def _dp_table(G: VisibilityGraph, Kmax: int, min_size: int, resolution: float, weight, null: str):
    n = G.n_nodes
    w = G.weight(weight)
    m = float(w.sum())
    if m <= 0:
        raise ValueError("the graph has no edges")
    deg = np.zeros(n)
    np.add.at(deg, G.edges[:, 0], w)
    np.add.at(deg, G.edges[:, 1], w)
    Dcum = np.concatenate([[0.0], np.cumsum(deg)])
    dist = G.edges[:, 1] - G.edges[:, 0]
    if null in ("span", "spatial"):
        cnt = np.zeros(n)
        np.add.at(cnt, dist, w)
        if null == "span":
            den = (n - np.arange(n)).astype(float)
        else:
            den = np.array([float(np.dot(deg[: n - d], deg[d:])) if d > 0 else 1.0 for d in range(n)])
        f = np.divide(cnt, den, out=np.zeros(n), where=den > 0)
        f[0] = 0.0
    elif null != "configuration":
        raise ValueError("null must be 'configuration', 'span' or 'spatial'")
    order = np.argsort(G.edges[:, 1], kind="stable")
    ej, ei, ew = G.edges[order, 1], G.edges[order, 0], w[order]
    starts = np.searchsorted(ej, np.arange(n + 1))
    F = np.full((Kmax + 1, n + 1), -np.inf)
    arg = np.zeros((Kmax + 1, n + 1), dtype=np.int64)
    F[0, 0] = 0.0
    c = np.zeros(n)  # c[i] = weight of edges (i, j), i < j < b
    Eexp = np.zeros(n + 1)  # expected internal weight of the segment a..b-1 (span/spatial nulls)
    idx = np.arange(n + 1)
    for b in range(1, n + 1):
        j = b - 1
        lo, hi = starts[j], starts[j + 1]
        np.add.at(c, ei[lo:hi], ew[lo:hi])
        suffix = np.concatenate([np.cumsum(c[:b][::-1])[::-1], [0.0]])  # L(a, b) for a = 0..b
        if null == "configuration":
            Dab = Dcum[b] - Dcum[: b + 1]
            q = suffix / m - resolution * (Dab / (2 * m)) ** 2
        else:
            if j > 0:
                g = f[j - idx[:j]] if null == "span" else deg[:j] * deg[j] * f[j - idx[:j]]
                Eexp[: j + 1] += np.concatenate([np.cumsum(g[::-1])[::-1], [0.0]])
            q = (suffix - resolution * Eexp[: b + 1]) / m
        qv = np.where(idx[: b + 1] <= b - min_size, q, -np.inf)
        for K in range(1, Kmax + 1):
            cand = F[K - 1, : b + 1] + qv
            k = int(np.argmax(cand))
            F[K, b], arg[K, b] = cand[k], k
    return F, arg


def _backtrack(arg, n: int, K: int) -> list[int]:
    bps, b = [], n
    for kk in range(K, 0, -1):
        a = int(arg[kk, b])
        if a > 0:
            bps.append(a)
        b = a
    return sorted(bps)


def modularity_segmentation(
    G: VisibilityGraph,
    n_segments: int | str | None = "auto",
    *,
    max_segments: int = 12,
    min_size: int = 2,
    resolution: float = 1.0,
    weight: str | None = None,
    null: str = "span",
    surrogate: str = "iaaft",
    n_surrogates: int = 19,
    quantile: float = 0.95,
    random_state=0,
) -> ModularitySegmentation:
    """Exact contiguous segmentation of a visibility graph by modularity.

    The modularity of a partition into node sets :math:`c` is additive,

    .. math::

       Q=\\frac1m\\sum_c\\Bigl[L_c-\\gamma\\,\\mathbb{E}[L_c]\\Bigr],

    where :math:`L_c` is the number (weight) of edges inside :math:`c`,
    :math:`\\mathbb{E}[L_c]` its expectation under a null model, :math:`m` the
    number of edges and :math:`\\gamma` the resolution. Restricting the sets to
    runs of consecutive nodes, the best :math:`K`-segmentation satisfies the
    Bellman recursion

    .. math::

       F_K(b)=\\max_{a<b} F_{K-1}(a)+q(a,b),\\qquad F_0(0)=0,

    with :math:`q(a,b)` the term of the segment :math:`a..b-1`. Internal and
    expected edge counts of all segments ending at :math:`b` are updated
    incrementally in :math:`O(N)`, so the whole table costs
    :math:`O(K_{\\max}N^2)` time and :math:`O(K_{\\max}N)` memory, and returns the
    certified optimum for every :math:`K\\le K_{\\max}`.

    Null models (``null``):

    * ``"configuration"`` — :math:`\\mathbb{E}[A_{ij}]=k_ik_j/2m`, the Newman–Girvan
      modularity. Visibility edges are short, so this null rewards cutting any
      series into many balanced pieces;
    * ``"span"`` (default) — :math:`\\mathbb{E}[A_{ij}]=f(|i-j|)`, the empirical
      probability that two observations at that distance see each other, a
      spatial null model in the sense of Expert et al. (2011). It removes the
      locality bias: a segment gains only if its observations see each other
      more often than observations at the same distances elsewhere;
    * ``"spatial"`` — :math:`\\mathbb{E}[A_{ij}]=k_ik_jf(|i-j|)`, the degree-corrected
      (gravity) version of Expert et al. (2011).

    Number of segments (``n_segments``): an integer fixes :math:`K`; ``None``
    takes the :math:`K` of largest :math:`Q` (which tends to over-segment, since
    the optimum adapts to noise); ``"auto"`` adds segments while the gain
    :math:`Q^*_K-Q^*_{K-1}` exceeds the ``quantile`` of the gains obtained on
    surrogate series (``"iaaft"``: stationary, same values and spectrum;
    ``"shuffle"``: uncorrelated) — a surrogate-calibrated stopping rule.

    Parameters
    ----------
    G : VisibilityGraph
    n_segments : int, None or "auto"
    max_segments : int
        :math:`K_{\\max}`.
    min_size : int
        Minimal number of nodes per segment.
    resolution : float
        :math:`\\gamma`.
    weight : str, optional
        Edge weight (see :meth:`VisibilityGraph.weight`).

    Returns
    -------
    ModularitySegmentation

    References
    ----------
    Expert, P., Evans, T. S., Blondel, V. D., Lambiotte, R. (2011). Uncovering
    space-independent communities in spatial networks. PNAS 108, 7663–7668.

    Examples
    --------
    >>> import visibgraph as vg
    >>> nile = vg.datasets.load_nile()
    >>> res = vg.modularity_segmentation(vg.nvg(nile), n_segments=2, min_size=10)
    >>> int(nile.index[res.boundaries[0]])
    1895
    """
    n = G.n_nodes
    if isinstance(n_segments, (int, np.integer)):
        Kmax = int(n_segments)
    else:
        Kmax = int(max_segments)
    Kmax = max(1, min(Kmax, n // min_size))
    F, arg = _dp_table(G, Kmax, min_size, resolution, weight, null)
    profile = pd.Series({K: F[K, n] for K in range(1, Kmax + 1) if np.isfinite(F[K, n])}, name="modularity")
    profile.index.name = "n_segments"
    segs = {int(K): _backtrack(arg, n, int(K)) for K in profile.index}
    if isinstance(n_segments, (int, np.integer)):
        Kbest = int(n_segments)
    elif n_segments is None:
        Kbest = int(profile.idxmax())
    elif n_segments == "auto":
        from .construct.variants import visibility_graph as _vg
        from .surrogates import surrogate as _sur

        rng = np.random.default_rng(random_state)
        kind = G.kind
        kw = {k: v for k, v in G.params.items() if k in ("rho", "alpha", "max_span")}
        gains = []
        for _ in range(n_surrogates):
            ys = _sur(G.y, surrogate, rng)
            Fs, _ = _dp_table(_vg(ys, G.t, kind=kind, **kw), Kmax, min_size, resolution, weight, null)
            gains.append(np.diff(Fs[1 : Kmax + 1, n]))
        thr = np.quantile(np.asarray(gains), quantile, axis=0)
        obs = np.diff(profile.reindex(range(1, Kmax + 1)).to_numpy())
        Kbest = 1
        for k in range(obs.size):
            if np.isfinite(obs[k]) and obs[k] > thr[k]:
                Kbest = k + 2
            else:
                break
    else:
        raise ValueError("n_segments must be an integer, None or 'auto'")
    res = ModularitySegmentation(segs[Kbest], Kbest, profile[Kbest], profile, segs, n)
    res.null = null
    return res


def community_segmentation(G: VisibilityGraph, method: str = "louvain", *, random_state=0, resolution: float = 1.0) -> dict:
    """Segmentation by community detection, the approach of earlier VG segmentation studies.

    Communities are found without a contiguity constraint (Louvain or greedy
    modularity); the boundaries are the time points where the community label
    changes. The result reports the modularity and the fraction of nodes that
    lie in a community run shorter than the community itself (non-contiguity).

    Returns
    -------
    dict
        ``boundaries``, ``labels``, ``modularity``, ``n_communities``, ``noncontiguous_fraction``.
    """
    import networkx as nx

    H = G.to_networkx(weights=(), node_attributes=False)
    if G.directed:
        H = H.to_undirected()
    if method == "louvain":
        comm = nx.community.louvain_communities(H, seed=random_state, resolution=resolution)
    else:
        comm = nx.community.greedy_modularity_communities(H, resolution=resolution)
    lab = np.empty(G.n_nodes, dtype=np.int64)
    for c, nodes in enumerate(sorted(comm, key=min)):
        lab[list(nodes)] = c
    bps = (np.nonzero(np.diff(lab))[0] + 1).tolist()
    runs = np.split(lab, bps) if bps else [lab]
    largest_run = {}
    for r in runs:
        largest_run[int(r[0])] = max(largest_run.get(int(r[0]), 0), r.size)
    noncontig = sum(r.size for r in runs if r.size < largest_run[int(r[0])]) / G.n_nodes
    return {
        "boundaries": bps,
        "labels": lab,
        "modularity": float(nx.community.modularity(H, comm, resolution=resolution)),
        "n_communities": len(comm),
        "noncontiguous_fraction": float(noncontig),
    }


# ---------------------------------------------------------------- scalogram
_STATS: dict[str, Callable[[VisibilityGraph], float]] = {
    "mean_degree": lambda W: float(W.degree().mean()),
    "lambda": lambda W: exponential_fit(W)["lambda"],
    "irreversibility": lambda W: irreversibility(W, statistic="jsd"),
    "mean_span": lambda W: float(W.spans("index").mean()),
    "max_degree": lambda W: float(W.degree().max()),
}


def scalogram(y, t=None, *, widths: Sequence[int] | None = None, kind: str = "hvg", statistic: str | Callable = "lambda",
              step: int | None = None, reference: float | None = None, graph: VisibilityGraph | None = None, **kw) -> pd.DataFrame:
    """Visibility scalogram: a window statistic over all widths and positions.

    For every width :math:`m` in ``widths`` and every window centre the
    statistic of the window graph is computed; the result is a table with one
    row per width and one column per centre (NaN where the window does not
    fit), the analogue of a wavelet scalogram for visibility structure. With
    the HVG exponent :math:`\\lambda` (default) and ``reference=np.log(1.5)``, the
    map shows where and on which scale the series departs from uncorrelated
    behaviour (correlated: above, chaotic: below the reference).

    Parameters
    ----------
    widths : sequence of int
        Window widths; by default 12 geometrically spaced widths between 32 and N/4.
    statistic : str or callable
        ``"lambda"``, ``"mean_degree"``, ``"irreversibility"``, ``"mean_span"``,
        ``"max_degree"`` or a function of a :class:`VisibilityGraph`.
    step : int, optional
        Shift between window centres (default: about N/200).
    reference : float, optional
        Subtracted from every value.
    """
    G = graph if graph is not None else visibility_graph(y, t, kind=kind, **kw)
    n = G.n_nodes
    if widths is None:
        widths = np.unique(np.geomspace(32, max(33, n // 4), 12).astype(int))
    step = step or max(1, n // 200)
    f = _STATS[statistic] if isinstance(statistic, str) else statistic
    centres = np.arange(0, n, step)
    M = np.full((len(widths), centres.size), np.nan)
    for r, wdt in enumerate(widths):
        h = wdt // 2
        for c, ctr in enumerate(centres):
            s, e = ctr - h, ctr - h + wdt
            if s < 0 or e > n:
                continue
            v = f(G.window(s, e))
            M[r, c] = v if np.isfinite(v) else np.nan
    if reference is not None:
        M = M - reference
    return pd.DataFrame(M, index=pd.Index(list(widths), name="width"), columns=pd.Index(G.t[centres], name="time"))


# --------------------------------------------------------------- evaluation
def boundaries_to_labels(boundaries: Sequence[int], n: int) -> np.ndarray:
    """Segment index of each of ``n`` points for the given change points."""
    lab = np.zeros(n, dtype=np.int64)
    for b in sorted(boundaries):
        lab[int(b) :] += 1
    return lab


def segmentation_scores(true: Sequence[int], pred: Sequence[int], n: int, margin: int = 5) -> dict:
    """Agreement of predicted and true change points.

    Returns precision, recall and F1 with a tolerance of ``margin`` points
    (each true change point matched at most once), the *covering* of the true
    segmentation by the predicted one (van den Burg and Williams, 2020), the
    adjusted Rand index of the segment labels and the Hausdorff distance of
    the change-point sets.
    """
    from sklearn.metrics import adjusted_rand_score

    true, pred = sorted(int(x) for x in true), sorted(int(x) for x in pred)
    used = set()
    tp = 0
    for p in pred:
        cands = [k for k, t_ in enumerate(true) if abs(t_ - p) <= margin and k not in used]
        if cands:
            used.add(min(cands, key=lambda k: abs(true[k] - p)))
            tp += 1
    prec = tp / len(pred) if pred else (1.0 if not true else 0.0)
    rec = tp / len(true) if true else 1.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec > 0 else 0.0
    A = np.split(np.arange(n), true)
    B = np.split(np.arange(n), pred)
    cover = 0.0
    for a in A:
        sa = set(a.tolist())
        best = max(len(sa & set(b.tolist())) / len(sa | set(b.tolist())) for b in B)
        cover += len(a) * best
    cover /= n
    ari = adjusted_rand_score(boundaries_to_labels(true, n), boundaries_to_labels(pred, n))
    if true and pred:
        haus = max(max(min(abs(a - b) for b in pred) for a in true), max(min(abs(a - b) for a in true) for b in pred))
    else:
        haus = np.nan
    return {"precision": prec, "recall": rec, "f1": f1, "covering": cover, "ari": float(ari), "hausdorff": float(haus)}
