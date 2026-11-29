"""Measures of visibility graphs and what they reveal about the series.

The functions fall into five groups:

* **degree statistics** — degree distributions, the exact distributions of
  uncorrelated series, exponential and power-law fits, the Hurst exponent;
* **time irreversibility** — divergence of the in- and out-degree distributions
  of the directed graph (Lacasa et al., 2012);
* **motifs** — sequential visibility-graph motifs (Iacovacci and Lacasa, 2016)
  with their exact probabilities for uncorrelated series;
* **global and node features** — the network measures used by Ferenczi,
  Kummer and Abonyi (2026) and an extended set, node tables, visibility
  horizons and the cut (barrier) profile;
* **distances** — dissimilarities of series through their graphs.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from itertools import permutations
from math import factorial

import numpy as np
import pandas as pd

from .construct.horizontal import hvg_edges
from .construct.natural import _nvg_dc
from .construct.variants import visibility_graph
from .core import VisibilityGraph

__all__ = [
    "degree_distribution",
    "hvg_iid_distribution",
    "dhvg_iid_distribution",
    "lphvg_iid_distribution",
    "periodic_mean_degree",
    "exponential_fit",
    "power_law_fit",
    "hurst_exponent",
    "irreversibility",
    "motif_profile",
    "iid_motif_profile",
    "motif_names",
    "graph_features",
    "PAPER_FEATURES",
    "EXTENDED_FEATURES",
    "node_features",
    "horizons",
    "cut_profile",
    "degree_entropy",
    "distribution_divergence",
    "graph_distance",
    "distance_matrix",
]


# ---------------------------------------------------------------- degrees
def _degrees(G, which: str = "total") -> np.ndarray:
    if isinstance(G, VisibilityGraph):
        return {"total": G.degree, "in": G.in_degree, "out": G.out_degree}[which]()
    return np.asarray(G, dtype=np.int64)


def degree_distribution(G: VisibilityGraph | np.ndarray, which: str = "total", kmax: int | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Empirical degree distribution :math:`P(k)`.

    Parameters
    ----------
    G : VisibilityGraph or array of degrees
    which : {"total", "in", "out"}
        Total degree, links to the past or links to the future.
    kmax : int, optional
        Largest degree reported (default: the maximum observed).

    Returns
    -------
    k, p : ndarray
        Degrees ``0..kmax`` and their relative frequencies.
    """
    k = _degrees(G, which)
    kmax = int(k.max()) if kmax is None else int(kmax)
    c = np.bincount(np.minimum(k, kmax), minlength=kmax + 1).astype(float)
    return np.arange(kmax + 1), c / max(c.sum(), 1)


def hvg_iid_distribution(k) -> np.ndarray:
    """Exact degree distribution of the HVG of an i.i.d. continuous series,
    :math:`P(k)=\\frac13(\\frac23)^{k-2}` for :math:`k\\ge2` (Luque et al., 2009)."""
    k = np.asarray(k, dtype=float)
    return np.where(k >= 2, (1 / 3) * (2 / 3) ** (k - 2), 0.0)


def dhvg_iid_distribution(k) -> np.ndarray:
    """In- and out-degree distribution of the directed HVG of an i.i.d. series,
    :math:`P(k)=2^{-k}` for :math:`k\\ge1` (Lacasa et al., 2012)."""
    k = np.asarray(k, dtype=float)
    return np.where(k >= 1, 0.5**k, 0.0)


def lphvg_iid_distribution(k, rho: int = 1) -> np.ndarray:
    """Degree distribution of the LPHVG of an i.i.d. series (Wang et al., 2018),
    :math:`P(k)=\\frac{1}{2\\rho+3}\\bigl(\\frac{2\\rho+2}{2\\rho+3}\\bigr)^{k-2\\rho-2}`, :math:`k\\ge2\\rho+2`."""
    k = np.asarray(k, dtype=float)
    k0 = 2 * rho + 2
    return np.where(k >= k0, (1 / (2 * rho + 3)) * ((2 * rho + 2) / (2 * rho + 3)) ** (k - k0), 0.0)


