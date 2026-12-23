> Parametric natural visibility graph PNVG(α). The natural visibility edges are oriented in the direction of time and kept if their view angle, the angle between the edge and the downward vertical…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.parametric_visibility_graph.html

# visibgraph.construct.parametric_visibility_graph

visibgraph.construct.parametric_visibility_graph(*y*, *t=None*, ***, *alpha=1.5707963267948966*, *directed=True*, ***kw*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/variants.html#parametric_visibility_graph)

Parametric natural visibility graph PNVG($\alpha$).

The natural visibility edges are oriented in the direction of time and kept if their view angle, the angle between the edge and the downward vertical, $\theta_{ij}=\pi/2+\arctan\frac{y_j-y_i}{t_j-t_i}$, is smaller than $\alpha$. `alpha=pi` recovers the NVG, `alpha=pi/2` keeps the descending lines of sight only. Unlike the NVG, the PNVG need not be connected; the number of its components as a function of $\alpha$ characterizes the series.

References

Bezsudnov, I. V., Snarskii, A. A. (2014). From the time series to the complex networks: The parametric natural visibility graph. Physica A 414, 53–60.
