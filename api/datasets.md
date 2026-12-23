> Data sets: synthetic generators, the six-sigma benchmark of the paper, and real series.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/datasets.html

# Data sets

Data sets: synthetic generators, the six-sigma benchmark of the paper, and real series.

- generators with known structure — noise, AR(1), logistic and Hénon maps, the Lorenz system, fractional Gaussian noise and Brownian motion, periodic series, regime switching with known change points, control chart patterns;

- [`load_six_sigma_benchmark()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_six_sigma_benchmark.html#visibgraph.datasets.load_six_sigma_benchmark) — the benchmark of Ferenczi, Kummer and Abonyi (2026), regenerated value for value;

- real series — the Nile flow (a classic change point), Canadian lynx trappings and yearly sunspot numbers (cycles), and Tennessee Eastman process data (multivariate industrial monitoring).

The six-sigma benchmark, bundled series and generators.

## Classes

| [`SixSigmaBenchmark`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.SixSigmaBenchmark.html#visibgraph.datasets.SixSigmaBenchmark)(X, rule, direction, start, ...) | Container of the benchmark. |
|---|---|

## Functions

| [`ar1`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.ar1.html#visibgraph.datasets.ar1)(n[, phi, sigma, random_state, burn]) | First-order autoregressive process $y_t=\phi y_{t-1}+\varepsilon_t$. |
|---|---|
| [`control_chart_patterns`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.control_chart_patterns.html#visibgraph.datasets.control_chart_patterns)([n_per_class, ...]) | Six classic control chart patterns: normal, cyclic, increasing and decreasing trend, upward and downward shift. |
| [`fbm`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.fbm.html#visibgraph.datasets.fbm)(n[, H, random_state]) | Fractional Brownian motion: cumulative sum of [`fgn()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.fgn.html#visibgraph.datasets.fgn) (starting at 0). |
| [`fgn`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.fgn.html#visibgraph.datasets.fgn)(n[, H, random_state]) | Fractional Gaussian noise with Hurst exponent $H$, exact by circulant embedding (Davies–Harte). |
| [`henon_map`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.henon_map.html#visibgraph.datasets.henon_map)(n[, a, b, discard, random_state]) | $x$ component of the Hénon map $x_{t+1}=1-ax_t^2+y_t$, $y_{t+1}=bx_t$. |
| [`inject_shift`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.inject_shift.html#visibgraph.datasets.inject_shift)(y, start, size, *[, length]) | Add a step of `size` from `start` (for `length` samples, or to the end). |
| [`inject_we_violation`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.inject_we_violation.html#visibgraph.datasets.inject_we_violation)(ts, rule, mean, std, nr, pr) | Inject one Western Electric violation as in the published generator. |
| [`load_lynx`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_lynx.html#visibgraph.datasets.load_lynx)() | Annual Canadian lynx trappings, 1821–1934 (Campbell and Walker, 1977; R `datasets`). |
| [`load_nile`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_nile.html#visibgraph.datasets.load_nile)() | Annual flow of the Nile at Aswan, 1871–1970 (10^8 m^3), with a change point near 1898. |
| [`load_six_sigma_benchmark`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_six_sigma_benchmark.html#visibgraph.datasets.load_six_sigma_benchmark)([n_per_class, ...]) | Regenerate the benchmark of Ferenczi, Kummer and Abonyi (2026). |
| [`load_sunspots`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_sunspots.html#visibgraph.datasets.load_sunspots)() | Yearly sunspot numbers, 1700–1988 (Tong, 1996; R `datasets`). |
| [`load_tep`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_tep.html#visibgraph.datasets.load_tep)([fault, split]) | Tennessee Eastman process data (Downs and Vogel, 1993; Braatz data sets). |
| [`logistic_map`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.logistic_map.html#visibgraph.datasets.logistic_map)(n[, r, x0, discard, random_state]) | Logistic map $x_{t+1}=rx_t(1-x_t)$ (fully chaotic at $r=4$). |
| [`lorenz`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.lorenz.html#visibgraph.datasets.lorenz)(n[, dt, sigma, rho, beta, component, ...]) | One component of the Lorenz system integrated by fourth-order Runge–Kutta with step `dt`. |
| [`periodic`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.periodic.html#visibgraph.datasets.periodic)(n, period[, noise, random_state]) | A random pattern of `period` distinct values repeated, plus optional Gaussian noise. |
| [`regime_switching`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.regime_switching.html#visibgraph.datasets.regime_switching)([lengths, regimes, scale, ...]) | Concatenation of segments with different dynamics; returns the series and the true change points. |
| [`white_noise`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.white_noise.html#visibgraph.datasets.white_noise)(n[, dist, random_state]) | Independent, identically distributed values: `"normal"`, `"uniform"`, `"exponential"` or `"cauchy"`. |

## Constants

| [`TEP_FAULTS`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.TEP_FAULTS.html#visibgraph.datasets.TEP_FAULTS) |  |
|---|---|
