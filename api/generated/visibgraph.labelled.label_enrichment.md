> Over- and under-representation of visibility between label classes. The expected number of edges between classes ane b under a random relabelling of the nodes (labels permuted, graph fixed) is E,2n_an_b/(N(N-1)), and…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_enrichment.html

# visibgraph.labelled.label_enrichment

visibgraph.labelled.label_enrichment(*G*, *labels=None*, *names=None*, ***, *n_permutations=0*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/labelled.html#label_enrichment)

Over- and under-representation of visibility between label classes.

The expected number of edges between classes $a\ne b$ under a random relabelling of the nodes (labels permuted, graph fixed) is $E\,2n_an_b/(N(N-1))$, and $E\,n_a(n_a-1)/(N(N-1))$ within a class, where $E$ is the number of edges and $n_a$ the class sizes. The function returns the observed counts, these exact expectations, their $\log_2$ ratio and, with `n_permutations>0`, permutation $z$-scores.

Returns:

[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

One row per unordered pair of classes with columns `a`, `b`, `observed`, `expected`, `log2_ratio` and (optionally) `z`.
