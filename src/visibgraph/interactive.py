"""Interactive figures (plotly, optional dependency).

``plotly_visibility`` draws the series with its lines of sight and hover
information on every observation (time, value, degree, label, horizons);
``plotly_arcs`` draws the arc diagram. ``write_html`` stores a figure as a
self-contained HTML page.
"""

from __future__ import annotations

import numpy as np

from .core import VisibilityGraph
from .measures import horizons

__all__ = ["plotly_visibility", "plotly_arcs", "write_html"]


def _go():
    try:
        import plotly.graph_objects as go
    except ImportError as exc:  # pragma: no cover
        raise ImportError("interactive figures need plotly: pip install 'visibgraph[interactive]'") from exc
    return go


def plotly_visibility(G: VisibilityGraph, *, max_edges: int = 5000, title: str | None = None):
    """Series with lines of sight; hovering a point shows its degree, label and horizons."""
    go = _go()
    e = G.edges
    if e.shape[0] > max_edges:
        e = e[np.sort(np.argsort(G.spans("index"))[-max_edges:])]
    xs, ys = [], []
    hv = "hvg" in G.kind
    for i, j in e.tolist():
        if hv:
            h = min(G.y[i], G.y[j])
            xs += [G.t[i], G.t[j], None]
            ys += [h, h, None]
        else:
            xs += [G.t[i], G.t[j], None]
            ys += [G.y[i], G.y[j], None]
    k = G.degree()
    left, right = horizons(G)
    lab = [str(G.label_of(i)) for i in range(G.n_nodes)] if G.labels is not None else [""] * G.n_nodes
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=xs, y=ys, mode="lines", line={"color": "rgba(40,87,128,0.35)", "width": 1}, hoverinfo="skip",
                             name="lines of sight"))
    fig.add_trace(go.Scatter(
        x=G.t, y=G.y, mode="lines+markers", line={"color": "#1F2A36", "width": 1},
        marker={"size": 4 + 10 * (k - k.min()) / max(1, np.ptp(k)), "color": k, "colorscale": "Viridis", "showscale": True,
                "colorbar": {"title": "degree"}},
        customdata=np.column_stack([k, left, right, lab]),
        hovertemplate="t=%{x}<br>y=%{y:.4g}<br>degree=%{customdata[0]}<br>horizon past=%{customdata[1]}<br>"
                      "horizon future=%{customdata[2]}<br>label=%{customdata[3]}<extra></extra>",
        name="series"))
    fig.update_layout(title=title or f"{G.kind.upper()} — {G.n_nodes} nodes, {G.n_edges} edges", template="simple_white",
                      showlegend=False, height=420)
    return fig


def plotly_arcs(G: VisibilityGraph, *, max_edges: int = 5000, title: str | None = None):
    """Interactive arc diagram (arcs above the time axis, height ~ square root of the span)."""
    go = _go()
    e = G.edges
    if e.shape[0] > max_edges:
        e = e[np.sort(np.argsort(G.spans("index"))[-max_edges:])]
    T = (G.t[-1] - G.t[0]) or 1.0
    th = np.linspace(0, np.pi, 20)
    xs, ys = [], []
    for i, j in e.tolist():
        xm, r = (G.t[i] + G.t[j]) / 2, (G.t[j] - G.t[i]) / 2
        h = np.sqrt((G.t[j] - G.t[i]) / T)
        xs += list(xm - r * np.cos(th)) + [None]
        ys += list(h * np.sin(th)) + [None]
    fig = go.Figure(go.Scatter(x=xs, y=ys, mode="lines", line={"color": "rgba(40,87,128,0.45)", "width": 1}, hoverinfo="skip"))
    fig.update_layout(title=title or f"Arc diagram ({G.kind.upper()})", template="simple_white", yaxis={"visible": False}, height=360)
    return fig


def write_html(fig, path) -> str:
    """Write a plotly figure as a self-contained HTML file; returns the path."""
    fig.write_html(str(path), include_plotlyjs="cdn", full_html=True)
    return str(path)
