> Zones of a control chart in units of σ around μ. cuts are the inner boundaries in σ units (increasing, symmetric schemes contain 0); zone c is the interval between cuts c-1 and c.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.symbolic.ZoneScheme.html

# visibgraph.symbolic.ZoneScheme

classvisibgraph.symbolic.ZoneScheme(*cuts*, *names*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/symbolic.html#ZoneScheme)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Zones of a control chart in units of $\sigma$ around $\mu$.

`cuts` are the inner boundaries in $\sigma$ units (increasing, symmetric schemes contain 0); zone $c$ is the interval between cuts $c-1$ and $c$. A value on a boundary belongs to the zone closer to the centre line, so that the scheme is symmetric under $y\mapsto 2\mu-y$.

assign(*z*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/symbolic.html#ZoneScheme.assign)

Zone codes of standardized values `z`.
