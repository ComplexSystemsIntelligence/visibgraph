"""Import and export: NetworkX, igraph, ts2vg, pandas tables and graph files.

Every :class:`~visibgraph.VisibilityGraph` converts to a NetworkX graph whose node and
edge attributes are plain scalars, so it can be written to GraphML (yEd,
Cytoscape), GEXF (Gephi), GML, Pajek or node-link JSON without loss; the
reverse conversions rebuild a :class:`~visibgraph.VisibilityGraph` from these files,
from igraph graphs and from the graphs of the ``ts2vg`` package.
"""

from __future__ import annotations

import json
import pathlib

import numpy as np
import pandas as pd

from .core import VisibilityGraph

__all__ = [
    "to_networkx",
    "from_networkx",
    "to_igraph",
    "from_igraph",
    "from_ts2vg",
    "to_frames",
    "write_graph",
    "read_graph",
]


def to_networkx(G: VisibilityGraph, weights=("span",)):
    """NetworkX graph of a visibility graph (see :meth:`VisibilityGraph.to_networkx`)."""
    return G.to_networkx(weights=weights)


def from_networkx(H, value: str = "value", time: str = "time", label: str = "label", kind: str | None = None) -> VisibilityGraph:
    """Rebuild a :class:`VisibilityGraph` from a NetworkX graph written by :func:`to_networkx`.

    Nodes must be the integers ``0..N-1`` (or strings of them, as after GraphML
    round trips) with ``value`` and ``time`` attributes.
    """
    nodes = sorted(H.nodes, key=lambda v: int(v))
    pos = {v: k for k, v in enumerate(nodes)}
    y = np.array([float(H.nodes[v][value]) for v in nodes])
    t = np.array([float(H.nodes[v].get(time, k)) for k, v in enumerate(nodes)])
    e = np.array([(pos[a], pos[b]) for a, b in H.edges()], dtype=np.int64).reshape(-1, 2)
    G = VisibilityGraph(y, e, t, kind=kind or H.graph.get("kind", "custom"), directed=H.is_directed())
    if all(label in H.nodes[v] for v in nodes):
        G.set_labels([H.nodes[v][label] for v in nodes])
    return G


def to_igraph(G: VisibilityGraph, weights=("span",)):
    """igraph ``Graph`` with vertex attributes ``time``, ``value`` (and ``label``) and edge weights."""
    import igraph as ig

    g = ig.Graph(n=G.n_nodes, edges=G.edges.tolist(), directed=G.directed)
    g.vs["time"] = G.t.tolist()
    g.vs["value"] = G.y.tolist()
    if G.labels is not None:
        g.vs["label"] = [str(G.label_of(i)) for i in range(G.n_nodes)]
    for w in weights or ():
        g.es[w] = G.weight(w).tolist()
    g["kind"] = G.kind
    return g


def from_igraph(g, kind: str | None = None) -> VisibilityGraph:
    """Rebuild a :class:`VisibilityGraph` from an igraph graph made by :func:`to_igraph`."""
    y = np.asarray(g.vs["value"], dtype=float)
    t = np.asarray(g.vs["time"], dtype=float) if "time" in g.vs.attributes() else None
    G = VisibilityGraph(y, np.asarray(g.get_edgelist(), dtype=np.int64).reshape(-1, 2), t,
                        kind=kind or (g["kind"] if "kind" in g.attributes() else "custom"), directed=g.is_directed())
    if "label" in g.vs.attributes():
        G.set_labels(g.vs["label"])
    return G


def from_ts2vg(g, y=None, t=None, kind: str | None = None) -> VisibilityGraph:
    """Convert a graph built with the ``ts2vg`` package (``NaturalVG``, ``HorizontalVG``).

    ``ts2vg`` stores the series in ``g.ts`` and the time stamps in ``g.xs``;
    they are used unless ``y``/``t`` are given.
    """
    ys = np.asarray(g.ts if y is None else y, dtype=float)
    ts_ = t if t is not None else getattr(g, "xs", None)
    e = np.asarray(list(g.edges), dtype=np.int64)[:, :2]
    if kind is None:
        kind = "hvg" if "Horizontal" in type(g).__name__ else "nvg"
    return VisibilityGraph(ys, e, ts_, kind=kind)


def to_frames(G: VisibilityGraph, weights=("span", "slope")) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Node and edge tables (see :meth:`VisibilityGraph.node_frame`, :meth:`VisibilityGraph.edge_frame`)."""
    return G.node_frame(), G.edge_frame(weights)


def write_graph(G: VisibilityGraph, path: str | pathlib.Path, weights=("span", "slope"), fmt: str | None = None) -> pathlib.Path:
    """Write a graph; the format follows the extension (or ``fmt``).

    ``.graphml``, ``.gexf``, ``.gml``, ``.net`` (Pajek), ``.json`` (node-link,
    with the series), ``.csv`` (edge list; the node table goes to
    ``<name>_nodes.csv``).
    """
    import networkx as nx

    path = pathlib.Path(path)
    fmt = (fmt or path.suffix.lstrip(".")).lower()
    H = G.to_networkx(weights=weights)
    if fmt == "graphml":
        nx.write_graphml(H, path)
    elif fmt == "gexf":
        nx.write_gexf(H, path)
    elif fmt == "gml":
        nx.write_gml(H, path)
    elif fmt in ("net", "pajek"):
        nx.write_pajek(H, path)
    elif fmt == "json":
        data = nx.node_link_data(H, edges="edges")
        path.write_text(json.dumps(data))
    elif fmt == "csv":
        G.edge_frame(weights).to_csv(path, index=False)
        G.node_frame().to_csv(path.with_name(path.stem + "_nodes.csv"), index=True)
    else:
        raise ValueError(f"unknown format {fmt!r}")
    return path


def read_graph(path: str | pathlib.Path, fmt: str | None = None) -> VisibilityGraph:
    """Read a graph written by :func:`write_graph`."""
    import networkx as nx

    path = pathlib.Path(path)
    fmt = (fmt or path.suffix.lstrip(".")).lower()
    if fmt == "graphml":
        H = nx.read_graphml(path)
    elif fmt == "gexf":
        H = nx.read_gexf(path)
    elif fmt == "gml":
        H = nx.read_gml(path)
    elif fmt == "json":
        H = nx.node_link_graph(json.loads(path.read_text()), edges="edges")
    elif fmt == "csv":
        e = pd.read_csv(path)
        nodes = pd.read_csv(path.with_name(path.stem + "_nodes.csv"), index_col=0)
        G = VisibilityGraph(nodes["value"].to_numpy(), e[["source", "target"]].to_numpy(), nodes["time"].to_numpy())
        if "label" in nodes:
            G.set_labels(nodes["label"].astype(str).to_numpy())
        return G
    else:
        raise ValueError(f"unknown format {fmt!r}")
    return from_networkx(H)
