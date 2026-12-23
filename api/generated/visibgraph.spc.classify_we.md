> Class of a series under the WE rules with the priority 4 → 3 → 2 → 1 of the reference detector. Returns (rule, direction), or (0, "none") if no rule fires.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.spc.classify_we.html

# visibgraph.spc.classify_we

visibgraph.spc.classify_we(*y*, *baseline=None*, ***, *mu=None*, *sigma=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/spc.html#classify_we)

Class of a series under the WE rules with the priority 4 → 3 → 2 → 1 of the reference detector.

Returns `(rule,direction)`, or `(0,"none")` if no rule fires. This is the deterministic rule engine that the graph-based classifiers of Ferenczi et al. (2026) are compared with ([`visibgraph.ml`](https://complexsystemsintelligence.github.io/visibgraph/api/ml.html#module-visibgraph.ml)).
