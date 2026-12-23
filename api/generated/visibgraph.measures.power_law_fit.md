> Exponent γ of a power-law degree tail P(k)propto k^-γ. Uses the discrete maximum-likelihood approximation hatγ=1+nbigl[Σlnfrack_ik_min-1/2bigr]^-1;

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.power_law_fit.html

# visibgraph.measures.power_law_fit

visibgraph.measures.power_law_fit(*G*, *kmin=None*, *which='total'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/measures.html#power_law_fit)

Exponent $\gamma$ of a power-law degree tail $P(k)\propto k^{-\gamma}$.

Uses the discrete maximum-likelihood approximation $\hat\gamma=1+n\bigl[\sum\ln\frac{k_i}{k_{\min}-1/2}\bigr]^{-1}$; without `kmin` the lower cut-off minimizing the Kolmogorov–Smirnov distance is chosen (Clauset, Shalizi and Newman, 2009).

Returns:

[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

`gamma`, `kmin`, `n_tail`, `ks` (KS distance) and `se`.
