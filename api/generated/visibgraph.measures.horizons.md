> Visibility horizons: distance to the farthest visible neighbor in the past and in the future. h^leftarrow_i=i-min{j:(j,i)∈ E} and h^rightarrow_i=max{j:(i,j)∈ E}-i (0 if there is none); in time units with unit="time".

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.horizons.html

# visibgraph.measures.horizons

visibgraph.measures.horizons(*G*, *unit='index'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/measures.html#horizons)

Visibility horizons: distance to the farthest visible neighbor in the past and in the future.

Returns:

**left, right**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

$h^{\leftarrow}_i=i-\min\{j:(j,i)\in E\}$ and $h^{\rightarrow}_i=\max\{j:(i,j)\in E\}-i$ (0 if there is none); in time units with `unit="time"`.
