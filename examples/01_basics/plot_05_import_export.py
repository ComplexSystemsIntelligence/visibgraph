"""
Import and export
=================

A :class:`~visibgraph.VisibilityGraph` converts to NetworkX and igraph graphs, to
pandas tables and to the usual graph file formats (GraphML for yEd and
Cytoscape, GEXF for Gephi, GML, Pajek, node-link JSON, CSV edge lists); graphs
built with the ``ts2vg`` package are converted back. Node and edge attributes
are plain numbers and strings, so nothing is lost on the way.
"""

import pathlib
import tempfile

import numpy as np

import visibgraph as vg

# %%
# Tables and NetworkX
# -------------------
# [snippet:export]
y = vg.datasets.logistic_map(200, random_state=0)
G = vg.hvg(y, labels=vg.spc_zones(y), label_names=vg.SPC_ZONES.names)
nodes, edges = vg.io.to_frames(G)
print(nodes.head(3), edges.head(3), sep="\n")
H = G.to_networkx(weights=("span", "angle"))
tmp = pathlib.Path(tempfile.mkdtemp())
for ext in ("graphml", "gexf", "json", "csv"):
    path = vg.io.write_graph(G, tmp / f"logistic.{ext}")
    back = vg.io.read_graph(path)
    print(ext, "round trip identical:", np.array_equal(back.edges, G.edges) and np.allclose(back.y, G.y))
# [/snippet:export]

# %%
# igraph and ts2vg
# ----------------
try:
    import igraph  # noqa: F401
    g = vg.io.to_igraph(G)
    print("igraph:", g.summary().splitlines()[0])
    print("igraph community count (multilevel):", len(g.community_multilevel()))
except ImportError:
    print("igraph not installed")
try:
    import ts2vg
    t = ts2vg.NaturalVG().build(y)
    print("ts2vg graph equals visibgraph NVG:", np.array_equal(vg.io.from_ts2vg(t).edges, vg.nvg(y).edges))
except ImportError:
    print("ts2vg not installed")
