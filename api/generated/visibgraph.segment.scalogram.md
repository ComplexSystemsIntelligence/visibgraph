> Visibility scalogram: a window statistic over all widths and positions. For every width m in widths and every window centre the statistic of the window graph is computed;

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.scalogram.html

# visibgraph.segment.scalogram

visibgraph.segment.scalogram(*y*, *t=None*, ***, *widths=None*, *kind='hvg'*, *statistic='lambda'*, *step=None*, *reference=None*, *graph=None*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/segment.html#scalogram)

Visibility scalogram: a window statistic over all widths and positions.

For every width $m$ in `widths` and every window centre the statistic of the window graph is computed; the result is a table with one row per width and one column per centre (NaN where the window does not fit), the analogue of a wavelet scalogram for visibility structure. With the HVG exponent $\lambda$ (default) and `reference=np.log(1.5)`, the map shows where and on which scale the series departs from uncorrelated behaviour (correlated: above, chaotic: below the reference).

Parameters:

**widths**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Window widths; by default 12 geometrically spaced widths between 32 and N/4.

**statistic**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) or [`callable()`](https://docs.python.org/3/builtins/functions.html#callable)

`"lambda"`, `"mean_degree"`, `"irreversibility"`, `"mean_span"`, `"max_degree"` or a function of a `VisibilityGraph`.

**step**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Shift between window centres (default: about N/200).

**reference**[`float`](https://docs.python.org/3/builtins/functions.html#float), `optional`

Subtracted from every value.