def periodic_mean_degree(period: int) -> float:
    """Mean degree of the HVG of an infinite periodic series of period :math:`T`
    without repeated values in a period, :math:`\\bar k=4(1-\\frac{1}{2T})` (Núñez et al., 2012).

    >>> periodic_mean_degree(1), periodic_mean_degree(2)
    (2.0, 3.0)
    """
    return 4.0 * (1.0 - 1.0 / (2.0 * period))


def exponential_fit(G: VisibilityGraph | np.ndarray, kmin: int | None = None, which: str = "total") -> dict:
    """Maximum-likelihood exponent :math:`\\lambda` of an exponential (geometric) degree tail.

    For :math:`P(k)\\propto e^{-\\lambda k}`, :math:`k\\ge k_{\\min}`, the estimate is
    :math:`\\hat\\lambda=\\ln\\bigl(1+1/(\\bar k-k_{\\min})\\bigr)`, where :math:`\\bar k` is the
    mean of the degrees :math:`\\ge k_{\\min}`. For the HVG of an i.i.d. series
    :math:`\\lambda=\\ln(3/2)\\approx0.405` for every :math:`k_{\\min}` (the geometric law is
    memoryless); correlated stochastic series give larger and chaotic series
    smaller tail exponents (Luque et al., 2009; Lacasa and Toral, 2010).

    Parameters
    ----------
    kmin : int, optional
        Start of the tail; by default one above the median degree.

    Notes
    -----
    The tail must exclude the smallest degrees: the mean degree of the HVG of
    *any* aperiodic series tends to 4, so the fit from :math:`k_{\\min}=2` returns
    :math:`\\ln(3/2)` whatever the dynamics.

    Returns
    -------
    dict
        ``lambda``, ``kmin``, ``n_tail`` and the standard error ``se``.
    """
    k = _degrees(G, which).astype(float)
    if kmin is None:
        kmin = int(np.ceil(np.median(k))) + 1 if k.size else 0
    tail = k[k >= kmin]
    if tail.size == 0:
        return {"lambda": np.nan, "kmin": kmin, "n_tail": 0, "se": np.nan}
    m = tail.mean() - kmin
    if m <= 0:
        return {"lambda": np.inf, "kmin": kmin, "n_tail": int(tail.size), "se": np.nan}
    q = m / (m + 1.0)  # geometric ratio
    lam = -np.log(q)
    se = (1 - q) / np.sqrt(q * tail.size)  # delta method (independent degrees)
    return {"lambda": float(lam), "kmin": int(kmin), "n_tail": int(tail.size), "se": float(se)}


def power_law_fit(G: VisibilityGraph | np.ndarray, kmin: int | None = None, which: str = "total") -> dict:
    """Exponent :math:`\\gamma` of a power-law degree tail :math:`P(k)\\propto k^{-\\gamma}`.

    Uses the discrete maximum-likelihood approximation
    :math:`\\hat\\gamma=1+n\\bigl[\\sum\\ln\\frac{k_i}{k_{\\min}-1/2}\\bigr]^{-1}`; without
    ``kmin`` the lower cut-off minimizing the Kolmogorov–Smirnov distance is
    chosen (Clauset, Shalizi and Newman, 2009).

    Returns
    -------
    dict
        ``gamma``, ``kmin``, ``n_tail``, ``ks`` (KS distance) and ``se``.
    """
    k = _degrees(G, which).astype(float)
    k = k[k > 0]

    def fit(km):
        t = k[k >= km]
        g = 1.0 + t.size / np.sum(np.log(t / (km - 0.5)))
        return g, t

    if kmin is None:
        best = None
        for km in np.unique(k[k <= np.quantile(k, 0.9)]):
            g, t = fit(km)
            if t.size < max(50, 0.05 * k.size):
                break
            ks_vals = np.sort(t)
            emp = np.arange(1, t.size + 1) / t.size
            model = 1 - ((ks_vals + 0.5) / (km - 0.5)) ** (1 - g)
            ks = float(np.max(np.abs(emp - model)))
            if best is None or ks < best[2]:
                best = (km, g, ks, t.size)
        if best is None:
            return {"gamma": np.nan, "kmin": None, "n_tail": 0, "ks": np.nan, "se": np.nan}
        km, g, ks, n = best
    else:
        km = kmin
        g, t = fit(km)
        n, ks = t.size, np.nan
    return {"gamma": float(g), "kmin": int(km), "n_tail": int(n), "ks": ks, "se": float((g - 1) / np.sqrt(n))}


