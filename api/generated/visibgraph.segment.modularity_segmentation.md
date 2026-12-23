> Exact contiguous segmentation of a visibility graph by modularity. The modularity of a partition into node sets c is additive, where L_c is the number (weight) of edges inside c, mathbbE[L_c] its expectation under a null model, m…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.modularity_segmentation.html

# visibgraph.segment.modularity_segmentation

visibgraph.segment.modularity_segmentation(*G*, *n_segments='auto'*, ***, *max_segments=12*, *min_size=2*, *resolution=1.0*, *weight=None*, *null='span'*, *surrogate='iaaft'*, *n_surrogates=19*, *quantile=0.95*, *random_state=0*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/segment.html#modularity_segmentation)

Exact contiguous segmentation of a visibility graph by modularity.

The modularity of a partition into node sets $c$ is additive,

$$
Q=\frac1m\sum_c\Bigl[L_c-\gamma\,\mathbb{E}[L_c]\Bigr],
$$

where $L_c$ is the number (weight) of edges inside $c$, $\mathbb{E}[L_c]$ its expectation under a null model, $m$ the number of edges and $\gamma$ the resolution. Restricting the sets to runs of consecutive nodes, the best $K$-segmentation satisfies the Bellman recursion

$$
F_K(b)=\max_{a<b} F_{K-1}(a)+q(a,b),\qquad F_0(0)=0,
$$

with $q(a,b)$ the term of the segment $a..b-1$. Internal and expected edge counts of all segments ending at $b$ are updated incrementally in $O(N)$, so the whole table costs $O(K_{\max}N^2)$ time and $O(K_{\max}N)$ memory, and returns the certified optimum for every $K\le K_{\max}$.

Null models (`null`):

- `"configuration"` — $\mathbb{E}[A_{ij}]=k_ik_j/2m$, the Newman–Girvan modularity. Visibility edges are short, so this null rewards cutting any series into many balanced pieces;

- `"span"` (default) — $\mathbb{E}[A_{ij}]=f(|i-j|)$, the empirical probability that two observations at that distance see each other, a spatial null model in the sense of Expert et al. (2011). It removes the locality bias: a segment gains only if its observations see each other more often than observations at the same distances elsewhere;

- `"spatial"` — $\mathbb{E}[A_{ij}]=k_ik_jf(|i-j|)$, the degree-corrected (gravity) version of Expert et al. (2011).

Number of segments (`n_segments`): an integer fixes $K$; `None` takes the $K$ of largest $Q$ (which tends to over-segment, since the optimum adapts to noise); `"auto"` adds segments while the gain $Q^*_K-Q^*_{K-1}$ exceeds the `quantile` of the gains obtained on surrogate series (`"iaaft"`: stationary, same values and spectrum; `"shuffle"`: uncorrelated) — a surrogate-calibrated stopping rule.

Parameters:

**G**`VisibilityGraph`

**n_segments**[`int`](https://docs.python.org/3/builtins/functions.html#int), [`None`](https://docs.python.org/3/builtins/constants.html#None) or “auto”

**max_segments**[`int`](https://docs.python.org/3/builtins/functions.html#int)

$K_{\max}$.

**min_size**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Minimal number of nodes per segment.

**resolution**[`float`](https://docs.python.org/3/builtins/functions.html#float)

$\gamma$.

**weight**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Edge weight (see `VisibilityGraph.weight()`).

Returns:

[`ModularitySegmentation`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.ModularitySegmentation.html#visibgraph.segment.ModularitySegmentation)

References

Expert, P., Evans, T. S., Blondel, V. D., Lambiotte, R. (2011). Uncovering space-independent communities in spatial networks. PNAS 108, 7663–7668.

Examples

```
>>> import visibgraph as vg
>>> nile = vg.datasets.load_nile()
>>> res = vg.modularity_segmentation(vg.nvg(nile), n_segments=2, min_size=10)
>>> int(nile.index[res.boundaries[0]])
1895

```
