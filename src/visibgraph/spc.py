"""Run rules of statistical process control and their link to visibility.

The Western Electric (WE) rules flag non-random patterns on a Shewhart chart.
Ferenczi, Kummer and Abonyi (2026) split each of the four WE rules into an
upward and a downward variant (eight checks) and read them against the
structure of SPC-labelled horizontal visibility graphs. This module provides
the direction-aware WE rules, the eight Nelson (1984) rules, the per-series
classification used in the paper's benchmark, and a result that ties the
average run length (ARL) of a control limit to the spans of visibility edges
(:func:`visibility_run_lengths`).
"""

from __future__ import annotations

from collections.abc import Iterable

import numpy as np
import pandas as pd

from .core import VisibilityGraph
from .symbolic import Baseline, estimate_baseline

__all__ = [
    "WE_RULES",
    "NELSON_RULES",
    "western_electric",
    "nelson_rules",
    "classify_we",
    "violation_mask",
    "run_lengths",
    "visibility_run_lengths",
    "arl_normal",
]

#: description of the four Western Electric rules (each with an up and a down variant)
WE_RULES = {
    1: "one point beyond 3 sigma",
    2: "2 of 3 consecutive points beyond 2 sigma on the same side",
    3: "4 of 5 consecutive points beyond 1 sigma on the same side",
    4: "8 consecutive points on the same side of the centre line",
}

#: description of the eight Nelson rules
NELSON_RULES = {
    1: "one point beyond 3 sigma",
    2: "9 points in a row on the same side of the centre line",
    3: "6 points in a row steadily increasing or decreasing",
    4: "14 points in a row alternating up and down",
    5: "2 of 3 points in a row beyond 2 sigma on the same side",
    6: "4 of 5 points in a row beyond 1 sigma on the same side",
    7: "15 points in a row within 1 sigma of the centre line",
    8: "8 points in a row beyond 1 sigma on either side",
}


def _baseline(y, baseline, mu, sigma) -> Baseline:
    if baseline is not None:
        return baseline
    if mu is not None and sigma is not None:
        return Baseline(float(mu), float(sigma), "given")
    return estimate_baseline(y)


def _k_of_m(flag: np.ndarray, k: int, m: int) -> np.ndarray:
    """Start indices of windows of length m that contain at least k flagged points."""
    if flag.size < m:
        return np.empty(0, dtype=np.int64)
    c = np.convolve(flag.astype(int), np.ones(m, dtype=int), mode="valid")
    return np.nonzero(c >= k)[0]


def _episodes(rows: list[dict], merge: bool) -> pd.DataFrame:
    cols = ["rule", "direction", "start", "end"]
    if not rows:
        return pd.DataFrame(columns=cols).astype({"rule": int, "start": int, "end": int})
    df = pd.DataFrame(rows, columns=cols).sort_values(["rule", "direction", "start"]).reset_index(drop=True)
    if not merge:
        return df
    out = []
    for (r, d), g in df.groupby(["rule", "direction"], sort=True):
        s0, e0 = None, None
        for s, e in zip(g["start"], g["end"]):
            if s0 is None:
                s0, e0 = s, e
            elif s <= e0 + 1:
                e0 = max(e0, e)
            else:
                out.append({"rule": r, "direction": d, "start": s0, "end": e0})
                s0, e0 = s, e
        out.append({"rule": r, "direction": d, "start": s0, "end": e0})
    return pd.DataFrame(out, columns=cols).sort_values(["start", "rule"]).reset_index(drop=True)


