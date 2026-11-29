"""SPC zones, rules, labelled graphs and the six-sigma benchmark."""

import numpy as np
import pytest

import visibgraph as vg
from visibgraph.datasets import load_six_sigma_benchmark


def test_zone_boundaries_follow_paper():
    z = np.array([-3.5, -3.0, -2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5])
    codes = vg.spc_zones(z, mu=0, sigma=1)
    assert codes.tolist() == [0, 1, 1, 2, 2, 3, 3, 3, 4, 5, 5, 6, 6, 7, 7]


def test_we_rules_detect_injected_patterns():
    base = np.zeros(30)
    y = base.copy()
    y[5] = 3.4
    df = vg.western_electric(y, mu=0, sigma=1)
    assert df.iloc[0][["rule", "direction", "start"]].tolist() == [1, "up", 5]
    y = base.copy()
    y[10:12] = -2.4
    assert (vg.western_electric(y, mu=0, sigma=1)["rule"] == 2).any()
    y = np.full(30, -0.1)
    y[3:13] = 0.5
    r4 = vg.western_electric(y, mu=0, sigma=1, rules=[4])
    assert r4.iloc[0][["start", "end"]].tolist() == [3, 12]
    nel = vg.nelson_rules(np.arange(20, dtype=float), mu=10, sigma=10)
    assert (nel["rule"] == 3).any()


def test_benchmark_reproduces_published_file():
    b = load_six_sigma_benchmark()
    assert b.X.shape == (5000, 100)
    ref = {0: (0.4967141530112327, -1.763040155362734, 0, "none", -1),
           1234: (0.8312344605222917, 0.3947873725107905, 1, "up", 84),
           2500: (-0.9157272687391916, 0.7049652728861506, 2, "up", 60),
           3999: (0.492490242234626, -0.474559693989395, 3, "up", 77),
           4999: (-1.2825684949728051, -0.1470578316717999, 4, "up", 4)}
    for r, (v1, v50, rule, d, s) in ref.items():
        assert b.X[r, 0] == pytest.approx(v1, abs=1e-15)
        assert b.X[r, 49] == pytest.approx(v50, abs=1e-15)
        assert (b.rule[r], b.direction[r], b.start[r]) == (rule, d, s)
    # the ground truth comes from the injector: every injected window is found by the rule engine
    for r in range(1000, 5000, 97):
        df = vg.western_electric(b.X[r], b.baseline(r), rules=[b.rule[r]])
        hit = df[(df.direction == b.direction[r]) & (df.start <= b.start[r] + b.length[r] - 1) & (df.end >= b.start[r])]
        assert len(hit) > 0


def test_run_lengths_from_visibility():
    y = np.random.default_rng(0).normal(size=20000)
    for G in (vg.hvg(y), vg.nvg(y)):
        assert np.array_equal(vg.visibility_run_lengths(G, 2.0), vg.spc.run_lengths(y, 2.0))
    assert vg.spc.arl_normal(3.0) == pytest.approx(370.398, rel=1e-4)


def test_labelled_analysis():
    y = np.random.default_rng(1).normal(size=400)
    z = vg.spc_zones(y)
    G = vg.hvg(y, labels=z, label_names=vg.SPC_ZONES.names)
    C = vg.label_visibility_matrix(G)
    assert C.to_numpy().sum() - np.trace(C.to_numpy()) / 1 > 0
    assert np.triu(C.to_numpy()).sum() == G.n_edges
    E = vg.label_enrichment(G, n_permutations=20, random_state=0)
    assert np.isclose(E["expected"].sum(), G.n_edges)
    A = vg.label_aggregated_graph(G)
    assert sum(d["count"] for _, _, d in A.edges(data=True)) == G.n_edges
    S = vg.state_transition_network(z, vg.SPC_ZONES.names)
    assert sum(d["count"] for _, _, d in S.edges(data=True)) == len(y) - 1
    f = vg.labelled.label_features(G)
    assert len(f) == 8 + 36 + 64


def test_classifiers():
    pytest.importorskip("sklearn")
    from visibgraph.ml import VisibilityFeatures, WERuleClassifier

    b = load_six_sigma_benchmark(n_per_class=6)
    F = VisibilityFeatures(labels="spc", label_features=("counts", "visibility")).fit_transform(b.X)
    assert F.shape == (30, 8 + 8 + 36)
    pred = WERuleClassifier().fit(b.X, b.labels).predict(b.X)
    assert len(pred) == 30
