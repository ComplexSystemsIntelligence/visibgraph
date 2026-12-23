> State transition network of a label sequence. Label codes of consecutive observations (e.g. spc_zones()). Names of the codes (all codes become nodes, also unobserved ones).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.state_transition_network.html

# visibgraph.labelled.state_transition_network

visibgraph.labelled.state_transition_network(*labels*, *names=None*, ***, *weighting='frequency'*, *keep_self_loops=True*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/labelled.html#state_transition_network)

State transition network of a label sequence.

Parameters:

**labels**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Label codes of consecutive observations (e.g. `spc_zones()`).

**names**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Names of the codes (all codes become nodes, also unobserved ones).

**weighting**{“frequency”, “probability”, “distance”}

`"frequency"`: the number of transitions (self-loops measure the persistence of a state); `"probability"`: row-normalized frequency, the transition probability of a first-order Markov chain; `"distance"`: the frequency multiplied by the zone distance $|a-b|$, so that large jumps between zones dominate (self-loops get zero weight).

Returns:

[`networkx.DiGraph`](https://networkx.org/documentation/stable/reference/classes/digraph.html#networkx.DiGraph)

Nodes carry `code`, `name` and `occupancy` (number of observations), edges `count`, `probability`, `distance` and `weight`.

Examples

```
>>> G = state_transition_network([3, 4, 4, 5, 4, 3], names=["LCL","A-","B-","C-","C+","B+","A+","UCL"])
>>> G["C+"]["C+"]["count"], round(G["C+"]["B+"]["probability"], 3)
(1, 0.333)

```
