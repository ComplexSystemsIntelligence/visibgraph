> Greedy binary segmentation with the squared-error cost. Splits the segment whose best split reduces the cost most, until n_bkps change points are found or the reduction falls below penalty.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.binary_segmentation.html

# visibgraph.segment.binary_segmentation

visibgraph.segment.binary_segmentation(*signal*, *n_bkps=None*, *penalty=None*, ***, *min_size=2*, *standardize=True*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/segment.html#binary_segmentation)

Greedy binary segmentation with the squared-error cost.

Splits the segment whose best split reduces the cost most, until `n_bkps` change points are found or the reduction falls below `penalty`.
