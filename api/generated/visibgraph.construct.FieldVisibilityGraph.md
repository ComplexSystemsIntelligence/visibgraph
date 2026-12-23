> Visibility graph of a 2-D field; nodes are pixels in row-major order. Pairs of flat pixel indices i<j. 0 = row, 1 = column, 2 = main diagonal, 3 = anti-diagonal.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.FieldVisibilityGraph.html

# visibgraph.construct.FieldVisibilityGraph

classvisibgraph.construct.FieldVisibilityGraph(*field*, *edges*, *direction*, *kind*, *directions*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/spatial.html#FieldVisibilityGraph)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Visibility graph of a 2-D field; nodes are pixels in row-major order.

Attributes:

**field**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`R`, `C`)

**edges**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`E`, 2)

Pairs of flat pixel indices $i<j$.

**direction**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (E,)

0 = row, 1 = column, 2 = main diagonal, 3 = anti-diagonal.

degree()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/spatial.html#FieldVisibilityGraph.degree)

Degrees of the pixels (flat).

degree_image()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/spatial.html#FieldVisibilityGraph.degree_image)

Degrees arranged as the field, shape (R, C) — the *degree image*.

to_networkx()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/spatial.html#FieldVisibilityGraph.to_networkx)

NetworkX graph with pixel coordinates `row`, `col` and `value`.
