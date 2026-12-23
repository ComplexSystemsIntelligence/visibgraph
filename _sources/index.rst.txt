visibgraph: visibility graphs of time series
============================================

.. image:: _static/banner.png
   :alt: visibgraph
   :class: fc-banner

**visibgraph** turns time series into networks and reads the dynamics off them. A
visibility graph links two observations when the straight line between them
passes above everything in between; its degrees, motifs, spans and communities
then describe the series. The package builds the whole visibility graph family,
compares the graphs with exact reference results, labels them with the zones of
statistical process control as proposed by Ferenczi, Kummer and Abonyi
(*Scientific Reports*, 2026), segments series through them and draws them.
Graphs convert to NetworkX, igraph, pandas and scikit-learn.

.. grid:: 1 2 2 3
   :gutter: 3

   .. grid-item-card:: Construction
      :link: api/construct
      :link-type: doc

      Natural (divide and conquer), horizontal (O(N)), directed, weighted, limited
      penetrable, parametric, difference, bottom and dual-perspective, sliding-window,
      online, multiplex and image visibility graphs.

   .. grid-item-card:: Measures
      :link: api/measures
      :link-type: doc

      Exact reference distributions, exponential and power-law fits, Hurst exponent,
      irreversibility, motif profiles, global and node features, surrogate tests.

   .. grid-item-card:: SPC-labelled graphs
      :link: api/spc
      :link-type: doc

      Eight SPC zones with a frozen baseline, Western Electric and Nelson rules,
      zone-to-zone visibility, state transition networks, label enrichment, run lengths.

   .. grid-item-card:: Segmentation
      :link: api/segment
      :link-type: doc

      Window features with PELT, divergence profiles, the exact contiguous-modularity
      dynamic program with a surrogate stopping rule, visibility scalograms, scores.

   .. grid-item-card:: Visualization
      :link: auto_examples/06_visualization/index
      :link-type: doc

      Sight lines, arc diagrams, visibility matrices, horizon and barrier profiles,
      zone ladders, scalograms, multiplex views and dashboards; plotly twins.

   .. grid-item-card:: Other series networks
      :link: api/networks
      :link-type: doc

      Ordinal partition networks, quantile graphs and recurrence networks, for
      comparison with visibility graphs.

   .. grid-item-card:: Import and export
      :link: interoperability
      :link-type: doc

      pandas Series and the ``series.vg`` accessor; NetworkX, igraph, ts2vg;
      GraphML, GEXF (Gephi), GML, Pajek, JSON, CSV; scikit-learn; ruptures.

   .. grid-item-card:: Data sets
      :link: api/datasets
      :link-type: doc

      The six-sigma benchmark of the paper (bit-exact), Tennessee Eastman, Nile, lynx,
      sunspots, and generators of maps, flows, fractional noise and regimes.

   .. grid-item-card:: The book
      :link: book
      :link-type: doc

      *Visibility Graphs of Time Series in Python*: methods, exact results,
      algorithms and every example of the gallery.

Quick start
-----------

.. code-block:: python

   import visibgraph as vg

   y = vg.datasets.ar1(500, phi=0.6, random_state=1)
   G = vg.hvg(y)                                    # horizontal visibility graph in O(N)
   vg.exponential_fit(G.degree())                   # lambda against ln(3/2) of iid noise
   vg.irreversibility(G)                            # time asymmetry

   bench = vg.datasets.load_six_sigma_benchmark()   # the benchmark of the paper
   y, base = bench.X[1500], bench.baseline(1500)
   G = vg.nvg(y, labels=vg.spc_zones(y, base))      # zone-labelled natural VG
   vg.western_electric(y, base)                     # rule, direction, start, end

   vg.viz.plot_visibility(G)                        # the series and its sight lines
   vg.viz.plot_zone_ladder(G)                       # visibility between SPC zones

.. toctree::
   :maxdepth: 1
   :hidden:

   installation
   auto_examples/index
   api/index
   book
   interoperability
   choosing
   migration
   citing
   changelog
