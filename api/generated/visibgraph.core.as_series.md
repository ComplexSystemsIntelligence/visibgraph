> Convert the input of a builder to float arrays (y, t) and an optional index. y may be a list, a NumPy array or a pandas.Series;

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.core.as_series.html

# visibgraph.core.as_series

visibgraph.core.as_series(*y*, *t=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/core.html#as_series)

Convert the input of a builder to float arrays `(y,t)` and an optional index.

`y` may be a list, a NumPy array or a [`pandas.Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series); the index of a Series with a [`DatetimeIndex`](https://pandas.pydata.org/docs/reference/api/pandas.DatetimeIndex.html#pandas.DatetimeIndex) or numeric index becomes the time axis when `t` is not given (datetimes are converted to seconds since the first observation). Time stamps must be strictly increasing.
