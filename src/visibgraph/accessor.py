"""pandas accessor: ``series.vg`` builds and analyzes visibility graphs of a Series.

Importing :mod:`visibgraph` registers the accessor::

    import pandas as pd, visibgraph
    s = pd.Series(values, index=pd.date_range("2026-01-01", periods=500, freq="h"))
    G = s.vg.hvg()                      # VisibilityGraph with datetime-based time stamps
    s.vg.features(kind="nvg")           # dict of graph features
    s.vg.zones()                        # SPC zones as a categorical Series
    s.vg.window_features(width=50)      # DataFrame indexed like the Series
"""

from __future__ import annotations

import pandas as pd

__all__ = ["VisibilityAccessor"]


@pd.api.extensions.register_series_accessor("vg")
class VisibilityAccessor:
    """Visibility graphs of a :class:`pandas.Series` (``series.vg``)."""

    def __init__(self, series: pd.Series):
        self._s = series

    def graph(self, kind: str = "nvg", **kw):
        """:func:`visibgraph.visibility_graph` of the Series (index used as time axis)."""
        from .construct import visibility_graph

        return visibility_graph(self._s, kind=kind, **kw)

    def nvg(self, **kw):
        """Natural visibility graph."""
        return self.graph("nvg", **kw)

    def hvg(self, **kw):
        """Horizontal visibility graph."""
        return self.graph("hvg", **kw)

    def degree(self, kind: str = "nvg", **kw) -> pd.Series:
        """Degrees as a Series with the original index."""
        return pd.Series(self.graph(kind, **kw).degree(), index=self._s.index, name="degree")

    def features(self, kind: str = "hvg", features="paper", **kw) -> dict:
        """:func:`visibgraph.graph_features` of the whole Series."""
        from .measures import graph_features

        return graph_features(self.graph(kind, **kw), features)

    def zones(self, baseline=None, **kw) -> pd.Series:
        """SPC zones as a categorical Series."""
        from .symbolic import SPC_ZONES, spc_zones

        codes = spc_zones(self._s.to_numpy(dtype=float), baseline, **kw)
        return pd.Series(pd.Categorical.from_codes(codes, categories=list(SPC_ZONES.names)), index=self._s.index, name="zone")

    def window_features(self, width: int, step: int = 1, kind: str = "hvg", **kw) -> pd.DataFrame:
        """:func:`visibgraph.window_features`, indexed by the index label of each window's last point."""
        from .segment import window_features

        df = window_features(self._s.to_numpy(dtype=float), width=width, step=step, kind=kind, **kw)
        df.index = self._s.index[df["stop"].to_numpy() - 1]
        return df
