> Difference visibility graph: edges of the NVG that are not in the HVG. Because the HVG is a subgraph of the NVG, the difference keeps exactly the lines of sight that are not horizontal-feasible;

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.difference_visibility_graph.html

# visibgraph.construct.difference_visibility_graph

visibgraph.construct.difference_visibility_graph(*y*, *t=None*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/variants.html#difference_visibility_graph)

Difference visibility graph: edges of the NVG that are not in the HVG.

Because the HVG is a subgraph of the NVG, the difference keeps exactly the lines of sight that are not horizontal-feasible; its degree sequence was proposed as a noise-robust feature of EEG epochs.

References

Zhu, G., Li, Y., Wen, P. (2014). Analysis and classification of sleep stages based on difference visibility graphs from a single-channel EEG signal. IEEE J. Biomed. Health Inform. 18, 1813–1821.
