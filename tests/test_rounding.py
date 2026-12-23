"""Collinear points block the view also when the values are decimal fractions."""

from fractions import Fraction

import numpy as np
import pytest

import visibgraph as vg


def exact_edges(k, t, rho=0):
    """Visibility edges by exact rational arithmetic; ``k`` and ``t`` are Fractions."""
    n = len(k)
    out = []
    for i in range(n - 1):
        for j in range(i + 1, n):
            s = (k[j] - k[i]) / (t[j] - t[i])
            blockers = sum((k[q] - k[i]) / (t[q] - t[i]) >= s for q in range(i + 1, j))
            if blockers <= rho:
                out.append([i, j])
    return sorted(out)


def test_three_collinear_points():
    assert vg.nvg([0.2, 0.3, 0.4]).edges.tolist() == vg.nvg([2, 3, 4]).edges.tolist() == [[0, 1], [1, 2]]


@pytest.mark.parametrize("method", ["dc", "scan", "naive"])
@pytest.mark.parametrize("offset", [0, 1000])
def test_nvg_of_decimals_is_exact(method, offset):
    rng = np.random.default_rng(1)
    for _ in range(12):
        k = rng.integers(0, 12, 40) + 10 * offset
        ti = np.cumsum(rng.integers(1, 5, 40))
        for tt in (np.arange(40), ti):
            ref = exact_edges([Fraction(int(v)) for v in k], [Fraction(int(v)) for v in tt])
            scale_t = 1 if tt is not ti else 10
            got = vg.nvg(k / 10, tt / scale_t, method=method).edges.tolist()
            assert sorted(got) == ref


@pytest.mark.parametrize("rho", [1, 2])
def test_lpvg_of_decimals_is_exact(rho):
    rng = np.random.default_rng(2)
    for _ in range(12):
        k = rng.integers(0, 12, 40)
        ref = exact_edges([Fraction(int(v)) for v in k], [Fraction(i) for i in range(40)], rho)
        assert sorted(vg.lpvg(k / 10, rho=rho).edges.tolist()) == ref


def test_methods_agree_on_continuous_data():
    y = np.random.default_rng(3).normal(size=300)
    e = [sorted(vg.nvg(y, method=m).edges.tolist()) for m in ("dc", "scan", "naive")]
    assert e[0] == e[1] == e[2]


@pytest.mark.parametrize("sign", [1, -1])
def test_continuous_data_of_a_wide_range_lose_no_edge(sign):
    # large values elsewhere in the series must not widen the tolerance of a small slope
    y = sign * vg.datasets.ar1(20000, 0.5, random_state=0) ** 2
    plain = []
    stack = [(0, y.size - 1)]
    while stack:  # divide and conquer with plain comparisons
        lo, hi = stack.pop()
        if hi <= lo:
            continue
        m = lo + int(np.argmax(y[lo : hi + 1]))
        for j in (np.arange(m + 1, hi + 1), np.arange(m - 1, lo - 1, -1)):
            if j.size:
                s = (y[j] - y[m]) / np.abs(j - m)
                seen = j[s > np.r_[-np.inf, np.maximum.accumulate(s)[:-1]]]
                plain += [(min(m, int(v)), max(m, int(v))) for v in seen]
        stack += [(lo, m - 1), (m + 1, hi)]
    assert {tuple(e) for e in vg.nvg(y).edges.tolist()} == set(plain)


def test_lpvg_of_continuous_data_is_unchanged():
    y = np.random.default_rng(4).normal(size=60)
    k, t = [Fraction(float(v)) for v in y], [Fraction(i) for i in range(60)]
    assert sorted(vg.lpvg(y, rho=1).edges.tolist()) == exact_edges(k, t, 1)
