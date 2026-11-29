"""The six-sigma visibility graph benchmark of Ferenczi, Kummer and Abonyi (2026).

Each series is drawn from :math:`N(0,1)` (length 100), its Phase-I statistics
are frozen, and exactly one Western Electric rule violation is injected
(classes 1–4, upward or downward), or none (class 0). Injected values of rules
2–4 are kept below :math:`3\\sigma` so that they do not trigger rule 1. The
ground truth comes from the injector, not from a detector.

:func:`load_six_sigma_benchmark` is a line-by-line port of the published
generator (``Data_Generation_Westrules.py``,
github.com/DataCentricSE/Six-sigma-approach-based-visibility-graph) that draws
from private random number generators in the same order as the original, so
that with the default arguments it reproduces the published file
``generated_timeseries_WE.csv`` (5000 series) value for value.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

__all__ = ["SixSigmaBenchmark", "load_six_sigma_benchmark", "inject_we_violation"]


@dataclass
class SixSigmaBenchmark:
    """Container of the benchmark.

    Attributes
    ----------
    X : ndarray of shape (n_series, length)
    rule : ndarray of int
        Injected rule (0 = control).
    direction : ndarray of str
        ``"up"``, ``"down"`` or ``"none"``.
    start, length : ndarray of int
        Position and length of the injected pattern (-1, 0 for control).
    mean, std : ndarray of float
        Frozen Phase-I statistics of every series (before the injection).
    """

    X: np.ndarray
    rule: np.ndarray
    direction: np.ndarray
    start: np.ndarray
    length: np.ndarray
    mean: np.ndarray
    std: np.ndarray
    params: dict = field(default_factory=dict)

    def __len__(self) -> int:
        return self.X.shape[0]

    def __repr__(self) -> str:
        counts = pd.Series(self.labels).value_counts().sort_index().to_dict()
        return f"SixSigmaBenchmark({len(self)} series of length {self.X.shape[1]}, classes {counts})"

    @property
    def labels(self) -> np.ndarray:
        """Class labels ``"0"``, ``"1up"``, ``"1down"``, ..., ``"4down"``."""
        return np.array(["0" if r == 0 else f"{r}{d}" for r, d in zip(self.rule, self.direction)], dtype=object)

    def baseline(self, i: int):
        """Frozen :class:`~visibgraph.symbolic.Baseline` of series ``i``."""
        from ..symbolic import Baseline

        return Baseline(float(self.mean[i]), float(self.std[i]), "frozen")

    def zones(self) -> np.ndarray:
        """SPC zone codes of all series with their frozen baselines, shape like ``X``."""
        z = (self.X - self.mean[:, None]) / self.std[:, None]
        codes = np.empty(z.shape, dtype=np.int64)
        lower = z <= 0
        codes[lower] = np.select([z[lower] < -3, z[lower] < -2, z[lower] < -1], [0, 1, 2], 3)
        codes[~lower] = np.select([z[~lower] < 1, z[~lower] < 2, z[~lower] < 3], [4, 5, 6], 7)
        return codes

    def windows(self, width: int = 10, random_state=0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """One window of ``width`` points per series, containing the injected pattern.

        For a series with an injection the window start is drawn uniformly
        among the positions for which the whole pattern lies inside the window;
        for a control series it is drawn uniformly over the series. This is the
        event-centred protocol of the case study of Ferenczi et al. (2026).

        Returns
        -------
        Xw : ndarray of shape (n_series, width)
            The windows.
        Zw : ndarray of shape (n_series, width)
            Their SPC zones (frozen baselines of the series).
        starts : ndarray of int
            Window starts.
        """
        rng = np.random.default_rng(random_state)
        L = self.X.shape[1]
        Z = self.zones()
        starts = np.empty(len(self), dtype=np.int64)
        for i in range(len(self)):
            if self.rule[i] == 0:
                starts[i] = rng.integers(0, L - width + 1)
            else:
                lo = max(0, self.start[i] + self.length[i] - width)
                hi = min(self.start[i], L - width)
                starts[i] = rng.integers(lo, hi + 1)
        idx = starts[:, None] + np.arange(width)[None, :]
        rows = np.arange(len(self))[:, None]
        return self.X[rows, idx], Z[rows, idx], starts

    def to_frame(self) -> pd.DataFrame:
        """The benchmark in the column layout of the published CSV file."""
        L = self.X.shape[1]
        df = pd.DataFrame(self.X, columns=[f"V{i + 1}" for i in range(L)])
        df["y_rule"] = self.rule
        df["y_dir"] = self.direction
        df["inj_start"] = self.start
        df["inj_len"] = self.length
        df["mean"] = self.mean
        df["std_dev"] = self.std
        df["UCL"] = self.mean + 3 * self.std
        df["LCL"] = self.mean - 3 * self.std
        return df


def _band(nr: np.random.RandomState, mean, std, lo_s, hi_s, side):
    if side == "up":
        return float(nr.uniform(mean + lo_s * std, mean + hi_s * std))
    return float(nr.uniform(mean - hi_s * std, mean - lo_s * std))


def _clamp(x, mean, std, side, max_sigma=2.9):
    return min(x, mean + max_sigma * std) if side == "up" else max(x, mean - max_sigma * std)


def inject_we_violation(ts: np.ndarray, rule: int, mean: float, std: float, nr: np.random.RandomState, pr: random.Random):
    """Inject one Western Electric violation as in the published generator.

    Returns ``(new_series, direction, start, length)``. ``nr`` and ``pr`` are the
    NumPy and Python generators (both are needed to reproduce the original
    stream of random numbers).
    """
    new = ts.copy()
    L = len(ts)
    if rule == 0:
        return new, "none", -1, 0
    if rule == 1:
        idx = pr.randint(0, L - 1)
        side = pr.choice(["up", "down"])
        margin = nr.uniform(0.05, 0.8)
        new[idx] = mean + (3 + margin) * std if side == "up" else mean - (3 + margin) * std
        return new, side, idx, 1
    if rule == 2:
        start = pr.randint(0, L - 3)
        side = pr.choice(["up", "down"])
        idxs = [start, start + 1, start + 2]
        two = pr.sample(idxs, 2)
        third = [i for i in idxs if i not in two][0]
        for i in two:
            new[i] = _band(nr, mean, std, 2.0, 2.95, side)
        new[third] = _band(nr, mean, std, 0.25, 1.75, side)
        return new, side, start, 3
    if rule == 3:
        start = pr.randint(0, L - 5)
        side = pr.choice(["up", "down"])
        idxs = [start + k for k in range(5)]
        four = pr.sample(idxs, 4)
        one = [i for i in idxs if i not in four][0]
        for i in four:
            new[i] = _clamp(_band(nr, mean, std, 1.05, 2.8, side), mean, std, side)
        new[one] = _band(nr, mean, std, 0.1, 0.95, side)
        return new, side, start, 5
    if rule == 4:
        start = pr.randint(0, L - 8)
        side = pr.choice(["up", "down"])
        for k in range(8):
            r = nr.rand()
            lo, hi = (0.1, 0.9) if r < 0.6 else ((1.0, 1.9) if r < 0.9 else (2.0, 2.6))
            new[start + k] = _clamp(_band(nr, mean, std, lo, hi, side), mean, std, side)
        return new, side, start, 8
    raise ValueError("rule must be 0..4")


def load_six_sigma_benchmark(n_per_class: int = 1000, length: int = 100, *, classes=(0, 1, 2, 3, 4), seed: int = 42) -> SixSigmaBenchmark:
    """Regenerate the benchmark of Ferenczi, Kummer and Abonyi (2026).

    Parameters
    ----------
    n_per_class : int
        Series per class (1000 in the paper).
    length : int
        Length of a series (100 in the paper).
    classes : tuple of int
        Rules to include (0 = control).
    seed : int
        Seed of both generators (42 in the paper).

    Returns
    -------
    SixSigmaBenchmark

    Examples
    --------
    >>> from visibgraph.datasets import load_six_sigma_benchmark
    >>> b = load_six_sigma_benchmark(n_per_class=2)
    >>> b.X.shape, b.labels[:4].tolist()
    ((10, 100), ['0', '0', '1up', '1down'])
    """
    nr = np.random.RandomState(seed)
    pr = random.Random(seed)
    X, R, D, S, Ln, M, SD = [], [], [], [], [], [], []
    for r in classes:
        for _ in range(n_per_class):
            ts = nr.normal(0, 1, length)
            mean, std = float(np.mean(ts)), float(np.std(ts, ddof=1))
            new, side, start, ln = inject_we_violation(ts, r, mean, std, nr, pr)
            X.append(new)
            R.append(r)
            D.append(side)
            S.append(start)
            Ln.append(ln)
            M.append(mean)
            SD.append(std)
    return SixSigmaBenchmark(
        np.asarray(X), np.asarray(R), np.asarray(D, dtype=object), np.asarray(S), np.asarray(Ln), np.asarray(M), np.asarray(SD),
        params={"n_per_class": n_per_class, "length": length, "classes": tuple(classes), "seed": seed},
    )
