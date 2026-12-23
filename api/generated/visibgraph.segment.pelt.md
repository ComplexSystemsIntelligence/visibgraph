> Optimal segmentation with a linear penalty by PELT (Killick et al., 2012). Minimizes Σ_sC(segment_s)+β K with the squared-error (piecewise constant mean) cost over all segmentations;

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.pelt.html

# visibgraph.segment.pelt

visibgraph.segment.pelt(*signal*, *penalty=None*, ***, *min_size=2*, *standardize=True*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/segment.html#pelt)

Optimal segmentation with a linear penalty by PELT (Killick et al., 2012).

Minimizes $\sum_{s}C(\text{segment}_s)+\beta K$ with the squared-error (piecewise constant mean) cost over all segmentations; the pruning keeps the expected cost linear in the length.

Parameters:

**signal**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of``shape` (n,) `or` (`n`, `d`)

E.g. a table of [`window_features()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.window_features.html#visibgraph.segment.window_features) (numeric columns).

**penalty**[`float`](https://docs.python.org/3/builtins/functions.html#float), `optional`

$\beta$; default $2d\ln n$ (BIC-like), on standardized columns.

**min_size**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Minimal segment length.

**standardize**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Scale every column to unit variance first.

Returns:

[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Change points (start indices of the segments after the first), increasing.

References

Killick, R., Fearnhead, P., Eckley, I. A. (2012). Optimal detection of changepoints with a linear computational cost. J. Am. Stat. Assoc. 107, 1590–1598.