def hurst_exponent(y, process: str = "fbm", kmin: int | None = 10) -> dict:
    """Hurst exponent from the power-law tail of the natural visibility graph.

    Lacasa et al. (2009) found :math:`\\gamma=3-2H` for fractional Brownian motion
    and :math:`\\gamma=5-2H` for fractional Gaussian noise; the estimate inverts
    these relations with the tail above ``kmin`` (10 by default; ``None``
    selects it by the Kolmogorov–Smirnov criterion). It is a rough estimator
    (finite-size effects, cut-off choice, strongly anti-persistent series) and
    is best used to compare series of equal length.

    Returns
    -------
    dict
        ``H``, ``gamma`` and the fit details.
    """
    G = visibility_graph(y, kind="nvg")
    fit = power_law_fit(G, kmin)
    g = fit["gamma"]
    H = (3 - g) / 2 if process == "fbm" else (5 - g) / 2
    return {"H": float(H), **fit}


# ---------------------------------------------------------- irreversibility
def distribution_divergence(p: np.ndarray, q: np.ndarray, statistic: str = "kld", base: float = np.e) -> float:
    """Divergence of two discrete distributions on the same support.

    ``"kld"``: Kullback–Leibler divergence :math:`\\sum p\\log(p/q)` over the
    states where both are positive; ``"jsd"``: Jensen–Shannon divergence, finite
    and symmetric; ``"tv"``: total variation distance.
    """
    n = max(len(p), len(q))
    p = np.pad(np.asarray(p, float), (0, n - len(p)))
    q = np.pad(np.asarray(q, float), (0, n - len(q)))
    p, q = p / p.sum(), q / q.sum()
    if statistic == "kld":
        m = (p > 0) & (q > 0)
        return float(np.sum(p[m] * np.log(p[m] / q[m])) / np.log(base))
    if statistic == "jsd":
        mix = (p + q) / 2

        def kl(a, b):
            m = a > 0
            return np.sum(a[m] * np.log(a[m] / b[m]))

        return float((kl(p, mix) + kl(q, mix)) / 2 / np.log(base))
    if statistic == "tv":
        return float(0.5 * np.abs(p - q).sum())
    raise ValueError(f"unknown statistic {statistic!r}")


def irreversibility(G_or_y, kind: str = "hvg", statistic: str = "kld") -> float:
    """Time irreversibility from the directed visibility graph.

    The divergence between the out-degree (future links) and in-degree (past
    links) distributions vanishes for time-reversible processes and is positive
    for irreversible ones such as dissipative chaotic maps (Lacasa et al., 2012).

    Parameters
    ----------
    G_or_y : VisibilityGraph or array_like
        A graph, or a series from which a graph of ``kind`` is built.
    statistic : {"kld", "jsd", "tv"}
        ``"kld"`` is :math:`D[P_{\\mathrm{out}}\\Vert P_{\\mathrm{in}}]` over the common support.
    """
    G = G_or_y if isinstance(G_or_y, VisibilityGraph) else visibility_graph(G_or_y, kind=kind)
    kmax = int(max(G.in_degree().max(), G.out_degree().max()))
    _, pin = degree_distribution(G, "in", kmax)
    _, pout = degree_distribution(G, "out", kmax)
    return distribution_divergence(pout, pin, statistic)


# ------------------------------------------------------------------ motifs
def _pairs(size: int) -> list[tuple[int, int]]:
    return [(a, b) for a in range(size) for b in range(a + 2, size)]


def motif_names(size: int = 4) -> list[str]:
    """Names of the sequential motifs of ``size`` nodes: the extra (non-consecutive) edges present.

    >>> motif_names(3)
    ['-', '02']
    """
    pairs = _pairs(size)
    out = []
    for mask in range(1 << len(pairs)):
        present = [f"{a}{b}" for q, (a, b) in enumerate(pairs) if mask >> q & 1]
        out.append(",".join(present) if present else "-")
    return out


