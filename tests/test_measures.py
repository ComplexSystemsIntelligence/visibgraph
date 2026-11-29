"""Exact results of the literature reproduced numerically, and the measures."""

import numpy as np
import pytest

import visibgraph as vg
from visibgraph import measures as M


@pytest.fixture(scope="module")
def noise():
    return np.random.default_rng(11).normal(size=60000)


def test_hvg_iid_distribution(noise):
    G = vg.hvg(noise)
    k, p = M.degree_distribution(G, kmax=12)
    assert np.allclose(p[2:9], M.hvg_iid_distribution(k[2:9]), atol=0.005)
    assert abs(G.degree().mean() - 4) < 0.01
    fit = M.exponential_fit(G)
    assert abs(fit["lambda"] - np.log(1.5)) < 4 * fit["se"] + 0.01


def test_dhvg_iid_distribution(noise):
    G = vg.hvg(noise, directed=True)
    for which in ("in", "out"):
        k, p = M.degree_distribution(G, which, kmax=8)
        assert np.allclose(p[1:6], M.dhvg_iid_distribution(k[1:6]), atol=0.006)
    assert M.irreversibility(G) < 0.01


@pytest.mark.parametrize("rho", [1, 2])
def test_lphvg_iid(noise, rho):
    G = vg.lphvg(noise[:30000], rho=rho)
    assert abs(G.degree().mean() - 4 * (rho + 1)) < 0.05
    k, p = M.degree_distribution(G, kmax=2 * rho + 8)
    sel = k >= 2 * rho + 2
    assert np.allclose(p[sel][:4], M.lphvg_iid_distribution(k[sel][:4], rho), atol=0.006)


@pytest.mark.parametrize("T", [2, 3, 5, 9])
def test_periodic_mean_degree(T):
    y = vg.datasets.periodic(9000, T, random_state=T)
    assert abs(vg.hvg(y).degree().mean() - M.periodic_mean_degree(T)) < 0.005


def test_motifs_exact_and_empirical(noise):
    ref = M.iid_motif_profile("hvg", 4)
    assert ref.sum() == pytest.approx(1.0)
    assert ref["-"] == pytest.approx(1 / 3) and ref["02"] == pytest.approx(1 / 4) and ref["02,03"] == pytest.approx(1 / 12)
    emp = M.motif_profile(vg.hvg(noise), 4)
    assert np.allclose(emp.to_numpy(), ref.to_numpy(), atol=0.01)
    assert ref["02,13"] == 0  # forbidden in any HVG


def test_chaos_vs_correlated():
    lam_chaos = M.exponential_fit(vg.hvg(vg.datasets.logistic_map(20000, random_state=0)))["lambda"]
    lam_ar = M.exponential_fit(vg.hvg(vg.datasets.ar1(20000, 0.8, random_state=0)))["lambda"]
    assert lam_chaos < np.log(1.5) < lam_ar
    assert M.irreversibility(vg.datasets.logistic_map(20000, random_state=0)) > 0.1


def test_hurst_monotone():
    est = [vg.hurst_exponent(vg.datasets.fbm(20000, H, random_state=1))["H"] for H in (0.5, 0.7, 0.9)]
    assert est[0] < est[1] < est[2]


def test_features_and_profiles():
    y = np.random.default_rng(0).normal(size=200)
    G = vg.hvg(y)
    f = vg.graph_features(G, "all")
    assert set(M.PAPER_FEATURES) <= set(f)
    assert f["density"] == pytest.approx(2 * G.n_edges / (200 * 199))
    c = vg.cut_profile(G)
    assert c.shape == (199,) and c.min() >= 1
    left, right = vg.horizons(G)
    assert np.all(left >= 0) and right[-1] == 0
    nf = vg.node_features(G)
    assert len(nf) == 200 and "clustering" in nf
    D = M.distance_matrix([y, y[::-1], vg.datasets.logistic_map(200, random_state=1)])
    assert D.shape == (3, 3) and D[0, 0] == 0


def test_surrogate_test():
    y = vg.datasets.ar1(400, 0.9, random_state=0)
    res = vg.surrogate_test(y, lambda s: M.exponential_fit(vg.hvg(s))["lambda"], n_surrogates=29, random_state=0)
    assert res.p_value <= 0.1
    s = vg.surrogates.iaaft_surrogate(y, 0)
    assert np.allclose(np.sort(s), np.sort(y))
