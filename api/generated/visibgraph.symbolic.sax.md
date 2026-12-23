> Symbolic aggregate approximation (SAX) of a series. The series is z-normalized, optionally averaged over n_segments equal pieces (piecewise aggregate approximation), and every value replaced by the index of its interval among the…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.sax.html

# visibgraph.symbolic.sax

visibgraph.symbolic.sax(*y*, *alphabet_size=4*, *n_segments=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/symbolic.html#sax)

Symbolic aggregate approximation (SAX) of a series.

The series is z-normalized, optionally averaged over `n_segments` equal pieces (piecewise aggregate approximation), and every value replaced by the index of its interval among the `alphabet_size` equiprobable intervals of the standard normal distribution.

References

Lin, J., Keogh, E., Lonardi, S., Chiu, B. (2003). A symbolic representation of time series, with implications for streaming algorithms. Proc. 8th ACM SIGMOD Workshop on Research Issues in Data Mining and Knowledge Discovery, 2–11.
