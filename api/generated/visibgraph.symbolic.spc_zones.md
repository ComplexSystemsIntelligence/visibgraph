> SPC zone labels ell(v_k)=Z(y_k) of a series. With the default scheme the codes are 0 = LCL (y<μ-3σ), 1 = A -, 2 = B -, 3 = C -, 4 = C +, 5 = B +, 6 = A + and 7 = UCL (y≥μ+3σ), as in Ferenczi et al. (2026).

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.spc_zones.html

# visibgraph.symbolic.spc_zones

visibgraph.symbolic.spc_zones(*y*, *baseline=None*, ***, *mu=None*, *sigma=None*, *scheme=ZoneScheme(cuts=(-3.0,-2.0,-1.0,0.0,1.0,2.0,3.0),names=('LCL','A-','B-','C-','C+','B+','A+','UCL'))*, *method='std'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/symbolic.html#spc_zones)

SPC zone labels $\ell(v_k)=Z(y_k)$ of a series.

With the default scheme the codes are 0 = LCL ($y<\mu-3\sigma$), 1 = A-, 2 = B-, 3 = C-, 4 = C+, 5 = B+, 6 = A+ and 7 = UCL ($y\ge\mu+3\sigma$), as in Ferenczi et al. (2026). The baseline is frozen: pass a [`Baseline`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.Baseline.html#visibgraph.symbolic.Baseline) (or `mu` and `sigma`) estimated on Phase-I data; otherwise it is estimated from `y` itself with `method`.

Examples

```
>>> spc_zones([0.0, 0.5, -1.5, 2.5, 3.2], mu=0, sigma=1).tolist()
[3, 4, 2, 6, 7]

```
