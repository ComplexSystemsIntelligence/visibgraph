"""Analysis of labelled visibility graphs.

Once every node carries a symbol (an SPC zone, a quantile bin, an ordinal
pattern), the graph can be summarized on the level of the alphabet:

* :func:`state_transition_network` — the symbols as nodes and the transitions
  between consecutive observations as edges (the *state transition network* of
  Ferenczi, Kummer and Abonyi, 2026), weighted by frequency, probability or
  zone distance;
* :func:`label_aggregated_graph` — the visibility edges aggregated over the
  label pairs (the *zone-aggregated HVG* of the paper): counts, mean and range
  of the spans, and self-visibility of a zone;
* :func:`label_visibility_matrix` and :func:`label_enrichment` — the same
  counts as matrices, compared with their exact expectation under random
  relabelling. The enrichment separates what the graph adds from what the label
  frequencies alone imply, and is one answer to the circularity of labels and
  graph being functions of the same values.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd

from .core import VisibilityGraph

__all__ = [
    "label_features",
    "state_transition_network",
    "transition_matrix",
    "label_aggregated_graph",
    "label_visibility_matrix",
    "label_enrichment",
]


def _labels_of(G: VisibilityGraph, labels, names):
    if labels is None:
        if G.labels is None:
            raise ValueError("the graph has no labels; pass labels= or build it with labels")
        labels, names = G.labels, (names or G.label_names)
    labels = np.asarray(labels, dtype=np.int64)
    L = int(max(labels.max() + 1, len(names) if names else 0))
    names = list(names) if names else [str(c) for c in range(L)]
    return labels, names, L


def transition_matrix(labels, n_states: int | None = None, normalize: bool = False) -> np.ndarray:
    """Counts (or row-normalized probabilities) of transitions between consecutive labels."""
    lab = np.asarray(labels, dtype=np.int64)
    L = int(n_states if n_states is not None else lab.max() + 1)
    T = np.zeros((L, L))
    np.add.at(T, (lab[:-1], lab[1:]), 1)
    if normalize:
        r = T.sum(1, keepdims=True)
        T = np.divide(T, r, out=np.zeros_like(T), where=r > 0)
    return T


def state_transition_network(labels, names: Sequence[str] | None = None, *, weighting: str = "frequency",
                             keep_self_loops: bool = True):
    """State transition network of a label sequence.

    Parameters
    ----------
    labels : array_like of int
        Label codes of consecutive observations (e.g. :func:`spc_zones`).
    names : sequence of str, optional
        Names of the codes (all codes become nodes, also unobserved ones).
    weighting : {"frequency", "probability", "distance"}
        ``"frequency"``: the number of transitions (self-loops measure the
        persistence of a state); ``"probability"``: row-normalized frequency,
        the transition probability of a first-order Markov chain; ``"distance"``:
        the frequency multiplied by the zone distance :math:`|a-b|`, so that
        large jumps between zones dominate (self-loops get zero weight).

    Returns
    -------
    networkx.DiGraph
        Nodes carry ``code``, ``name`` and ``occupancy`` (number of
        observations), edges ``count``, ``probability``, ``distance`` and ``weight``.

    Examples
    --------
    >>> G = state_transition_network([3, 4, 4, 5, 4, 3], names=["LCL","A-","B-","C-","C+","B+","A+","UCL"])
    >>> G["C+"]["C+"]["count"], round(G["C+"]["B+"]["probability"], 3)
    (1, 0.333)
    """
    import networkx as nx

    lab = np.asarray(labels, dtype=np.int64)
    L = int(max(lab.max() + 1, len(names) if names is not None else 0))
    names = [str(s) for s in names] if names is not None else [str(c) for c in range(L)]
    T = transition_matrix(lab, L)
    P = transition_matrix(lab, L, normalize=True)
    occ = np.bincount(lab, minlength=L)
    G = nx.DiGraph(kind="state_transition", weighting=weighting)
    for c in range(L):
        G.add_node(names[c], code=c, name=names[c], occupancy=int(occ[c]))
    for a in range(L):
        for b in range(L):
            if T[a, b] == 0 or (a == b and not keep_self_loops):
                continue
            dist = abs(a - b)
            w = {"frequency": T[a, b], "probability": P[a, b], "distance": T[a, b] * dist}[weighting]
            G.add_edge(names[a], names[b], count=int(T[a, b]), probability=float(P[a, b]), distance=int(dist), weight=float(w))
    return G


def label_visibility_matrix(G: VisibilityGraph, labels=None, names: Sequence[str] | None = None, *,
                            statistic: str = "count", unit: str = "index") -> pd.DataFrame:
    """Matrix of visibility statistics between label classes.

    Entry :math:`(a,b)` aggregates the edges :math:`(i,j)` with
    :math:`\\{\\ell_i,\\ell_j\\}=\\{a,b\\}` (the matrix is symmetric; the diagonal
    holds the self-visibility of a class).

    Parameters
    ----------
    statistic : {"count", "mean_span", "median_span", "min_span", "max_span", "density"}
        ``"density"`` divides the counts by the number of node pairs of the two
        classes.
    unit : {"index", "time"}
        Unit of the spans.
    """
    lab, names, L = _labels_of(G, labels, names)
    i, j = G.edges[:, 0], G.edges[:, 1]
    a, b = np.minimum(lab[i], lab[j]), np.maximum(lab[i], lab[j])
    sp = G.spans(unit)
    M = np.full((L, L), np.nan)
    if statistic in ("count", "density"):
        M = np.zeros((L, L))
        np.add.at(M, (a, b), 1)
        M = M + np.triu(M, 1).T
        if statistic == "density":
            n = np.bincount(lab, minlength=L).astype(float)
            pairs = np.outer(n, n)
            np.fill_diagonal(pairs, n * (n - 1) / 2)
            M = np.divide(M, pairs, out=np.full_like(M, np.nan), where=pairs > 0)
    else:
        f = {"mean_span": np.mean, "median_span": np.median, "min_span": np.min, "max_span": np.max}[statistic]
        for x in range(L):
            for z in range(x, L):
                s = sp[(a == x) & (b == z)]
                if s.size:
                    M[x, z] = M[z, x] = f(s)
    return pd.DataFrame(M, index=names, columns=names)


def label_aggregated_graph(G: VisibilityGraph, labels=None, names: Sequence[str] | None = None, *, unit: str = "index",
                           include_empty: bool = False):
    """Aggregate the visibility edges over label classes (zone-aggregated graph).

    Returns
    -------
    networkx.Graph
        One node per label class with ``occupancy``; one edge per pair of
        classes that see each other, with ``count``, ``mean_span``,
        ``min_span``, ``max_span`` and ``weight`` (= count). Self-loops record the
        self-visibility of a class, e.g. two A\\ :sup:`+` points that see each
        other over two steps — the signature of the WE rule 2 in the paper.
    """
    import networkx as nx

    lab, names, L = _labels_of(G, labels, names)
    C = label_visibility_matrix(G, lab, names, statistic="count").to_numpy()
    S = {s: label_visibility_matrix(G, lab, names, statistic=s, unit=unit).to_numpy() for s in ("mean_span", "min_span", "max_span")}
    occ = np.bincount(lab, minlength=L)
    H = nx.Graph(kind=f"label-aggregated-{G.kind}")
    for c in range(L):
        if occ[c] or include_empty:
            H.add_node(names[c], code=c, occupancy=int(occ[c]))
    for x in range(L):
        for z in range(x, L):
            if C[x, z] > 0:
                H.add_edge(names[x], names[z], count=int(C[x, z]), weight=float(C[x, z]),
                           **{s: float(S[s][x, z]) for s in S})
    return H


def label_enrichment(G: VisibilityGraph, labels=None, names: Sequence[str] | None = None, *, n_permutations: int = 0,
                     random_state=None) -> pd.DataFrame:
    """Over- and under-representation of visibility between label classes.

    The expected number of edges between classes :math:`a\\ne b` under a random
    relabelling of the nodes (labels permuted, graph fixed) is
    :math:`E\\,2n_an_b/(N(N-1))`, and :math:`E\\,n_a(n_a-1)/(N(N-1))` within a
    class, where :math:`E` is the number of edges and :math:`n_a` the class
    sizes. The function returns the observed counts, these exact expectations,
    their :math:`\\log_2` ratio and, with ``n_permutations > 0``, permutation
    :math:`z`-scores.

    Returns
    -------
    pandas.DataFrame
        One row per unordered pair of classes with columns ``a``, ``b``,
        ``observed``, ``expected``, ``log2_ratio`` and (optionally) ``z``.
    """
    lab, names, L = _labels_of(G, labels, names)
    N, E = lab.size, G.n_edges
    n = np.bincount(lab, minlength=L).astype(float)
    obs = label_visibility_matrix(G, lab, names, statistic="count").to_numpy()
    exp = E * 2 * np.outer(n, n) / (N * (N - 1))
    np.fill_diagonal(exp, E * n * (n - 1) / (N * (N - 1)))
    rows = []
    perm_vals = None
    if n_permutations:
        rng = np.random.default_rng(random_state)
        i, j = G.edges[:, 0], G.edges[:, 1]
        perm_vals = np.zeros((n_permutations, L, L))
        for p in range(n_permutations):
            pl = rng.permutation(lab)
            a, b = np.minimum(pl[i], pl[j]), np.maximum(pl[i], pl[j])
            M = np.zeros((L, L))
            np.add.at(M, (a, b), 1)
            perm_vals[p] = M + np.triu(M, 1).T
    for x in range(L):
        for z in range(x, L):
            if n[x] == 0 or n[z] == 0:
                continue
            r = {"a": names[x], "b": names[z], "observed": int(obs[x, z]), "expected": float(exp[x, z])}
            r["log2_ratio"] = float(np.log2((obs[x, z] + 0.5) / (exp[x, z] + 0.5)))
            if perm_vals is not None:
                sd = perm_vals[:, x, z].std(ddof=1)
                r["z"] = float((obs[x, z] - perm_vals[:, x, z].mean()) / sd) if sd > 0 else float("nan")
            rows.append(r)
    return pd.DataFrame(rows)


def label_features(G: VisibilityGraph, labels=None, names: Sequence[str] | None = None, *,
                   include: Sequence[str] = ("counts", "visibility", "transitions"), n_labels: int | None = None) -> dict:
    """Label-aware features of a labelled visibility graph.

    * ``"counts"`` — occupancy of every class (``count_<a>``);
    * ``"visibility"`` — number of visibility edges between every unordered pair
      of classes, the entries of the zone-aggregated graph (``vis_<a>_<b>``);
    * ``"transitions"`` — number of transitions between consecutive
      observations for every ordered pair (``trans_<a>_<b>``), the state
      transition network.

    Every class of the alphabet gets its columns, also when it does not occur,
    so that the features of different series line up.
    """
    lab, names, L = _labels_of(G, labels, names)
    if n_labels is not None and n_labels > L:
        names = list(names) + [str(c) for c in range(L, n_labels)]
        L = n_labels
    out: dict = {}
    if "counts" in include:
        c = np.bincount(lab, minlength=L)
        out.update({f"count_{names[a]}": int(c[a]) for a in range(L)})
    if "visibility" in include:
        i, j = G.edges[:, 0], G.edges[:, 1]
        a, b = np.minimum(lab[i], lab[j]), np.maximum(lab[i], lab[j])
        M = np.zeros((L, L), dtype=np.int64)
        np.add.at(M, (a, b), 1)
        out.update({f"vis_{names[x]}_{names[z]}": int(M[x, z]) for x in range(L) for z in range(x, L)})
    if "transitions" in include:
        T = transition_matrix(lab, L)
        out.update({f"trans_{names[x]}_{names[z]}": int(T[x, z]) for x in range(L) for z in range(L)})
    return out
