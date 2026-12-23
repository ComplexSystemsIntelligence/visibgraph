> Empirical degree distribution P(k). Total degree, links to the past or links to the future. Largest degree reported (default: the maximum observed). Degrees 0..kmax and their relative frequencies.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.degree_distribution.html

# visibgraph.measures.degree_distribution

visibgraph.measures.degree_distribution(*G*, *which='total'*, *kmax=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/measures.html#degree_distribution)

Empirical degree distribution $P(k)$.

Parameters:

**G**`VisibilityGraph` or [`array`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``degrees`

**which**{“total”, “in”, “out”}

Total degree, links to the past or links to the future.

**kmax**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Largest degree reported (default: the maximum observed).

Returns:

**k, p**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Degrees `0..kmax` and their relative frequencies.
