> Direction-aware Western Electric rules. Frozen Phase-I baseline; otherwise mu / sigma or the statistics of y. Which of the rules 1–4 to check. Merge overlapping triggering windows of the same rule and direction into one episode.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.western_electric.html

# visibgraph.spc.western_electric

visibgraph.spc.western_electric(*y*, *baseline=None*, ***, *mu=None*, *sigma=None*, *rules=(1,2,3,4)*, *merge=True*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/spc.html#western_electric)

Direction-aware Western Electric rules.

Parameters:

**y**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

The monitored series.

**baseline**`Baseline`, `optional`

Frozen Phase-I baseline; otherwise `mu`/`sigma` or the statistics of `y`.

**rules**[iterable](https://docs.python.org/3/glossary.html#term-iterable)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Which of the rules 1–4 to check.

**merge**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Merge overlapping triggering windows of the same rule and direction into one episode.

Returns:

[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

One row per violation (episode) with columns `rule` (1–4), `direction` (`"up"`/`"down"`), `start` and `end` (inclusive indices of the triggering window).

Notes

“Beyond $k\sigma$” is read inclusively, $|y-\mu|\ge k\sigma$ on the given side, consistent with the SPC zones of `spc_zones()`; rule 4 requires values strictly above (below) the centre line.

Examples

```
>>> western_electric([0, 0.2, 3.5, 0, -0.1], mu=0, sigma=1)
   rule direction  start  end
0     1        up      2    2

```
