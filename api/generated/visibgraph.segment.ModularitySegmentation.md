> Result of modularity_segmentation(). Change points of the optimal segmentation (start indices of segments 2..K). Number of segments K^* of the optimum.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.ModularitySegmentation.html

# visibgraph.segment.ModularitySegmentation

classvisibgraph.segment.ModularitySegmentation(*boundaries*, *n_segments*, *modularity*, *profile*, *segmentations*, *n*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/segment.html#ModularitySegmentation)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Result of [`modularity_segmentation()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.modularity_segmentation.html#visibgraph.segment.modularity_segmentation).

Attributes:

**boundaries**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Change points of the optimal segmentation (start indices of segments 2..K).

**n_segments**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Number of segments $K^*$ of the optimum.

**modularity**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Its modularity $Q^*$.

**profile**[`pandas.Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series)

$Q^*_K$ of the best segmentation with exactly $K$ segments.

**segmentations**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

$K\mapsto$ change points of the best $K$-segmentation.

labels()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/segment.html#ModularitySegmentation.labels)

Segment index of every node.
