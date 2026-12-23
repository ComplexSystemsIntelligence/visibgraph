> Ordinal (Bandt–Pompe) pattern code of every embedding vector. The vector (y_t,y_t+τ,…,y_t+(d-1)τ) is replaced by the permutation that sorts it, encoded as an integer in 0..d!-1 (Lehmer code). The result has N-(d-1)τ elements.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.ordinal_patterns.html

# visibgraph.symbolic.ordinal_patterns

visibgraph.symbolic.ordinal_patterns(*y*, *order=3*, *delay=1*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/symbolic.html#ordinal_patterns)

Ordinal (Bandt–Pompe) pattern code of every embedding vector.

The vector $(y_t,y_{t+\tau},\dots,y_{t+(d-1)\tau})$ is replaced by the permutation that sorts it, encoded as an integer in $0..d!-1$ (Lehmer code). The result has $N-(d-1)\tau$ elements.

References

Bandt, C., Pompe, B. (2002). Permutation entropy: A natural complexity measure for time series. Phys. Rev. Lett. 88, 174102.

Examples

```
>>> ordinal_patterns([1, 2, 3, 2, 1], order=3).tolist()
[0, 1, 5]

```
