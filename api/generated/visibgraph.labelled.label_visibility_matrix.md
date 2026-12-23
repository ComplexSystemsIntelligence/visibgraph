> Matrix of visibility statistics between label classes. Entry (a,b) aggregates the edges (i,j) with {ell_i,ell_j}={a,b} (the matrix is symmetric; the diagonal holds the self-visibility of a class).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.labelled.label_visibility_matrix.html

# visibgraph.labelled.label_visibility_matrix

visibgraph.labelled.label_visibility_matrix(*G*, *labels=None*, *names=None*, ***, *statistic='count'*, *unit='index'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/labelled.html#label_visibility_matrix)

Matrix of visibility statistics between label classes.

Entry $(a,b)$ aggregates the edges $(i,j)$ with $\{\ell_i,\ell_j\}=\{a,b\}$ (the matrix is symmetric; the diagonal holds the self-visibility of a class).

Parameters:

**statistic**{“count”, “mean_span”, “median_span”, “min_span”, “max_span”, “density”}

`"density"` divides the counts by the number of node pairs of the two classes.

**unit**{“index”, “time”}

Unit of the spans.
