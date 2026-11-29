"""Node labels: SPC zones and other symbolizations of a series.

A *labelled* visibility graph :math:`\\mathcal{G}=(\\mathcal{V},\\mathcal{E},\\mathcal{L})`
attaches a symbol :math:`\\ell(v_k)\\in\\mathcal{L}` to every node. Ferenczi,
Kummer and Abonyi (2026) use the zones of a Shewhart control chart, so that
the structure of the graph can be read against the run rules of statistical
process control. The same machinery works with any finite alphabet: quantile
bins, SAX symbols or ordinal patterns.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from math import factorial

import numpy as np
from scipy import stats

__all__ = [
    "Baseline",
    "estimate_baseline",
    "ZoneScheme",
    "SPC_ZONES",
    "spc_zones",
    "zone_names",
    "quantile_labels",
    "sax",
    "ordinal_patterns",
    "threshold_labels",
]


@dataclass(frozen=True)
class Baseline:
    """Phase-I statistics of a control chart: centre line :math:`\\mu` and standard deviation :math:`\\sigma`."""

    mu: float
    sigma: float
    method: str = "std"

    def limits(self, k: float = 3.0) -> tuple[float, float]:
        """Lower and upper :math:`k\\sigma` limits."""
        return self.mu - k * self.sigma, self.mu + k * self.sigma

    def z(self, y) -> np.ndarray:
        """Standardized values :math:`(y-\\mu)/\\sigma`."""
        return (np.asarray(y, dtype=float) - self.mu) / self.sigma


def estimate_baseline(y, method: str = "std", ddof: int = 1) -> Baseline:
    """Estimate the Phase-I baseline :math:`(\\mu,\\sigma)` of an individuals chart.

    Parameters
    ----------
    y : array_like
        In-control reference data.
    method : {"std", "mr", "robust"}
        ``"std"`` — sample standard deviation (used by Ferenczi et al., 2026);
        ``"mr"`` — average moving range divided by :math:`d_2=1.128`, the textbook
        estimator of the individuals chart, insensitive to slow drifts;
        ``"robust"`` — median and normalized median absolute deviation.
    ddof : int
        Degrees of freedom of the sample standard deviation.

    Examples
    --------
    >>> b = estimate_baseline([0.0, 1.0, 2.0, 1.0, 0.0])
    >>> round(b.mu, 3), round(b.sigma, 3)
    (0.8, 0.837)
    """
    y = np.asarray(y, dtype=float)
    if method == "std":
        return Baseline(float(np.mean(y)), float(np.std(y, ddof=ddof)), "std")
    if method == "mr":
        mr = np.abs(np.diff(y))
        return Baseline(float(np.mean(y)), float(np.mean(mr) / 1.128), "mr")
    if method == "robust":
        med = float(np.median(y))
        return Baseline(med, float(stats.median_abs_deviation(y, scale="normal")), "robust")
    raise ValueError(f"unknown method {method!r}")


@dataclass(frozen=True)
class ZoneScheme:
    """Zones of a control chart in units of :math:`\\sigma` around :math:`\\mu`.

    ``cuts`` are the inner boundaries in :math:`\\sigma` units (increasing,
    symmetric schemes contain 0); zone :math:`c` is the interval between cuts
    :math:`c-1` and :math:`c`. A value on a boundary belongs to the zone closer
    to the centre line, so that the scheme is symmetric under :math:`y\\mapsto 2\\mu-y`.
    """

    cuts: tuple[float, ...]
    names: tuple[str, ...]

    def __post_init__(self):
        if len(self.names) != len(self.cuts) + 1:
            raise ValueError("a scheme with m cuts has m+1 zones")
        if any(b <= a for a, b in zip(self.cuts, self.cuts[1:])):
            raise ValueError("cuts must be strictly increasing")

    @property
    def n_zones(self) -> int:
        return len(self.names)

    def assign(self, z) -> np.ndarray:
        """Zone codes of standardized values ``z``."""
        z = np.asarray(z, dtype=float)
        cuts = np.asarray(self.cuts)
        # boundary values belong to the inner zone: right-closed below 0, left-closed above
        lo = np.searchsorted(cuts, z, side="left")  # z on a cut -> zone below the cut
        hi = np.searchsorted(cuts, z, side="right")  # z on a cut -> zone above the cut
        return np.where(z <= 0, hi, lo).astype(np.int64) if 0.0 in self.cuts else lo.astype(np.int64)


#: the eight zones of Ferenczi, Kummer and Abonyi (2026), codes 0–7
SPC_ZONES = ZoneScheme(
    cuts=(-3.0, -2.0, -1.0, 0.0, 1.0, 2.0, 3.0),
    names=("LCL", "A-", "B-", "C-", "C+", "B+", "A+", "UCL"),
)


def zone_names(scheme: ZoneScheme = SPC_ZONES) -> list[str]:
    """Names of the zones of a scheme (``["LCL", "A-", ..., "UCL"]`` by default)."""
    return list(scheme.names)


def spc_zones(y, baseline: Baseline | None = None, *, mu: float | None = None, sigma: float | None = None,
              scheme: ZoneScheme = SPC_ZONES, method: str = "std") -> np.ndarray:
    """SPC zone labels :math:`\\ell(v_k)=Z(y_k)` of a series.

    With the default scheme the codes are 0 = LCL (:math:`y<\\mu-3\\sigma`),
    1 = A\\ :sup:`-`, 2 = B\\ :sup:`-`, 3 = C\\ :sup:`-`, 4 = C\\ :sup:`+`, 5 = B\\ :sup:`+`,
    6 = A\\ :sup:`+` and 7 = UCL (:math:`y\\ge\\mu+3\\sigma`), as in Ferenczi et al.
    (2026). The baseline is frozen: pass a :class:`Baseline` (or ``mu`` and
    ``sigma``) estimated on Phase-I data; otherwise it is estimated from ``y``
    itself with ``method``.

    Examples
    --------
    >>> spc_zones([0.0, 0.5, -1.5, 2.5, 3.2], mu=0, sigma=1).tolist()
    [3, 4, 2, 6, 7]
    """
    if baseline is None:
        if mu is not None and sigma is not None:
            baseline = Baseline(float(mu), float(sigma), "given")
        else:
            baseline = estimate_baseline(y, method)
    z = baseline.z(y)
    if scheme is SPC_ZONES:
        # exact intervals of the paper: C- = [mu-sigma, mu], C+ = (mu, mu+sigma),
        # outer zones closed towards the limits (UCL: y >= mu+3 sigma)
        codes = np.empty(z.shape, dtype=np.int64)
        lower = z <= 0
        zl = z[lower]
        codes[lower] = np.where(zl < -3, 0, np.where(zl < -2, 1, np.where(zl < -1, 2, 3)))
        zu = z[~lower]
        codes[~lower] = np.where(zu < 1, 4, np.where(zu < 2, 5, np.where(zu < 3, 6, 7)))
        return codes
    return scheme.assign(z)


def threshold_labels(y, thresholds: Sequence[float]) -> np.ndarray:
    """Codes :math:`0..m` of the intervals cut by increasing ``thresholds`` (right-open)."""
    return np.searchsorted(np.asarray(thresholds, dtype=float), np.asarray(y, dtype=float), side="right").astype(np.int64)


def quantile_labels(y, q: int = 4) -> np.ndarray:
    """Equiprobable labels: the empirical ``q``-quantile bin of every value (codes ``0..q-1``)."""
    y = np.asarray(y, dtype=float)
    edges = np.quantile(y, np.linspace(0, 1, q + 1)[1:-1])
    return np.searchsorted(edges, y, side="right").astype(np.int64)


def sax(y, alphabet_size: int = 4, n_segments: int | None = None) -> np.ndarray:
    """Symbolic aggregate approximation (SAX) of a series.

    The series is z-normalized, optionally averaged over ``n_segments`` equal
    pieces (piecewise aggregate approximation), and every value replaced by the
    index of its interval among the ``alphabet_size`` equiprobable intervals of
    the standard normal distribution.

    References
    ----------
    Lin, J., Keogh, E., Lonardi, S., Chiu, B. (2003). A symbolic representation of
    time series, with implications for streaming algorithms. Proc. 8th ACM SIGMOD
    Workshop on Research Issues in Data Mining and Knowledge Discovery, 2–11.
    """
    y = np.asarray(y, dtype=float)
    s = y.std()
    z = (y - y.mean()) / (s if s > 0 else 1.0)
    if n_segments is not None:
        z = np.array([seg.mean() for seg in np.array_split(z, n_segments)])
    bp = stats.norm.ppf(np.linspace(0, 1, alphabet_size + 1)[1:-1])
    return np.searchsorted(bp, z, side="right").astype(np.int64)


def ordinal_patterns(y, order: int = 3, delay: int = 1) -> np.ndarray:
    """Ordinal (Bandt–Pompe) pattern code of every embedding vector.

    The vector :math:`(y_t,y_{t+\\tau},\\dots,y_{t+(d-1)\\tau})` is replaced by the
    permutation that sorts it, encoded as an integer in :math:`0..d!-1`
    (Lehmer code). The result has :math:`N-(d-1)\\tau` elements.

    References
    ----------
    Bandt, C., Pompe, B. (2002). Permutation entropy: A natural complexity measure for
    time series. Phys. Rev. Lett. 88, 174102.

    Examples
    --------
    >>> ordinal_patterns([1, 2, 3, 2, 1], order=3).tolist()
    [0, 1, 5]
    """
    y = np.asarray(y, dtype=float)
    m = y.size - (order - 1) * delay
    if m <= 0:
        return np.empty(0, dtype=np.int64)
    X = np.column_stack([y[k * delay : k * delay + m] for k in range(order)])
    perm = np.argsort(X, axis=1, kind="stable")
    codes = np.zeros(m, dtype=np.int64)
    for a in range(order):
        smaller = (perm[:, a + 1 :] < perm[:, [a]]).sum(1) if a < order - 1 else 0
        codes += smaller * factorial(order - 1 - a)
    return codes
