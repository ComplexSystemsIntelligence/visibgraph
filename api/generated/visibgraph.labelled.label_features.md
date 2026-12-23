> Label-aware features of a labelled visibility graph. "counts" — occupancy of every class (count_<a>);

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_features.html

# visibgraph.labelled.label_features

visibgraph.labelled.label_features(*G*, *labels=None*, *names=None*, ***, *include=('counts','visibility','transitions')*, *n_labels=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/labelled.html#label_features)

Label-aware features of a labelled visibility graph.

- `"counts"` — occupancy of every class (`count_<a>`);

- `"visibility"` — number of visibility edges between every unordered pair of classes, the entries of the zone-aggregated graph (`vis_<a>_<b>`);

- `"transitions"` — number of transitions between consecutive observations for every ordered pair (`trans_<a>_<b>`), the state transition network.

Every class of the alphabet gets its columns, also when it does not occur, so that the features of different series line up.

## Examples using `visibgraph.labelled.label_features`

!

[Reproducing and extending the classification study](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_07_reproduction.html)

Reproducing and extending the classification study

!

[Monitoring a stream with labelled visibility graphs](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/04_spc/plot_08_monitoring.html)

Monitoring a stream with labelled visibility graphs
