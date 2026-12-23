> Regenerate the benchmark of Ferenczi, Kummer and Abonyi (2026). Series per class (1000 in the paper). Length of a series (100 in the paper). Rules to include (0 = control).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_six_sigma_benchmark.html

# visibgraph.datasets.load_six_sigma_benchmark

visibgraph.datasets.load_six_sigma_benchmark(*n_per_class=1000*, *length=100*, ***, *classes=(0,1,2,3,4)*, *seed=42*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/datasets/benchmark.html#load_six_sigma_benchmark)

Regenerate the benchmark of Ferenczi, Kummer and Abonyi (2026).

Parameters:

**n_per_class**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Series per class (1000 in the paper).

**length**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Length of a series (100 in the paper).

**classes**[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Rules to include (0 = control).

**seed**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Seed of both generators (42 in the paper).

Returns:

[`SixSigmaBenchmark`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.SixSigmaBenchmark.html#visibgraph.datasets.SixSigmaBenchmark)

Examples

```
>>> from visibgraph.datasets import load_six_sigma_benchmark
>>> b = load_six_sigma_benchmark(n_per_class=2)
>>> b.X.shape, b.labels[:4].tolist()
((10, 100), ['0', '0', '1up', '1down'])

```

## Examples using `visibgraph.datasets.load_six_sigma_benchmark`

!

[SPC-labelled horizontal visibility graphs](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_01_labelled_hvg.html)

SPC-labelled horizontal visibility graphs

!

[Transition networks and zone ladders](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_03_zone_ladders.html)

Transition networks and zone ladders

!

[What the graph adds to the labels: visibility enrichment](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_04_label_enrichment.html)

What the graph adds to the labels: visibility enrichment

!

[The six-sigma benchmark](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_06_benchmark.html)

The six-sigma benchmark

!

[Reproducing and extending the classification study](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_07_reproduction.html)

Reproducing and extending the classification study

!

[Monitoring a stream with labelled visibility graphs](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_08_monitoring.html)

Monitoring a stream with labelled visibility graphs
