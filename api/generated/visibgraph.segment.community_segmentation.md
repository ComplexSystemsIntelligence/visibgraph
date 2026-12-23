> Segmentation by community detection, the approach of earlier VG segmentation studies. Communities are found without a contiguity constraint (Louvain or greedy modularity);

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.community_segmentation.html

# visibgraph.segment.community_segmentation

visibgraph.segment.community_segmentation(*G*, *method='louvain'*, ***, *random_state=0*, *resolution=1.0*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/segment.html#community_segmentation)

Segmentation by community detection, the approach of earlier VG segmentation studies.

Communities are found without a contiguity constraint (Louvain or greedy modularity); the boundaries are the time points where the community label changes. The result reports the modularity and the fraction of nodes that lie in a community run shorter than the community itself (non-contiguity).

Returns:

[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

`boundaries`, `labels`, `modularity`, `n_communities`, `noncontiguous_fraction`.

## Examples using `visibgraph.segment.community_segmentation`

!

[Optimal contiguous modularity segmentation](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_03_modularity_dp.html)

Optimal contiguous modularity segmentation

!

[Comparing the segmentation methods](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_04_comparison.html)

Comparing the segmentation methods