def western_electric(y, baseline: Baseline | None = None, *, mu: float | None = None, sigma: float | None = None,
                     rules: Iterable[int] = (1, 2, 3, 4), merge: bool = True) -> pd.DataFrame:
    """Direction-aware Western Electric rules.

    Parameters
    ----------
    y : array_like
        The monitored series.
    baseline : Baseline, optional
        Frozen Phase-I baseline; otherwise ``mu``/``sigma`` or the statistics of ``y``.
    rules : iterable of int
        Which of the rules 1–4 to check.
    merge : bool
        Merge overlapping triggering windows of the same rule and direction into
        one episode.

    Returns
    -------
    pandas.DataFrame
        One row per violation (episode) with columns ``rule`` (1–4),
        ``direction`` (``"up"``/``"down"``), ``start`` and ``end`` (inclusive
        indices of the triggering window).

    Notes
    -----
    "Beyond :math:`k\\sigma`" is read inclusively, :math:`|y-\\mu|\\ge k\\sigma`
    on the given side, consistent with the SPC zones of :func:`spc_zones`; rule
    4 requires values strictly above (below) the centre line.

    Examples
    --------
    >>> western_electric([0, 0.2, 3.5, 0, -0.1], mu=0, sigma=1)
       rule direction  start  end
    0     1        up      2    2
    """
    b = _baseline(y, baseline, mu, sigma)
    z = b.z(y)
    rows: list[dict] = []
    rules = set(rules)
    for d, sgn in (("up", 1.0), ("down", -1.0)):
        zz = sgn * z
        if 1 in rules:
            for i in np.nonzero(zz >= 3)[0]:
                rows.append({"rule": 1, "direction": d, "start": int(i), "end": int(i)})
        if 2 in rules:
            for i in _k_of_m(zz >= 2, 2, 3):
                rows.append({"rule": 2, "direction": d, "start": int(i), "end": int(i + 2)})
        if 3 in rules:
            for i in _k_of_m(zz >= 1, 4, 5):
                rows.append({"rule": 3, "direction": d, "start": int(i), "end": int(i + 4)})
        if 4 in rules:
            for i in _k_of_m(zz > 0, 8, 8):
                rows.append({"rule": 4, "direction": d, "start": int(i), "end": int(i + 7)})
    return _episodes(rows, merge)


def nelson_rules(y, baseline: Baseline | None = None, *, mu: float | None = None, sigma: float | None = None,
                 rules: Iterable[int] = tuple(range(1, 9)), merge: bool = True) -> pd.DataFrame:
    """The eight Nelson rules (same output as :func:`western_electric`).

    Rules 3 (trend) carry the direction of the trend; rules 4, 7 and 8 have
    direction ``"none"``.

    References
    ----------
    Nelson, L. S. (1984). The Shewhart control chart — tests for special causes.
    Journal of Quality Technology 16, 237–239.
    """
    b = _baseline(y, baseline, mu, sigma)
    z = b.z(y)
    rows: list[dict] = []
    rules = set(rules)
    for d, sgn in (("up", 1.0), ("down", -1.0)):
        zz = sgn * z
        if 1 in rules:
            rows += [{"rule": 1, "direction": d, "start": int(i), "end": int(i)} for i in np.nonzero(zz >= 3)[0]]
        if 2 in rules:
            rows += [{"rule": 2, "direction": d, "start": int(i), "end": int(i + 8)} for i in _k_of_m(zz > 0, 9, 9)]
        if 5 in rules:
            rows += [{"rule": 5, "direction": d, "start": int(i), "end": int(i + 2)} for i in _k_of_m(zz >= 2, 2, 3)]
        if 6 in rules:
            rows += [{"rule": 6, "direction": d, "start": int(i), "end": int(i + 4)} for i in _k_of_m(zz >= 1, 4, 5)]
    dz = np.diff(z)
    if 3 in rules:
        rows += [{"rule": 3, "direction": "up", "start": int(i), "end": int(i + 5)} for i in _k_of_m(dz > 0, 5, 5)]
        rows += [{"rule": 3, "direction": "down", "start": int(i), "end": int(i + 5)} for i in _k_of_m(dz < 0, 5, 5)]
    if 4 in rules and dz.size >= 13:
        alt = (dz[1:] * dz[:-1]) < 0
        rows += [{"rule": 4, "direction": "none", "start": int(i), "end": int(i + 13)} for i in _k_of_m(alt, 12, 12)]
    if 7 in rules:
        rows += [{"rule": 7, "direction": "none", "start": int(i), "end": int(i + 14)} for i in _k_of_m(np.abs(z) < 1, 15, 15)]
    if 8 in rules:
        rows += [{"rule": 8, "direction": "none", "start": int(i), "end": int(i + 7)} for i in _k_of_m(np.abs(z) >= 1, 8, 8)]
    return _episodes(rows, merge)


