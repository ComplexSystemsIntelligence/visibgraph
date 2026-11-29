"""Segmentation, visualization smoke tests and import/export round trips."""

import itertools

import numpy as np
import pytest

import visibgraph as vg


def test_modularity_dp_is_exact():
    import networkx as nx

    rng = np.random.default_rng(0)
    for _ in range(12):
        n = int(rng.integers(8, 14))
        G = vg.nvg(rng.normal(size=n))
        res = vg.modularity_segmentation(G, None, max_segments=4, min_size=2, null="configuration")
        H = G.to_networkx(weights=(), node_attributes=False)
        for K in res.profile.index:
            best = -1
            for cuts in itertools.combinations(range(1, n), K - 1):
                b = [0, *cuts, n]
                if min(np.diff(b)) < 2:
                    continue
                best = max(best, nx.community.modularity(H, [set(range(b[q], b[q + 1])) for q in range(K)]))
            assert res.profile[K] == pytest.approx(best, abs=1e-10)


def test_span_null_dp_is_exact():
    rng = np.random.default_rng(1)
    for _ in range(8):
        n = int(rng.integers(8, 13))
        G = vg.hvg(rng.normal(size=n))
        A = G.adjacency(dense=True)
        m = G.n_edges
        d = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
        f = np.array([A[d == k].sum() / 2 / max((d == k).sum() / 2, 1) for k in range(n)])
        f[0] = 0

        def Q(b, A=A, f=f, m=m):
            tot = 0.0
            for a0, a1 in zip(b[:-1], b[1:]):
                idx = np.arange(a0, a1)
                sub = A[np.ix_(idx, idx)].sum() / 2
                exp = sum(f[j - i] for i in idx for j in idx if j > i)
                tot += sub - exp
            return tot / m

        res = vg.modularity_segmentation(G, None, max_segments=3, min_size=2, null="span")
        for K in res.profile.index:
            best = max(Q([0, *c, n]) for c in itertools.combinations(range(1, n), K - 1) if min(np.diff([0, *c, n])) >= 2)
            assert res.profile[K] == pytest.approx(best, abs=1e-10)


def test_segmentation_finds_regimes():
    y, true = vg.datasets.regime_switching((250, 250, 250), ("noise", "periodic", "chaos"), random_state=2)
    res = vg.modularity_segmentation(vg.nvg(y), None, max_segments=8, min_size=20)
    assert len(res.boundaries) >= 2
    nile = vg.datasets.load_nile()
    r2 = vg.modularity_segmentation(vg.nvg(nile), "auto", min_size=10, surrogate="shuffle")
    assert [int(nile.index[b]) for b in r2.boundaries] == [1895]
    prof = vg.divergence_profile(y, width=60)
    assert prof.idxmax() == pytest.approx(true[0], abs=40) or prof.idxmax() == pytest.approx(true[1], abs=40)
    wf = vg.window_features(y, width=50, step=10)
    bps = vg.pelt(wf[["average_degree", "average_clustering", "assortativity"]].to_numpy(), penalty=10)
    assert len(bps) >= 1
    sc = vg.segmentation_scores(true, res.boundaries, len(y), margin=30)
    assert 0 <= sc["f1"] <= 1 and 0 <= sc["covering"] <= 1
    assert vg.segment.binary_segmentation(wf["average_clustering"].to_numpy(), n_bkps=2)
    S = vg.scalogram(y, widths=[32, 64], step=25)
    assert S.shape[0] == 2


def test_plots_run():
    import matplotlib.pyplot as plt

    from visibgraph import viz

    y = vg.datasets.logistic_map(120, random_state=0)
    z = vg.spc_zones(y)
    G = vg.hvg(y, labels=z, label_names=vg.SPC_ZONES.names)
    for f in (viz.plot_visibility, viz.plot_horizon, viz.plot_arcs, viz.plot_adjacency, viz.plot_graph, viz.plot_zone_ladder,
              viz.plot_degree_distribution, viz.plot_motif_profile, viz.plot_label_matrix):
        assert f(G) is not None
    viz.plot_arcs(G, color_by="label")
    viz.plot_barriers(G, bottom=vg.bottom_visibility_graph(y, kind="hvg"))
    viz.plot_control_chart(y, graph=G, violations="we")
    viz.plot_dashboard(y)
    viz.plot_multiplex(vg.multiplex_visibility_graph(np.random.default_rng(0).normal(size=(80, 3))))
    viz.plot_degree_image(vg.image_visibility_graph(np.random.default_rng(0).random((20, 20))))
    viz.plot_scalogram(vg.scalogram(y, widths=[32, 48], step=10), center=np.log(1.5))
    plt.close("all")


def test_io_round_trips(tmp_path):
    y = np.random.default_rng(0).normal(size=60)
    G = vg.hvg(y, labels=vg.spc_zones(y), label_names=vg.SPC_ZONES.names)
    for ext in ("graphml", "gexf", "json", "csv", "gml"):
        p = vg.io.write_graph(G, tmp_path / f"g.{ext}")
        H = vg.io.read_graph(p)
        assert np.array_equal(H.edges, G.edges) and np.allclose(H.y, G.y)
    ig = pytest.importorskip("igraph")
    g = vg.io.to_igraph(G)
    assert isinstance(g, ig.Graph) and np.array_equal(vg.io.from_igraph(g).edges, G.edges)


def test_interactive():
    pytest.importorskip("plotly")
    from visibgraph import interactive

    G = vg.nvg(np.random.default_rng(0).normal(size=50))
    assert interactive.plotly_visibility(G) is not None
    assert interactive.plotly_arcs(G) is not None


def test_other_networks():
    y = vg.datasets.logistic_map(500, random_state=0)
    assert vg.networks.ordinal_partition_network(y, 4).number_of_nodes() <= 24
    Q = vg.networks.quantile_graph(y, 8)
    w = vg.networks.quantile_graph_walk(Q, 100, random_state=0)
    assert w.size == 100
    R = vg.networks.recurrence_network(y[:200], dim=2)
    assert R.number_of_nodes() == 199
