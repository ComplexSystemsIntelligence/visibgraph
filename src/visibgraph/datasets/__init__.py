"""Data sets: synthetic generators, the six-sigma benchmark of the paper, and real series.

* generators with known structure — noise, AR(1), logistic and Hénon maps, the
  Lorenz system, fractional Gaussian noise and Brownian motion, periodic
  series, regime switching with known change points, control chart patterns;
* :func:`load_six_sigma_benchmark` — the benchmark of Ferenczi, Kummer and
  Abonyi (2026), regenerated value for value;
* real series — the Nile flow (a classic change point), Canadian lynx
  trappings and yearly sunspot numbers (cycles), and Tennessee Eastman process
  data (multivariate industrial monitoring).
"""

from ._bundled import TEP_FAULTS, load_lynx, load_nile, load_sunspots, load_tep
from .benchmark import SixSigmaBenchmark, inject_we_violation, load_six_sigma_benchmark
from .generators import (
    ar1,
    control_chart_patterns,
    fbm,
    fgn,
    henon_map,
    inject_shift,
    logistic_map,
    lorenz,
    periodic,
    regime_switching,
    white_noise,
)

__all__ = [
    "TEP_FAULTS",
    "SixSigmaBenchmark",
    "ar1",
    "control_chart_patterns",
    "fbm",
    "fgn",
    "henon_map",
    "inject_shift",
    "inject_we_violation",
    "load_lynx",
    "load_nile",
    "load_six_sigma_benchmark",
    "load_sunspots",
    "load_tep",
    "logistic_map",
    "lorenz",
    "periodic",
    "regime_switching",
    "white_noise",
]
