> Maximum-likelihood exponent λ of an exponential (geometric) degree tail. For P(k)propto e^-λ k, k≥ k_min, the estimate is hatλ=lnbigl(1+1/(bar k-k_min)bigr), where bar k is the mean of the degrees ≥ k_min.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.exponential_fit.html

# visibgraph.measures.exponential_fit

visibgraph.measures.exponential_fit(*G*, *kmin=None*, *which='total'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/measures.html#exponential_fit)

Maximum-likelihood exponent $\lambda$ of an exponential (geometric) degree tail.

For $P(k)\propto e^{-\lambda k}$, $k\ge k_{\min}$, the estimate is $\hat\lambda=\ln\bigl(1+1/(\bar k-k_{\min})\bigr)$, where $\bar k$ is the mean of the degrees $\ge k_{\min}$. For the HVG of an i.i.d. series $\lambda=\ln(3/2)\approx0.405$ for every $k_{\min}$ (the geometric law is memoryless); correlated stochastic series give larger and chaotic series smaller tail exponents (Luque et al., 2009; Lacasa and Toral, 2010).

Parameters:

**kmin**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Start of the tail; by default one above the median degree.

Returns:

[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

`lambda`, `kmin`, `n_tail` and the standard error `se`.

Notes

The tail must exclude the smallest degrees: the mean degree of the HVG of *any* aperiodic series tends to 4, so the fit from $k_{\min}=2$ returns $\ln(3/2)$ whatever the dynamics.
