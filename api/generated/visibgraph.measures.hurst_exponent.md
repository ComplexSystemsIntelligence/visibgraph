> Hurst exponent from the power-law tail of the natural visibility graph. Lacasa et al. (2009) found γ=3-2H for fractional Brownian motion and γ=5-2H for fractional Gaussian noise;

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.hurst_exponent.html

# visibgraph.measures.hurst_exponent

visibgraph.measures.hurst_exponent(*y*, *process='fbm'*, *kmin=10*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/measures.html#hurst_exponent)

Hurst exponent from the power-law tail of the natural visibility graph.

Lacasa et al. (2009) found $\gamma=3-2H$ for fractional Brownian motion and $\gamma=5-2H$ for fractional Gaussian noise; the estimate inverts these relations with the tail above `kmin` (10 by default; `None` selects it by the Kolmogorov–Smirnov criterion). It is a rough estimator (finite-size effects, cut-off choice, strongly anti-persistent series) and is best used to compare series of equal length.

Returns:

[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

`H`, `gamma` and the fit details.
