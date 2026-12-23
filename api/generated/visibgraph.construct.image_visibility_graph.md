> Visibility graph of a two-dimensional field or gray-scale image. Horizontal or natural visibility along each line. Rows and columns, or rows, columns and both diagonals.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.image_visibility_graph.html

# visibgraph.construct.image_visibility_graph

visibgraph.construct.image_visibility_graph(*Z*, ***, *kind='hvg'*, *directions=4*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/spatial.html#image_visibility_graph)

Visibility graph of a two-dimensional field or gray-scale image.

Parameters:

**Z**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of``shape` (`R`, `C`)

The field.

**kind**{“hvg”, “nvg”}

Horizontal or natural visibility along each line.

**directions**{4, 8}

Rows and columns, or rows, columns and both diagonals.

References

Lacasa, L., Iacovacci, J. (2017). Visibility graphs of random scalar fields and spatial data. Phys. Rev. E 96, 012318. Iacovacci, J., Lacasa, L. (2020). Visibility graphs for image processing. IEEE Trans. Pattern Anal. Mach. Intell. 42, 974–987.

Examples

```
>>> import numpy as np, visibgraph as vg
>>> F = vg.image_visibility_graph(np.random.default_rng(1).random((60, 60)))
>>> 7.0 < float(F.degree_image()[10:-10, 10:-10].mean()) < 8.5
True

```
