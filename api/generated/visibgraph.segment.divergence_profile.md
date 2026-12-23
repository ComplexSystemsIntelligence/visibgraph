> Divergence of the visibility structure before and after every time point. For every τ the graphs of the windows [τ-m,τ) and [τ,τ+m) are compared through their degree distributions (representation="degree") or size-4 motif…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.divergence_profile.html

# visibgraph.segment.divergence_profile

visibgraph.segment.divergence_profile(*y*, *t=None*, ***, *width*, *kind='hvg'*, *representation='degree'*, *statistic='jsd'*, *graph=None*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/segment.html#divergence_profile)

Divergence of the visibility structure before and after every time point.

For every $\tau$ the graphs of the windows $[\tau-m,\tau)$ and $[\tau,\tau+m)$ are compared through their degree distributions (`representation="degree"`) or size-4 motif profiles (`"motif"`) with the Jensen–Shannon divergence. Under a stationary regime the two windows are exchangeable and the divergence fluctuates around a small level that shrinks with $m$; a change of the dynamics — of the correlation structure, not only of the level — produces a peak at the change point. Because the HVG is invariant under monotone transformations, the HVG profile is insensitive to pure changes of mean or scale and responds to changes of the temporal organization; use `kind="nvg"` to see level shifts as well.

Returns:

[`pandas.Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series)

Divergence indexed by the time of the split point $\tau$ (`m<=tau<=N-m`).