def classify_we(y, baseline: Baseline | None = None, *, mu: float | None = None, sigma: float | None = None) -> tuple[int, str]:
    """Class of a series under the WE rules with the priority 4 → 3 → 2 → 1 of the reference detector.

    Returns ``(rule, direction)``, or ``(0, "none")`` if no rule fires. This is
    the deterministic rule engine that the graph-based classifiers of
    Ferenczi et al. (2026) are compared with (:mod:`visibgraph.ml`).
    """
    b = _baseline(y, baseline, mu, sigma)
    z = b.z(y)
    for rule, k, m, thr, strict in ((4, 8, 8, 0.0, True), (3, 4, 5, 1.0, False), (2, 2, 3, 2.0, False)):
        # the reference detector scans the windows left to right and tests up before down
        up = _k_of_m(z > thr if strict else z >= thr, k, m)
        dn = _k_of_m(-z > thr if strict else -z >= thr, k, m)
        if up.size or dn.size:
            fu = up.min() if up.size else np.inf
            fd = dn.min() if dn.size else np.inf
            return rule, ("up" if fu <= fd else "down")
    for i in range(z.size):
        if z[i] > 3:
            return 1, "up"
        if z[i] < -3:
            return 1, "down"
    return 0, "none"


def violation_mask(y, baseline: Baseline | None = None, *, mu: float | None = None, sigma: float | None = None,
                   rules: str = "we") -> np.ndarray:
    """Boolean mask of the points that belong to at least one triggering window."""
    b = _baseline(y, baseline, mu, sigma)
    df = western_electric(y, b) if rules == "we" else nelson_rules(y, b)
    m = np.zeros(len(np.asarray(y)), dtype=bool)
    for s, e in zip(df["start"], df["end"]):
        m[s : e + 1] = True
    return m


def run_lengths(y, level: float, side: str = "up") -> np.ndarray:
    """Times between consecutive exceedances of ``level`` (``y >= level`` or ``y <= level``)."""
    y = np.asarray(y, dtype=float)
    idx = np.nonzero(y >= level if side == "up" else y <= level)[0]
    return np.diff(idx).astype(float)


def visibility_run_lengths(G: VisibilityGraph, level: float, side: str = "up", unit: str = "index") -> np.ndarray:
    """Run lengths of a control limit read off the edges of a visibility graph.

    Two consecutive exceedances of a level :math:`u` — observations
    :math:`y_i\\ge u`, :math:`y_j\\ge u` with every observation between them below
    :math:`u` — always see each other, horizontally and therefore also
    naturally. The spans of these edges are the times between successive alarms
    of the limit :math:`u`; their mean is the empirical average run length of the
    limit. For ``side="down"`` pass a bottom visibility graph
    (:func:`visibgraph.bottom_visibility_graph`).

    Returns
    -------
    ndarray
        Spans of the edges between consecutive exceedances, in time order.
    """
    y = G.y
    exc = (y >= level) if side == "up" else (y <= level)
    order = np.cumsum(exc)  # exceedance counter
    i, j = G.edges[:, 0], G.edges[:, 1]
    sel = exc[i] & exc[j] & (order[j] - order[i] == 1)
    spans = G.spans(unit)[sel]
    return spans[np.argsort(i[sel])]


def arl_normal(k: float = 3.0, two_sided: bool = True) -> float:
    """In-control ARL of a :math:`k\\sigma` limit for independent normal data, :math:`1/p`.

    >>> round(arl_normal(3.0), 1)
    370.4
    """
    from scipy.stats import norm

    p = norm.sf(k) * (2 if two_sided else 1)
    return float(1.0 / p)