def _motif_codes(edges: np.ndarray, n: int, size: int) -> np.ndarray:
    keys = np.sort(edges[:, 0].astype(np.int64) * n + edges[:, 1])
    s = np.arange(n - size + 1, dtype=np.int64)
    code = np.zeros(s.size, dtype=np.int64)
    for q, (a, b) in enumerate(_pairs(size)):
        cand = (s + a) * n + (s + b)
        pos = np.searchsorted(keys, cand)
        pos = np.minimum(pos, keys.size - 1)
        code |= ((keys[pos] == cand) if keys.size else np.zeros(s.size, bool)).astype(np.int64) << q
    return code


def motif_profile(G: VisibilityGraph, size: int = 4) -> pd.Series:
    """Sequential visibility-graph motif profile.

    Every run of ``size`` consecutive nodes induces a subgraph that always
    contains the path of consecutive nodes; the *motif* is the set of the other
    edges present. The profile is the relative frequency of every motif along
    the series (Iacovacci and Lacasa, 2016). Sizes 3–5 are practical.

    Returns
    -------
    pandas.Series
        Index: motif names (:func:`motif_names`), values: frequencies.
    """
    codes = _motif_codes(G.edges, G.n_nodes, size)
    m = len(_pairs(size))
    c = np.bincount(codes, minlength=1 << m).astype(float)
    return pd.Series(c / max(c.sum(), 1), index=motif_names(size), name=f"{G.kind} motifs")


def iid_motif_profile(kind: str = "hvg", size: int = 4, *, n_samples: int = 200_000, random_state=0) -> pd.Series:
    """Motif probabilities of an i.i.d. series.

    For the HVG the probabilities depend only on the order of the values and
    are computed exactly by enumerating the :math:`n!` orderings. The NVG is not
    order-invariant; its profile is estimated by simulation of uniform noise.
    """
    m = len(_pairs(size))
    c = np.zeros(1 << m)
    if kind == "hvg":
        for perm in permutations(range(size)):
            e = hvg_edges(np.asarray(perm, float))
            c[_motif_codes(e, size, size)[0]] += 1
        c /= factorial(size)
    else:
        rng = np.random.default_rng(random_state)
        y = rng.random(n_samples)
        e = _nvg_dc(y, np.arange(y.size, dtype=float))
        codes = _motif_codes(e, y.size, size)
        c = np.bincount(codes, minlength=1 << m) / codes.size
    return pd.Series(c, index=motif_names(size), name=f"iid {kind} motifs")


# ------------------------------------------------------------ node measures
def horizons(G: VisibilityGraph, unit: str = "index") -> tuple[np.ndarray, np.ndarray]:
    """Visibility horizons: distance to the farthest visible neighbor in the past and in the future.

    Returns
    -------
    left, right : ndarray
        :math:`h^{\\leftarrow}_i=i-\\min\\{j:(j,i)\\in E\\}` and :math:`h^{\\rightarrow}_i=\\max\\{j:(i,j)\\in E\\}-i`
        (0 if there is none); in time units with ``unit="time"``.
    """
    n = G.n_nodes
    lo = np.arange(n)
    hi = np.arange(n)
    i, j = G.edges[:, 0], G.edges[:, 1]
    np.minimum.at(lo, j, i)
    np.maximum.at(hi, i, j)
    if unit == "time":
        return G.t - G.t[lo], G.t[hi] - G.t
    return (np.arange(n) - lo).astype(float), (hi - np.arange(n)).astype(float)


def cut_profile(G: VisibilityGraph, normalized: bool = False) -> np.ndarray:
    """Number of lines of sight that cross each gap between consecutive observations.

    Entry :math:`c_t`, :math:`t=0..N-2`, counts the edges :math:`(i,j)` with
    :math:`i\\le t<j`. A dominant peak blocks the view across it, so the profile
    dips at *visibility barriers*; in the bottom graph it dips at deep troughs.
    With ``normalized=True`` the counts are divided by the number of node
    pairs across the gap, :math:`(t+1)(N-t-1)`.
    """
    n = G.n_nodes
    d = np.zeros(n + 1)
    np.add.at(d, G.edges[:, 0], 1)
    np.add.at(d, G.edges[:, 1], -1)
    c = np.cumsum(d)[: n - 1]
    if normalized:
        t = np.arange(n - 1)
        c = c / ((t + 1) * (n - t - 1))
    return c


