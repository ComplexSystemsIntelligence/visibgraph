> pandas accessor: series.vg builds and analyzes visibility graphs of a Series. Importing visibgraph registers the accessor: VisibilityAccessor (series)

Source: https://complexsystemsintelligence.github.io/visibgraph/api/accessor.html

# pandas accessor

pandas accessor: `series.vg` builds and analyzes visibility graphs of a Series.

Importing `visibgraph` registers the accessor:

```python
import pandas as pd, visibgraph
s = pd.Series(values, index=pd.date_range("2026-01-01", periods=500, freq="h"))
G = s.vg.hvg()                      # VisibilityGraph with datetime-based time stamps
s.vg.features(kind="nvg")           # dict of graph features
s.vg.zones()                        # SPC zones as a categorical Series
s.vg.window_features(width=50)      # DataFrame indexed like the Series

```

The series.vg accessor.

## Classes

| [`VisibilityAccessor`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.accessor.VisibilityAccessor.html#visibgraph.accessor.VisibilityAccessor)(series) | Visibility graphs of a [`pandas.Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series)(`series.vg`). |
|---|---|
