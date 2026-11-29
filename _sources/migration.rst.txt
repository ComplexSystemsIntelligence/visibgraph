From the published scripts
==========================

The data generator of the six-sigma study is published with the paper
(Ferenczi, Kummer and Abonyi, 2026;
`github.com/DataCentricSE/Six-sigma-approach-based-visibility-graph
<https://github.com/DataCentricSE/Six-sigma-approach-based-visibility-graph>`__).
``visibgraph`` ports it line by line: ``load_six_sigma_benchmark()`` draws from private
generators (``numpy.random.RandomState`` and ``random.Random`` seeded with 42) in
the order of the original script and reproduces the published file
``generated_timeseries_WE.csv`` value for value. The reference detector
``detect_we`` reports the first violation in the priority order 4, 3, 2, 1;
``classify_we`` implements exactly this behaviour, while ``western_electric``
reports all violations.

.. code-block:: python

   import visibgraph as vg

   bench = vg.datasets.load_six_sigma_benchmark()           # 5000 series of length 100
   bench.to_frame().to_csv("generated_timeseries_WE.csv")   # the published file
   i = 1500
   vg.classify_we(bench.X[i], bench.baseline(i))            # the reference detector
   vg.western_electric(bench.X[i], bench.baseline(i))       # all violations

=================================================  ===============================================
Published script or concept                        ``visibgraph``
=================================================  ===============================================
``calculate_statistics(ts)``                       ``estimate_baseline(ts)``; ``Baseline.limits(k)``
``inject_rule0_control`` … ``inject_rule4``        ``datasets.inject_we_violation(ts, rule, mean, std, nr, pr)``
``generate_dataset``                               ``datasets.load_six_sigma_benchmark(n_per_class, length, seed)``
``save_dataset_to_csv``                            ``SixSigmaBenchmark.to_frame().to_csv(...)``
``detect_we(segment)``                             ``classify_we(y, baseline)``; all violations: ``western_electric``
``quick_eval``                                     ``ml.WERuleClassifier`` with scikit-learn metrics
SPC zoning function *Z*                            ``spc_zones(y, baseline)``, ``SPC_ZONES``
labelled HVG *G = (V, E, D)*                       ``hvg(y, labels=..., label_names=...)``
sliding windows and structural metrics             ``window_features``, ``graph_features``, ``PAPER_FEATURES``
state transition network                           ``state_transition_network(labels, weighting=...)``
zone-aggregated HVG                                ``label_aggregated_graph``, ``label_visibility_matrix``
edge weight = span of visibility                   ``G.weight("span")``, ``G.spans()``
mean span between labelled states and ARL          ``visibility_run_lengths``, ``spc.arl_normal``
decision tree on graph metrics and zone counts     ``ml.VisibilityFeatures`` in a scikit-learn pipeline
---                                                ``label_features`` (zone visibility, transitions), ``label_enrichment``,
                                                   ``viz.plot_zone_ladder``, ``nelson_rules``
=================================================  ===============================================

From ts2vg and other packages
-----------------------------

``vg.io.from_ts2vg(g, y)`` converts a graph of the ``ts2vg`` package; the builders
of ``visibgraph`` return the same edges for the natural and horizontal criteria (this
is checked in the test suite). NetworkX and igraph graphs convert with
``vg.io.from_networkx`` and ``vg.io.from_igraph``.