def degree_entropy(G: VisibilityGraph | np.ndarray, which: str = "total", base: float = 2.0) -> float:
    """Shannon entropy of the degree distribution (bits by default)."""
    _, p = degree_distribution(G, which)
    p = p[p > 0]
    return float(-(p * np.log(p)).sum() / np.log(base))


def node_features(G: VisibilityGraph, betweenness: bool = False) -> pd.DataFrame:
    """Node table: value, degree, in/out degree, clustering, horizons, mean span, label.

    The table is a feature matrix for node-level learning (e.g. classifying
    observations) and the data behind the node-colored views of :mod:`visibgraph.viz`.
    """
    import networkx as nx

    df = G.node_frame()
    H = G.to_networkx(weights=(), node_attributes=False)
    Hu = H.to_undirected() if G.directed else H
    df["clustering"] = np.array([nx.clustering(Hu, v) for v in range(G.n_nodes)])
    left, right = horizons(G)
    df["horizon_past"], df["horizon_future"] = left, right
    sp = G.spans("index")
    tot = np.zeros(G.n_nodes)
    np.add.at(tot, G.edges[:, 0], sp)
    np.add.at(tot, G.edges[:, 1], sp)
    k = G.degree()
    df["mean_span"] = np.divide(tot, k, out=np.zeros_like(tot), where=k > 0)
    if betweenness:
        b = nx.betweenness_centrality(Hu)
        df["betweenness"] = [b[v] for v in range(G.n_nodes)]
    return df


# --------------------------------------------------------- global features
#: the structural measures of Ferenczi, Kummer and Abonyi (2026)
PAPER_FEATURES = (
    "density",
    "average_degree",
    "diameter",
    "n_communities",
    "modularity",
    "average_clustering",
    "transitivity",
    "assortativity",
)

#: further measures computed with ``features="all"``
EXTENDED_FEATURES = (
    "max_degree",
    "degree_std",
    "degree_entropy",
    "lambda",
    "mean_span",
    "max_span",
    "average_path_length",
    "n_articulation_points",
    "irreversibility",
    "mean_horizon",
    "algebraic_connectivity",
)


