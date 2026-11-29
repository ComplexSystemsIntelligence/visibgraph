Interoperability
================

A :class:`~visibgraph.VisibilityGraph` is deliberately thin: the values and time
stamps of the series, an integer edge array, optional integer labels with their
names, and a dictionary of parameters. Everything else is derived, and every
derived object is a NumPy array, a SciPy sparse matrix, a pandas table or a
NetworkX graph, so ``visibgraph`` combines with the rest of the Python ecosystem and
with Gephi, Cytoscape, yEd and R.

pandas
------

Every builder accepts a ``pandas.Series``. A numeric index becomes the time axis;
a ``DatetimeIndex`` is converted to seconds since the first observation, so that
spans and natural visibility use physical time. Importing ``visibgraph`` registers the
``series.vg`` accessor.

.. code-block:: python

   import visibgraph as vg

   G = s.vg.nvg()                                  # time from the index
   s.vg.degree()                                   # Series with the original index
   s.vg.zones()                                    # categorical Series of SPC zones
   s.vg.window_features(width=48, step=12)         # indexed by the window end
   G.node_frame(), G.edge_frame()                  # node and edge tables

Graph libraries and files
-------------------------

.. code-block:: python

   nxg = G.to_networkx(weights=("span", "distance"))   # nodes carry time, value, degree, label
   G = vg.io.from_networkx(nxg)
   ig = vg.io.to_igraph(G)                             # fast communities and layouts
   G = vg.io.from_ts2vg(ts2vg_graph, y)                # graphs of the ts2vg package
   vg.io.write_graph(G, "series.gexf")                 # Gephi
   vg.io.write_graph(G, "series.graphml")              # Cytoscape, yEd
   G = vg.io.read_graph("series.graphml")

======================================  ========================================================================
Call                                    Result
======================================  ========================================================================
``G.to_networkx(weights=...)``          ``networkx.Graph`` or ``DiGraph`` with node and edge attributes
``io.to_igraph`` / ``io.from_igraph``   igraph graph and back
``io.from_ts2vg``                       a ts2vg graph as a ``VisibilityGraph``
``io.write_graph`` / ``io.read_graph``  GraphML, GEXF, GML, Pajek, node-link JSON, CSV edge list with node table
``io.to_frames``                        node and edge tables (pandas)
``G.adjacency()``, ``G.laplacian()``    SciPy CSR matrices
``interactive.plotly_visibility``       interactive sight lines (plotly); ``write_html``
======================================  ========================================================================

Round trips preserve the series, the edges and the labels.

scikit-learn
------------

:class:`~visibgraph.ml.VisibilityFeatures` maps every row of an array — a series or a
window — to a vector of visibility features, so it can be placed in pipelines,
tuned by grid search and evaluated by cross-validation without leakage.
:class:`~visibgraph.ml.WERuleClassifier` wraps the Western Electric rule engine as a
classifier, the natural baseline for learned detectors.

.. code-block:: python

   from sklearn.ensemble import RandomForestClassifier
   from sklearn.pipeline import make_pipeline
   from visibgraph.ml import VisibilityFeatures

   model = make_pipeline(
       VisibilityFeatures(kind="hvg", features="paper", labels="spc",
                          label_features=("counts", "visibility", "transitions")),
       RandomForestClassifier(random_state=0),
   )
   model.fit(X_train, y_train)

Change-point libraries
----------------------

The tables of ``window_features`` are ordinary numeric arrays. ``visibgraph`` contains
PELT and binary segmentation with the squared-error cost; the ``ruptures`` package
accepts the same tables, e.g. ``ruptures.Pelt(model="l2").fit(table).predict(pen=...)``.
