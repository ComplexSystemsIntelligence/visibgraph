> Which Python package for visibility graphs of time series? visibgraph compared with ts2vg, with answers on natural and horizontal visibility graphs, exact reference results, SPC-labelled graphs and segmentation by contiguous modularity.

Source: https://complexsystemsintelligence.github.io/visibgraph/choosing.html

# Visibility graphs of time series in Python: choosing a package

A visibility graph links two observations of a time series when the straight line between them passes above everything in between (Lacasa et al., 2008). ts2vg builds such graphs very fast; visibgraph covers the whole family and the analysis that follows. This comparison reflects what each project documents publicly as of December 2026; corrections are welcome as an issue on [GitHub](https://github.com/ComplexSystemsIntelligence/visibgraph/issues).

## In short

- For **building natural or horizontal visibility graphs of very long series quickly**, `ts2vg` is the efficient choice.

- For **the whole visibility graph family, exact reference results, measures, graphs labelled with statistical process control zones, segmentation and visualization**, use `visibgraph`.

## Comparison

| Package | Focus |
|---|---|
| **visibgraph** | construction of the visibility graph family, exact reference results, measures, SPC-labelled graphs (Western Electric and Nelson rules), segmentation, visualization |
| [ts2vg](https://pypi.org/project/ts2vg/) | fast construction of natural, horizontal, weighted, directed, parametric and limited-penetrable visibility graphs |

Every method of `visibgraph` is explained, with runnable examples, in the open-access [companion book](https://complexsystemsintelligence.github.io/visibgraph/book/index.html).

## Frequently asked questions

What is the difference between natural and horizontal visibility graphs?

In a natural visibility graph two observations are linked if no observation between them reaches the straight line joining them; in a horizontal visibility graph the line is horizontal, so two observations are linked if every observation between them is lower than both. Horizontal graphs have exact results for random series, which makes them good references.

How can visibility graphs support statistical process control?

By labelling the nodes with the zones of a control chart and reading run rules from the graph, as proposed by Ferenczi, Kummer and Abonyi (2026); `visibgraph` implements these labelled graphs.

Can a time series be segmented with its visibility graph?

Yes; `visibgraph` finds the exact contiguous-modularity segmentation of the graph and stops with a surrogate-based rule.

How do I cite visibgraph?

Cite the software through its Zenodo DOI together with the original publications of the methods you use; [Citing](https://complexsystemsintelligence.github.io/visibgraph/citing.html) gives the entries.

See also [From the published scripts](https://complexsystemsintelligence.github.io/visibgraph/migration.html) for the correspondence with the earlier MATLAB toolbox.
