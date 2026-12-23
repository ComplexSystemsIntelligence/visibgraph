> Interactive figures (plotly, optional dependency). plotly_visibility draws the series with its lines of sight and hover information on every observation (time, value, degree, label, horizons); plotly_arcs draws the arc diagram.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/interactive.html

# Interactive figures

Interactive figures (plotly, optional dependency).

`plotly_visibility` draws the series with its lines of sight and hover information on every observation (time, value, degree, label, horizons); `plotly_arcs` draws the arc diagram. `write_html` stores a figure as a self-contained HTML page.

Plotly sight lines and arc diagrams.

## Functions

| [`plotly_visibility`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.interactive.plotly_visibility.html#visibgraph.interactive.plotly_visibility)(G, *[, max_edges, title]) | Series with lines of sight; hovering a point shows its degree, label and horizons. |
|---|---|
| [`plotly_arcs`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.interactive.plotly_arcs.html#visibgraph.interactive.plotly_arcs)(G, *[, max_edges, title]) | Interactive arc diagram (arcs above the time axis, height ~ square root of the span). |
| [`write_html`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.interactive.write_html.html#visibgraph.interactive.write_html)(fig, path) | Write a plotly figure as a self-contained HTML file; returns the path. |
