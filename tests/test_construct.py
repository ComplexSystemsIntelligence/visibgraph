"""Builders against the definitions (brute force), ts2vg, and structural properties."""

import numpy as np
import pytest

import visibgraph as vg


def brute(y, t, crit):
    n = len(y)
    out = []
    for i in range(n - 1):
        for j in range(i + 1, n):
            k = np.arange(i + 1, j)
            if crit(y, t, i, j, k):
                out.append((i, j))
    return np.array(out, dtype=np.int64).reshape(-1, 2)


def hv(rho):
    return lambda y, t, i, j, k: np.sum(y[k] >= min(y[i], y[j])) <= rho


def nv(rho):
    def c(y, t, i, j, k):
        line = y[i] + (y[j] - y[i]) * (t[k] - t[i]) / (t[j] - t[i])
        return np.sum(y[k] >= line) <= rho
    return c


@pytest.mark.parametrize("seed", range(40))
def test_builders_match_definitions(seed):
    rng = np.random.default_rng(seed)
    n = int(rng.integers(2, 45))
    y = rng.normal(size=n) if seed % 3 else rng.integers(0, 4, n).astype(float)  # ties included
    t = np.cumsum(rng.uniform(0.2, 2.0, n)) if seed % 2 else None
    tt = np.arange(n, dtype=float) if t is None else t
    for method in ("dc", "scan", "naive"):
        assert np.array_equal(vg.nvg(y, t, method=method).edges, brute(y, tt, nv(0)))
    assert np.array_equal(vg.hvg(y).edges, brute(y, tt, hv(0)))
    for rho in (1, 2):
        assert np.array_equal(vg.lphvg(y, rho=rho).edges, brute(y, tt, hv(rho)))
        assert np.array_equal(vg.lpvg(y, t, rho=rho).edges, brute(y, tt, nv(rho)))


def test_against_ts2vg():
    ts2vg = pytest.importorskip("ts2vg")
    y = np.random.default_rng(3).normal(size=1500)
    for kind, cls in (("nvg", ts2vg.NaturalVG), ("hvg", ts2vg.HorizontalVG)):
        g = cls().build(y)
        e = np.unique(np.sort(np.array(list(g.edges))[:, :2], axis=1), axis=0)
        assert np.array_equal(e, vg.visibility_graph(y, kind=kind).edges)
        G2 = vg.io.from_ts2vg(g)
        assert np.array_equal(G2.edges, e)


def test_hvg_subgraph_of_nvg_and_affine_invariance():
    rng = np.random.default_rng(0)
    y = rng.normal(size=400)
    H, N = vg.hvg(y), vg.nvg(y)
    assert vg.hvg(y).difference(N).n_edges == 0
    assert np.array_equal(vg.nvg(3 * y + 7).edges, N.edges)
    assert np.array_equal(vg.hvg(np.exp(y)).edges, H.edges)  # monotone invariance of the HVG
    D = vg.difference_visibility_graph(y)
    assert D.n_edges == N.n_edges - H.n_edges
    # connectivity: the path of consecutive nodes is always present
    assert all(H.has_edge(i, i + 1) for i in range(len(y) - 1))
    assert H.n_edges <= 2 * len(y) - 3


def test_hereditary_window():
    rng = np.random.default_rng(1)
    y = rng.normal(size=300)
    for kind in ("nvg", "hvg", "lphvg"):
        G = vg.visibility_graph(y, kind=kind)
        for s, e in [(0, 50), (37, 123), (200, 300)]:
            W = G.window(s, e)
            assert np.array_equal(W.edges, vg.visibility_graph(y[s:e], kind=kind).edges)


def test_online_hvg():
    y = np.random.default_rng(2).normal(size=500)
    h = vg.OnlineHVG()
    h.extend(y)
    assert np.array_equal(h.graph().edges, vg.hvg(y).edges)
    assert np.array_equal(h.degree(), vg.hvg(y).degree())


def test_reverse_and_directed():
    y = np.random.default_rng(4).normal(size=200)
    G = vg.hvg(y, directed=True)
    R = G.reverse()
    assert np.array_equal(R.edges, vg.hvg(y[::-1]).edges)
    assert np.array_equal(R.in_degree(), G.out_degree()[::-1])
    assert np.all(G.in_degree() + G.out_degree() == G.degree())


def test_parametric_and_dual():
    y = np.random.default_rng(5).normal(size=200)
    N = vg.nvg(y)
    assert vg.pnvg(y, alpha=np.pi + 1e-9).n_edges == N.n_edges
    P = vg.pnvg(y, alpha=np.pi / 2)
    assert np.all(P.weight("slope") < 0)
    U = vg.dual_perspective_visibility_graph(y)
    persp = U.params["edge_attributes"]["perspective"]
    both = U.edges[persp == 0]
    assert np.all(both[:, 1] - both[:, 0] == 1)  # only neighbours are seen from both sides
    B = vg.bottom_visibility_graph(y, kind="hvg")
    assert np.array_equal(B.edges, vg.hvg(-y).edges)


def test_irregular_time_and_pandas_input():
    import pandas as pd

    s = pd.Series([1.0, 3.0, 2.0, 4.0], index=pd.to_datetime(["2026-01-01", "2026-01-02", "2026-01-04", "2026-01-05"]))
    G = vg.nvg(s)
    assert G.t.tolist() == [0.0, 86400.0, 259200.0, 345600.0]
    with pytest.raises(ValueError):
        vg.nvg([1.0, np.nan, 2.0])
    assert s.vg.hvg().n_edges == vg.hvg(s.to_numpy()).n_edges


def test_multiplex_and_image():
    Y = np.random.default_rng(0).normal(size=(300, 3))
    M = vg.multiplex_visibility_graph(Y)
    assert 1 / 3 <= M.edge_overlap() <= 1
    Mc = vg.multiplex_visibility_graph(np.column_stack([Y[:, 0]] * 3))
    assert Mc.edge_overlap() == pytest.approx(1.0)
    I = M.interlayer_mutual_information()
    assert np.allclose(I.to_numpy(), I.to_numpy().T)
    F = vg.image_visibility_graph(np.random.default_rng(1).random((40, 40)), directions=8)
    assert F.degree_image().shape == (40, 40)
