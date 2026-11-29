"""Synthetic series with known structure.

Every generator takes a ``random_state`` and returns a NumPy array (or a
series and its ground truth), so that each example of the book is exactly
reproducible.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

__all__ = [
    "white_noise",
    "ar1",
    "logistic_map",
    "henon_map",
    "lorenz",
    "fgn",
    "fbm",
    "periodic",
    "regime_switching",
    "control_chart_patterns",
    "inject_shift",
]


def white_noise(n: int, dist: str = "normal", random_state=None) -> np.ndarray:
    """Independent, identically distributed values: ``"normal"``, ``"uniform"``, ``"exponential"`` or ``"cauchy"``."""
    rng = np.random.default_rng(random_state)
    if dist == "normal":
        return rng.normal(size=n)
    if dist == "uniform":
        return rng.random(n)
    if dist == "exponential":
        return rng.exponential(size=n)
    if dist == "cauchy":
        return rng.standard_cauchy(n)
    raise ValueError(f"unknown distribution {dist!r}")


def ar1(n: int, phi: float = 0.8, sigma: float = 1.0, random_state=None, burn: int = 200) -> np.ndarray:
    """First-order autoregressive process :math:`y_t=\\phi y_{t-1}+\\varepsilon_t`."""
    rng = np.random.default_rng(random_state)
    e = rng.normal(0, sigma, n + burn)
    y = np.empty(n + burn)
    y[0] = e[0]
    for k in range(1, n + burn):
        y[k] = phi * y[k - 1] + e[k]
    return y[burn:]


def logistic_map(n: int, r: float = 4.0, x0: float | None = None, discard: int = 1000, random_state=None) -> np.ndarray:
    """Logistic map :math:`x_{t+1}=rx_t(1-x_t)` (fully chaotic at :math:`r=4`)."""
    rng = np.random.default_rng(random_state)
    x = rng.uniform(0.1, 0.9) if x0 is None else float(x0)
    out = np.empty(n)
    for k in range(discard + n):
        x = r * x * (1 - x)
        if k >= discard:
            out[k - discard] = x
    return out


def henon_map(n: int, a: float = 1.4, b: float = 0.3, discard: int = 1000, random_state=None) -> np.ndarray:
    """:math:`x` component of the Hénon map :math:`x_{t+1}=1-ax_t^2+y_t`, :math:`y_{t+1}=bx_t`."""
    rng = np.random.default_rng(random_state)
    x, y = rng.uniform(-0.1, 0.1), rng.uniform(-0.1, 0.1)
    out = np.empty(n)
    for k in range(discard + n):
        x, y = 1 - a * x * x + y, b * x
        if k >= discard:
            out[k - discard] = x
    return out


def lorenz(n: int, dt: float = 0.02, sigma: float = 10.0, rho: float = 28.0, beta: float = 8 / 3, component: int = 0,
           discard: int = 2000, random_state=None) -> np.ndarray:
    """One component of the Lorenz system integrated by fourth-order Runge–Kutta with step ``dt``.

    ``component=None`` returns all three components, shape (n, 3).
    """
    rng = np.random.default_rng(random_state)
    s = np.array([1.0, 1.0, 1.0]) + rng.normal(0, 0.1, 3)

    def f(v):
        x, y, z = v
        return np.array([sigma * (y - x), x * (rho - z) - y, x * y - beta * z])

    out = np.empty((n, 3))
    for k in range(discard + n):
        k1 = f(s)
        k2 = f(s + dt / 2 * k1)
        k3 = f(s + dt / 2 * k2)
        k4 = f(s + dt * k3)
        s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if k >= discard:
            out[k - discard] = s
    return out if component is None else out[:, component]


def fgn(n: int, H: float = 0.7, random_state=None) -> np.ndarray:
    """Fractional Gaussian noise with Hurst exponent :math:`H`, exact by circulant embedding (Davies–Harte).

    References
    ----------
    Davies, R. B., Harte, D. S. (1987). Tests for Hurst effect. Biometrika 74, 95–101.
    """
    rng = np.random.default_rng(random_state)
    k = np.arange(n + 1)
    gamma = 0.5 * ((k + 1.0) ** (2 * H) - 2 * k ** (2.0 * H) + np.abs(k - 1.0) ** (2 * H))
    row = np.concatenate([gamma, gamma[-2:0:-1]])
    lam = np.fft.fft(row).real
    lam = np.maximum(lam, 0.0)
    m = row.size
    W = rng.normal(size=m) + 1j * rng.normal(size=m)
    Z = np.fft.fft(np.sqrt(lam / m) * W)
    return Z.real[:n]


def fbm(n: int, H: float = 0.7, random_state=None) -> np.ndarray:
    """Fractional Brownian motion: cumulative sum of :func:`fgn` (starting at 0)."""
    return np.concatenate([[0.0], np.cumsum(fgn(n - 1, H, random_state))])


def periodic(n: int, period: int, noise: float = 0.0, random_state=None) -> np.ndarray:
    """A random pattern of ``period`` distinct values repeated, plus optional Gaussian noise."""
    rng = np.random.default_rng(random_state)
    pat = rng.permutation(period).astype(float) + rng.random(period) * 0.1
    y = np.tile(pat, n // period + 1)[:n]
    return y + noise * rng.normal(size=n)


def regime_switching(lengths: Sequence[int] = (200, 200, 200, 200),
                     regimes: Sequence[str] = ("noise", "ar", "chaos", "periodic"), *, scale: bool = True,
                     random_state=None) -> tuple[np.ndarray, list[int]]:
    """Concatenation of segments with different dynamics; returns the series and the true change points.

    Regimes: ``"noise"`` (Gaussian), ``"ar"`` (AR(1), :math:`\\phi=0.9`), ``"antiar"``
    (:math:`\\phi=-0.7`), ``"chaos"`` (logistic map), ``"henon"``, ``"periodic"``
    (period 7 plus noise), ``"fgn"`` (:math:`H=0.85`), ``"walk"`` (random walk).
    With ``scale=True`` every segment is standardized, so that the regimes differ
    in temporal organization only, not in mean or variance — the hard case for
    level-based detectors.
    """
    rng = np.random.default_rng(random_state)
    seeds = rng.integers(0, 2**31, size=len(lengths))
    parts = []
    for L, r, sd in zip(lengths, regimes, seeds):
        if r == "noise":
            x = white_noise(L, random_state=sd)
        elif r == "ar":
            x = ar1(L, 0.9, random_state=sd)
        elif r == "antiar":
            x = ar1(L, -0.7, random_state=sd)
        elif r == "chaos":
            x = logistic_map(L, random_state=sd)
        elif r == "henon":
            x = henon_map(L, random_state=sd)
        elif r == "periodic":
            x = periodic(L, 7, noise=0.3, random_state=sd)
        elif r == "fgn":
            x = fgn(L, 0.85, random_state=sd)
        elif r == "walk":
            x = np.cumsum(np.random.default_rng(sd).normal(size=L))
        else:
            raise ValueError(f"unknown regime {r!r}")
        if scale:
            x = (x - x.mean()) / (x.std() or 1.0)
        parts.append(x)
    bps = np.cumsum(lengths)[:-1].tolist()
    return np.concatenate(parts), [int(b) for b in bps]


def control_chart_patterns(n_per_class: int = 100, length: int = 60, *, mean: float = 30.0, sd: float = 2.0,
                           random_state=None) -> tuple[np.ndarray, np.ndarray]:
    """Six classic control chart patterns: normal, cyclic, increasing and decreasing trend, upward and downward shift.

    The six classes are those of the synthetic control chart data set of the
    UCI Machine Learning Repository; the parameters are ours, stated in units
    of :math:`\\sigma`: Gaussian noise around ``mean``; plus a sine of
    random amplitude (:math:`[1.5,2.5]\\,\\sigma`) and period (10–15 samples);
    plus a linear trend of slope :math:`\\pm[0.1,0.25]\\,\\sigma` per sample;
    plus a step of :math:`\\pm[1.5,3]\\,\\sigma` at a random time in the middle third.

    Returns
    -------
    X : ndarray of shape (6 * n_per_class, length)
    y : ndarray of str
        ``"normal"``, ``"cyclic"``, ``"up-trend"``, ``"down-trend"``, ``"up-shift"``, ``"down-shift"``.
    """
    rng = np.random.default_rng(random_state)
    t = np.arange(length)
    X, y = [], []
    for cls in ("normal", "cyclic", "up-trend", "down-trend", "up-shift", "down-shift"):
        for _ in range(n_per_class):
            x = mean + sd * rng.normal(size=length)
            if cls == "cyclic":
                x += sd * rng.uniform(1.5, 2.5) * np.sin(2 * np.pi * t / rng.uniform(10, 15) + rng.uniform(0, 2 * np.pi))
            elif cls.endswith("trend"):
                x += (1 if cls.startswith("up") else -1) * sd * rng.uniform(0.1, 0.25) * t
            elif cls.endswith("shift"):
                k = rng.integers(length // 3, 2 * length // 3)
                x += (1 if cls.startswith("up") else -1) * sd * rng.uniform(1.5, 3.0) * (t >= k)
            X.append(x)
            y.append(cls)
    return np.asarray(X), np.asarray(y)


def inject_shift(y, start: int, size: float, *, length: int | None = None) -> np.ndarray:
    """Add a step of ``size`` from ``start`` (for ``length`` samples, or to the end)."""
    out = np.asarray(y, dtype=float).copy()
    stop = out.size if length is None else start + length
    out[start:stop] += size
    return out
