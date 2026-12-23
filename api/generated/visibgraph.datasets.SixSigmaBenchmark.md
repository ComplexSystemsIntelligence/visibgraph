> Container of the benchmark. Injected rule (0 = control). Position and length of the injected pattern (-1, 0 for control). Frozen Phase-I statistics of every series (before the injection).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.SixSigmaBenchmark.html

# visibgraph.datasets.SixSigmaBenchmark

classvisibgraph.datasets.SixSigmaBenchmark(*X*, *rule*, *direction*, *start*, *length*, *mean*, *std*, *params=<factory>*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/datasets/benchmark.html#SixSigmaBenchmark)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Container of the benchmark.

Attributes:

**X**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`n_series`, `length`)

**rule**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Injected rule (0 = control).

**direction**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

`"up"`, `"down"` or `"none"`.

**start, length**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Position and length of the injected pattern (-1, 0 for control).

**mean, std**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`float`](https://docs.python.org/3/builtins/functions.html#float)

Frozen Phase-I statistics of every series (before the injection).

baseline(*i*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/datasets/benchmark.html#SixSigmaBenchmark.baseline)

Frozen [`Baseline`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.Baseline.html#visibgraph.symbolic.Baseline) of series `i`.

propertylabels

Class labels `"0"`, `"1up"`, `"1down"`, …, `"4down"`.

to_frame()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/datasets/benchmark.html#SixSigmaBenchmark.to_frame)

The benchmark in the column layout of the published CSV file.

windows(*width=10*, *random_state=0*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/datasets/benchmark.html#SixSigmaBenchmark.windows)

One window of `width` points per series, containing the injected pattern.

For a series with an injection the window start is drawn uniformly among the positions for which the whole pattern lies inside the window; for a control series it is drawn uniformly over the series. This is the event-centred protocol of the case study of Ferenczi et al. (2026).

Returns:

**Xw**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`n_series`, `width`)

The windows.

**Zw**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`n_series`, `width`)

Their SPC zones (frozen baselines of the series).

**starts**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Window starts.

zones()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/datasets/benchmark.html#SixSigmaBenchmark.zones)

SPC zone codes of all series with their frozen baselines, shape like `X`.
