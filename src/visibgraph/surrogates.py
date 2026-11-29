"""Surrogate data and hypothesis tests for visibility-graph statistics.

A statistic of a visibility graph is meaningful only against a null model.
Surrogates are series that share chosen properties with the original and are
random otherwise (Theiler et al., 1992):

* ``"shuffle"`` keeps the values, destroys all temporal structure (null of an
  i.i.d. process);
* ``"phase"`` keeps the power spectrum (linear autocorrelation) of a Gaussian
  process;
* ``"iaaft"`` keeps both the values and, approximately, the spectrum (null of a
  linear Gaussian process observed through a static monotone function;
  Schreiber and Schmitz, 1996);
* ``"block"`` keeps short-range structure inside blocks of a given length.

:func:`surrogate_test` compares a statistic of the original series with its
surrogate distribution by rank and returns a p-value.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np

__all__ = ["surrogate", "shuffle_surrogate", "phase_surrogate", "iaaft_surrogate", "block_surrogate", "surrogate_test", "SurrogateTest"]


def shuffle_surrogate(y, rng=None) -> np.ndarray:
    """Random permutation of the values."""
    rng = np.random.default_rng(rng)
    return rng.permutation(np.asarray(y, dtype=float))


def phase_surrogate(y, rng=None) -> np.ndarray:
    """Fourier surrogate: the amplitudes of the spectrum kept, the phases randomized."""
    rng = np.random.default_rng(rng)
    y = np.asarray(y, dtype=float)
    n = y.size
    F = np.fft.rfft(y - y.mean())
    ph = rng.uniform(0, 2 * np.pi, F.size)
    ph[0] = 0.0
    if n % 2 == 0:
        ph[-1] = 0.0
    return np.fft.irfft(np.abs(F) * np.exp(1j * ph), n) + y.mean()


def iaaft_surrogate(y, rng=None, n_iter: int = 100, tol: float = 1e-8) -> np.ndarray:
    """Iterative amplitude-adjusted Fourier transform surrogate (Schreiber and Schmitz, 1996)."""
    rng = np.random.default_rng(rng)
    y = np.asarray(y, dtype=float)
    amp = np.abs(np.fft.rfft(y))
    srt = np.sort(y)
    s = rng.permutation(y)
    prev = None
    for _ in range(n_iter):
        S = np.fft.rfft(s)
        s = np.fft.irfft(amp * np.exp(1j * np.angle(S)), y.size)
        r = np.argsort(np.argsort(s))
        s = srt[r]
        if prev is not None and np.array_equal(r, prev):
            break
        prev = r
    return s


def block_surrogate(y, rng=None, block: int = 10) -> np.ndarray:
    """Concatenation of randomly chosen blocks (moving block bootstrap), same length."""
    rng = np.random.default_rng(rng)
    y = np.asarray(y, dtype=float)
    n = y.size
    starts = rng.integers(0, n - block + 1, size=int(np.ceil(n / block)))
    return np.concatenate([y[s : s + block] for s in starts])[:n]


_METHODS = {"shuffle": shuffle_surrogate, "phase": phase_surrogate, "iaaft": iaaft_surrogate, "block": block_surrogate}


def surrogate(y, method: str = "shuffle", rng=None, **kw) -> np.ndarray:
    """One surrogate series of the given ``method``."""
    return _METHODS[method](y, rng, **kw)


@dataclass
class SurrogateTest:
    """Result of :func:`surrogate_test`."""

    statistic: float
    surrogates: np.ndarray
    p_value: float
    method: str
    alternative: str

    @property
    def z(self) -> float:
        """Standardized distance of the statistic from the surrogate mean."""
        sd = self.surrogates.std(ddof=1)
        return float((self.statistic - self.surrogates.mean()) / sd) if sd > 0 else float("nan")

    def __repr__(self) -> str:
        return (f"SurrogateTest(statistic={self.statistic:.4g}, surrogate mean={self.surrogates.mean():.4g}, "
                f"z={self.z:.2f}, p={self.p_value:.4f}, method={self.method!r}, n={self.surrogates.size})")


def surrogate_test(y, statistic: Callable[[np.ndarray], float], *, method: str = "shuffle", n_surrogates: int = 99,
                   alternative: str = "two-sided", random_state=None, **kw) -> SurrogateTest:
    """Rank test of a statistic against surrogate data.

    Parameters
    ----------
    y : array_like
        The series.
    statistic : callable
        Function of a series returning a number, e.g.
        ``lambda s: vg.exponential_fit(vg.hvg(s))["lambda"]``.
    method : {"shuffle", "phase", "iaaft", "block"}
    n_surrogates : int
        Number of surrogates; with 99 the smallest attainable two-sided p-value is 0.02.
    alternative : {"two-sided", "greater", "less"}

    Returns
    -------
    SurrogateTest
        Observed statistic, surrogate values, p-value
        :math:`(1+\\#\\{\\text{as extreme}\\})/(1+n)` and the :math:`z`-score.

    Examples
    --------
    >>> import numpy as np, visibgraph as vg
    >>> y = vg.datasets.ar1(500, phi=0.8, random_state=0)
    >>> res = vg.surrogate_test(y, lambda s: vg.exponential_fit(vg.hvg(s))["lambda"], n_surrogates=39, random_state=1)
    >>> res.p_value < 0.05
    True
    """
    rng = np.random.default_rng(random_state)
    s0 = float(statistic(np.asarray(y, dtype=float)))
    vals = np.array([float(statistic(surrogate(y, method, rng, **kw))) for _ in range(n_surrogates)])
    if alternative == "greater":
        extreme = np.sum(vals >= s0)
    elif alternative == "less":
        extreme = np.sum(vals <= s0)
    else:
        mu = vals.mean()
        extreme = np.sum(np.abs(vals - mu) >= abs(s0 - mu))
    p = (1 + extreme) / (1 + n_surrogates)
    return SurrogateTest(s0, vals, float(min(1.0, p)), method, alternative)