def graph_features(G: VisibilityGraph, features: str | Iterable[str] = "paper", *, community: str = "greedy",
                   random_state=0, prefix: str = "") -> dict:
    """Global structural features of a visibility graph.

    Parameters
    ----------
    G : VisibilityGraph
    features : "paper", "all" or iterable of names
        ``"paper"`` = :data:`PAPER_FEATURES`; ``"all"`` adds :data:`EXTENDED_FEATURES`.
    community : {"greedy", "louvain"}
        Modularity maximization for ``n_communities`` and ``modularity``:
        greedy agglomeration (deterministic) or Louvain (seeded by ``random_state``).
    prefix : str
        Prefix of the keys (useful when several graphs are combined).

    Returns
    -------
    dict
        Feature name → value (NaN where undefined, e.g. assortativity of a
        regular graph).

    Examples
    --------
    >>> import visibgraph as vg
    >>> f = vg.graph_features(vg.hvg([1, 3, 2, 5, 1, 4, 2, 3]))
    >>> sorted(f)[:3], round(f["average_degree"], 3)
    (['assortativity', 'average_clustering', 'average_degree'], 2.5)
    """
    import warnings

    import networkx as nx

    if features == "paper":
        names = list(PAPER_FEATURES)
    elif features == "all":
        names = list(PAPER_FEATURES) + list(EXTENDED_FEATURES)
    else:
        names = list(features)
    H = G.to_networkx(weights=(), node_attributes=False)
    if G.directed:
        H = H.to_undirected()
    n, m = G.n_nodes, G.n_edges
    k = G.degree()
    out: dict = {}
    comm = None
    for f in names:
        v = np.nan
        if f == "density":
            v = 2 * m / (n * (n - 1)) if n > 1 else np.nan
        elif f == "average_degree":
            v = 2 * m / n if n else np.nan
        elif f == "diameter":
            v = nx.diameter(H) if n > 1 and nx.is_connected(H) else np.nan
        elif f in ("n_communities", "modularity"):
            if comm is None and m > 0:
                if community == "louvain":
                    comm = nx.community.louvain_communities(H, seed=random_state)
                else:
                    comm = nx.community.greedy_modularity_communities(H)
            if comm is not None:
                v = len(comm) if f == "n_communities" else nx.community.modularity(H, comm)
        elif f == "average_clustering":
            v = nx.average_clustering(H)
        elif f == "transitivity":
            v = nx.transitivity(H)
        elif f == "assortativity":
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                v = nx.degree_assortativity_coefficient(H) if m > 1 else np.nan
        elif f == "max_degree":
            v = int(k.max())
        elif f == "degree_std":
            v = float(k.std())
        elif f == "degree_entropy":
            v = degree_entropy(k)
        elif f == "lambda":
            v = exponential_fit(k)["lambda"]
        elif f == "mean_span":
            v = float(G.spans("index").mean()) if m else np.nan
        elif f == "max_span":
            v = float(G.spans("index").max()) if m else np.nan
        elif f == "average_path_length":
            v = nx.average_shortest_path_length(H) if n > 1 and nx.is_connected(H) else np.nan
        elif f == "n_articulation_points":
            v = len(list(nx.articulation_points(H)))
        elif f == "irreversibility":
            v = irreversibility(G, statistic="jsd")
        elif f == "mean_horizon":
            a, b = horizons(G)
            v = float((a + b).mean())
        elif f == "algebraic_connectivity":
            L = G.laplacian()
            ev = np.linalg.eigvalsh(L)
            v = float(ev[1]) if n > 1 else np.nan
        else:
            raise ValueError(f"unknown feature {f!r}")
        out[prefix + f] = float(v) if v is not None else np.nan
    return out


# ---------------------------------------------------------------- distances
def graph_distance(G1: VisibilityGraph, G2: VisibilityGraph, method: str = "degree") -> float:
    """Dissimilarity of two series through their visibility graphs.

    ``"degree"``: Jensen–Shannon divergence of the degree distributions;
    ``"motif"``: Jensen–Shannon divergence of the size-4 motif profiles;
    ``"degree+motif"``: their mean. The graphs may have different sizes.
    """
    if method == "degree":
        _, p = degree_distribution(G1)
        _, q = degree_distribution(G2)
        return distribution_divergence(p, q, "jsd", base=2)
    if method == "motif":
        return distribution_divergence(motif_profile(G1).to_numpy(), motif_profile(G2).to_numpy(), "jsd", base=2)
    if method == "degree+motif":
        return 0.5 * (graph_distance(G1, G2, "degree") + graph_distance(G1, G2, "motif"))
    raise ValueError(f"unknown method {method!r}")


def distance_matrix(series: Sequence, kind: str = "hvg", method: str = "degree", **kw) -> np.ndarray:
    """Pairwise :func:`graph_distance` of a collection of series (rows of an array or a list)."""
    graphs = [s if isinstance(s, VisibilityGraph) else visibility_graph(s, kind=kind, **kw) for s in series]
    n = len(graphs)
    D = np.zeros((n, n))
    if method in ("degree", "motif"):
        if method == "degree":
            kmax = max(int(g.degree().max()) for g in graphs)
            P = np.vstack([degree_distribution(g, kmax=kmax)[1] for g in graphs])
        else:
            P = np.vstack([motif_profile(g).to_numpy() for g in graphs])
        for a in range(n):
            for b in range(a + 1, n):
                D[a, b] = D[b, a] = distribution_divergence(P[a], P[b], "jsd", base=2)
        return D
    for a in range(n):
        for b in range(a + 1, n):
            D[a, b] = D[b, a] = graph_distance(graphs[a], graphs[b], method)
    return D
